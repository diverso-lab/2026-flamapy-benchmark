"""Replace one tool's rows for a subset of models with the rows of a rerun.

    python rq2/patch_results.py results/rq2_sat_v2 results/rq2_sat_auto results/rq2_sat_v3 \
        --tool flamapy-sat:glucose3

Every model that has rows in the PATCH directory loses its BASE rows (csv, done attempts and
values) and gets the PATCH ones; every other model keeps its BASE rows. OUT is a results
directory like the inputs, so `rq2/analyze.py ... --replace <tool>=OUT` consumes it. Use it for
the rq2_sat_auto rerun (the 130 models whose CNF changes with cnf_method='auto') so the SAT
column of the paper matches the released default without rerunning the other 1,408 models.
"""
from __future__ import annotations

import argparse
import csv
import json
import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def _stem(tool: str) -> str:
    return tool.replace(':', '_')


def _models_in(directory: Path, stem: str) -> set[str]:
    with open(directory / f'{stem}.csv', newline='') as fh:
        return {row['model_id'] for row in csv.DictReader(fh)}


def patch(base: Path, patch_dir: Path, out: Path, tool: str) -> dict[str, int]:
    stem = _stem(tool)
    replaced = _models_in(patch_dir, stem)
    out.mkdir(parents=True, exist_ok=True)

    kept = added = 0
    with open(base / f'{stem}.csv', newline='') as src, \
            open(patch_dir / f'{stem}.csv', newline='') as extra, \
            open(out / f'{stem}.csv', 'w', newline='') as dst:
        reader = csv.DictReader(src)
        writer = csv.DictWriter(dst, fieldnames=reader.fieldnames or [])
        writer.writeheader()
        for row in reader:
            if row['model_id'] not in replaced:
                writer.writerow(row)
                kept += 1
        for row in csv.DictReader(extra):
            writer.writerow(row)
            added += 1

    def done_lines(path: Path) -> list[str]:
        return [line for line in path.read_text().splitlines() if line.strip()]
    base_done = [line for line in done_lines(base / f'{stem}.done')
                 if line.split('\t')[0] not in replaced]
    (out / f'{stem}.done').write_text('\n'.join(base_done + done_lines(patch_dir / f'{stem}.done')) + '\n')

    with open(out / f'{stem}.values.jsonl', 'w') as dst:
        for line in open(base / f'{stem}.values.jsonl'):
            if line.strip() and json.loads(line)['model_id'] not in replaced:
                dst.write(line if line.endswith('\n') else line + '\n')
        for line in open(patch_dir / f'{stem}.values.jsonl'):
            if line.strip():
                dst.write(line if line.endswith('\n') else line + '\n')

    for name in ('config.json', 'runs.jsonl'):
        if (patch_dir / name).exists():
            shutil.copy(patch_dir / name, out / f'patch_{name}')
        if (base / name).exists():
            shutil.copy(base / name, out / name)
    (out / 'PATCHED.md').write_text(
        f'# Patched results\n\n`{tool}`: rows of {len(replaced)} models taken from `{patch_dir}` '
        f'({added} rows), the rest from `{base}` ({kept} rows).\n')
    return {'models_replaced': len(replaced), 'rows_kept': kept, 'rows_added': added}


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('base'); ap.add_argument('patch'); ap.add_argument('out')
    ap.add_argument('--tool', default='flamapy-sat:glucose3')
    args = ap.parse_args()
    summary = patch(ROOT / args.base, ROOT / args.patch, ROOT / args.out, args.tool)
    print(json.dumps(summary))


if __name__ == '__main__':
    main()
