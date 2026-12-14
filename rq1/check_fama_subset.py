"""RQ2 (FaMa subset): check that every FaMa XML file FaMa analyses describes the original model.

FaMa runs only on the models whose UVL `scripts/fama_xml.py` converts without dropping any
constraint (`fama_status == lossless` in prepared/manifest.csv, 1,060 of the 1,538 unique
models). This script reads each of those prepared FaMa XML files back with flamapy's XMLReader
and compares it with the original UVL model, with the same test as rq1/roundtrip.py:

  * the set of feature names (the converter sanitises the names with FMSecureFeaturesNames, so
    the original model is sanitised the same way before comparing),
  * semantics: each model's CNF entails every clause of the other (same configurations).

    .venv/bin/python rq1/check_fama_subset.py [--jobs 8]

Writes rq1/fama_subset_check.csv and rq1/report_fama_subset.md.
"""
from __future__ import annotations

import argparse
import csv
import logging
import sys
import warnings
from collections import Counter
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))


def check(row: dict) -> tuple[str, str, str]:
    warnings.filterwarnings('ignore')
    logging.disable(logging.WARNING)
    from rq1.roundtrip import clauses_by_name, entails
    import flamapy.metamodels.fm_metamodel.transformations as t
    from flamapy.metamodels.fm_metamodel.transformations.fm_secure_features_names import (
        FMSecureFeaturesNames)
    mid = row['model_id']
    try:
        fm = t.UVLReader(str(ROOT / row['path'])).transform()
        safe = FMSecureFeaturesNames(fm).transform()
        fm2 = t.XMLReader(str(ROOT / row['fama_path'])).transform()
    except Exception as exc:  # noqa: BLE001
        return mid, 'error', f'{type(exc).__name__}: {exc}'[:150]
    original = {f.name for f in safe.get_features()}
    read_back = {f.name for f in fm2.get_features()}
    if original != read_back:
        return mid, 'features differ', f'+{len(read_back - original)}/-{len(original - read_back)}'
    try:
        c1, c2 = clauses_by_name(safe), clauses_by_name(fm2)
    except Exception as exc:  # noqa: BLE001
        return mid, 'analysis_error', f'{type(exc).__name__}: {exc}'[:150]
    forward, backward = entails(c1, c2), entails(c2, c1)
    if forward and backward:
        return mid, 'equivalent', ''
    return mid, 'NOT equivalent', ('file allows configurations the original forbids' if not backward
                                   else 'file forbids configurations the original allows')


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument('--jobs', type=int, default=8)
    args = ap.parse_args()
    with open(ROOT / 'prepared/manifest.csv', newline='') as fh:
        rows = [r for r in csv.DictReader(fh)
                if not r['excluded'] and not r['duplicate_of'] and r['fama_status'] == 'lossless']
    with ProcessPoolExecutor(args.jobs) as ex:
        results = sorted(ex.map(check, rows, chunksize=4))
    with open(ROOT / 'rq1/fama_subset_check.csv', 'w', newline='') as fh:
        writer = csv.writer(fh)
        writer.writerow(['model_id', 'status', 'detail'])
        writer.writerows(results)
    counts = Counter(status for _, status, _ in results)
    lines = ['# RQ2 FaMa subset: equivalence of the FaMa XML files', '',
             f'{len(results)} models with `fama_status == lossless`; each prepared FaMa XML file read '
             'back with flamapy\'s XMLReader and compared with the original UVL (feature names and '
             'SAT equivalence of the CNFs, as in rq1/roundtrip.py).', '',
             '| Status | Models |', '|---|---|']
    lines += [f'| {status} | {n} |' for status, n in counts.most_common()]
    failures = [(m, s, d) for m, s, d in results if s != 'equivalent']
    if failures:
        lines += ['', '## Not equivalent or not checked', '']
        lines += [f'- `{m}`: {s} {d}'.rstrip() for m, s, d in failures]
    (ROOT / 'rq1/report_fama_subset.md').write_text('\n'.join(lines) + '\n')
    print(dict(counts))


if __name__ == '__main__':
    main()
