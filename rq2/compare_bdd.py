"""Three BDD variants on the RQ2 models: pinned develop vs the optimizations with and without `fast`.

    .venv/bin/python rq2/compare_bdd.py [--pinned results/rq2_main] [--opt results/rq2_bdd_opt]
                                        [--nofast results/rq2_bdd_opt_nofast]

  pinned   flamapy-bdd at the commit pinned in campaign/flamapy_commits.txt (rq2_main)
  opt      bdd_metamodel with the BDD optimizations + flamapy-cudd (native Logic2BDD builder)
  nofast   the same optimizations without flamapy-cudd (builder='python')

Same machine, models, operations, repetitions, timeout and CPUs. Writes rq2/report_bdd_variants.md:
coverage, compile (transform) times by size, first-call operation times on the models every
variant compiled, and the agreement of the results with each other and with the SAT solver.
"""
from __future__ import annotations

import argparse
import collections
import json
import statistics as st
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from rq1.common import feature_names, load_values, manifest, normalise  # noqa: E402
from rq2.analyze import BINS, ROOT, bin_of, fmt_ms, load  # noqa: E402

OPS = ('Satisfiable', 'CoreFeatures', 'DeadFeatures', 'FalseOptionalFeatures', 'ConfigurationsNumber')


def summarise(res: Path) -> dict[str, object]:
    rows = [r for r in load(res) if r['tool'] == 'flamapy-bdd']
    out: dict[str, object] = {'models': set(), 'compiled': {}, 'transform_status': collections.Counter(),
                              'op0': collections.defaultdict(dict), 'size': {}}
    for r in rows:
        m = r['model_id']
        out['models'].add(m)
        out['size'][m] = int(r['n_features'] or 0)
        if r['step'] == 'transform':
            out['transform_status'][r['status']] += 1
            if r['status'] == 'success':
                out['compiled'][m] = float(r['time_s'])
        elif r['step'] == 'op' and r['rep'] == '0':
            out['op0'][m][r['operation']] = (r['status'], float(r['time_s']) if r['time_s'] else None)
    return out


def med(xs: list[float]) -> float | None:
    return st.median(xs) if xs else None


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument('--pinned', default='results/rq2_main')
    ap.add_argument('--opt', default='results/rq2_bdd_opt')
    ap.add_argument('--nofast', default='results/rq2_bdd_opt_nofast')
    args = ap.parse_args()
    paths = {'pinned': ROOT / args.pinned, 'opt': ROOT / args.opt, 'nofast': ROOT / args.nofast}
    var = {k: summarise(p) for k, p in paths.items()}
    names = list(var)
    lines = ['# BDD variants on the RQ2 models', '',
             '`pinned` = flamapy-bdd at the pinned develop commit (rq2_main); `opt` = with the BDD',
             'optimizations and the optional `fast` package (flamapy-cudd, native Logic2BDD builder);',
             '`nofast` = the same optimizations without flamapy-cudd (builder `python`). Same machine,',
             'models, operations, 5 repetitions, 300 s timeout and CPUs. Times are first calls (rep 0).', '',
             '## Coverage', '', '| | ' + ' | '.join(names) + ' |', '|---|' + '---|' * len(names)]
    lines.append('| models | ' + ' | '.join(str(len(var[n]['models'])) for n in names) + ' |')
    lines.append('| BDD compiled (transform success) | ' + ' | '.join(str(len(var[n]['compiled'])) for n in names) + ' |')
    for op in OPS:
        lines.append(f'| {op} solved | ' + ' | '.join(
            str(sum(1 for d in var[n]['op0'].values() if d.get(op, ('',))[0] == 'success')) for n in names) + ' |')
    only = {n: set(var[n]['compiled']) - set().union(*(set(var[o]['compiled']) for o in names if o != n)) for n in names}
    lines += ['', 'Models compiled by one variant only: ' + ', '.join(f'{n} {len(only[n])}' for n in names) + '.',
              f"Compiled by opt but not pinned: {len(set(var['opt']['compiled']) - set(var['pinned']['compiled']))}; "
              f"by pinned but not opt: {len(set(var['pinned']['compiled']) - set(var['opt']['compiled']))}; "
              f"by nofast but not pinned: {len(set(var['nofast']['compiled']) - set(var['pinned']['compiled']))}.", '']

    # compile time by size, on all compiled models of each variant and on the common ones
    common = set.intersection(*(set(var[n]['compiled']) for n in names))
    lines += ['## Compile time (median, ms) by number of features', '',
              f'All compiled models of each variant, and in brackets the {len(common)} models all three compiled.', '',
              '| Features | ' + ' | '.join(names) + ' |', '|---|' + '---|' * len(names)]
    for lo, hi in BINS:
        label = f'{lo}-{hi}' if hi < 10 ** 9 else f'>{lo - 1}'
        cells = []
        for n in names:
            allx = [t for m, t in var[n]['compiled'].items() if bin_of(var[n]['size'][m]) == label]
            cx = [t for m, t in var[n]['compiled'].items() if m in common and bin_of(var[n]['size'][m]) == label]
            cells.append(f'{fmt_ms(med(allx))} (n={len(allx)}) [{fmt_ms(med(cx))}]'
                         if allx else '---')
        lines.append(f'| {label} | ' + ' | '.join(cells) + ' |')

    # paired ratios on common models
    lines += ['', '## Paired speed-up on the models all three compiled', '',
              'Median over models of time(variant) / time(pinned); < 1 = faster than pinned.', '',
              '| Step | n | opt / pinned | nofast / pinned | opt / nofast |', '|---|---|---|---|---|']

    def ratio(a: str, b: str, getter) -> tuple[int, float | None]:
        rs = []
        for m in common:
            x, y = getter(a, m), getter(b, m)
            if x and y and y > 0:
                rs.append(x / y)
        return len(rs), med(rs)

    def tr(n: str, m: str) -> float | None:
        return var[n]['compiled'].get(m)

    def opget(op: str):
        def g(n: str, m: str) -> float | None:
            s = var[n]['op0'].get(m, {}).get(op)
            return s[1] if s and s[0] == 'success' else None
        return g

    for label, g in [('transform (compile)', tr)] + [(op, opget(op)) for op in OPS]:
        n1, r1 = ratio('opt', 'pinned', g)
        _, r2 = ratio('nofast', 'pinned', g)
        _, r3 = ratio('opt', 'nofast', g)
        f = lambda r: f'{r:.3g}' if r is not None else '---'  # noqa: E731
        lines.append(f'| {label} | {n1} | {f(r1)} | {f(r2)} | {f(r3)} |')

    # correctness: values vs pinned and vs the SAT solver (Boolean models, unique feature names)
    models = manifest(ROOT / 'prepared/manifest.csv')
    vals = {n: load_values(p) for n, p in paths.items()}
    sat_vals = load_values(paths['pinned'])
    feats_cache: dict[str, list[str] | None] = {}

    def feats(mid: str):
        if mid not in feats_cache:
            try:
                feats_cache[mid] = feature_names(ROOT / models[mid]['path'])
            except Exception:  # noqa: BLE001
                feats_cache[mid] = None
        return feats_cache[mid]

    def bdd_value(n: str, key):
        return vals[n].get(key, {}).get('flamapy-bdd')

    agree = collections.Counter()
    examples = collections.defaultdict(list)
    keys = set().union(*(set(k for k, v in vals[n].items() if 'flamapy-bdd' in v) for n in names))
    for key in sorted(keys):
        mid, op = key
        if mid not in models or models[mid]['excluded']:
            continue
        boolean = models[mid].get('language_level', '').startswith('Major: BOOLEAN')
        fs = feats(mid)
        unique = fs is not None and len(set(fs)) == len(fs)
        sat = sat_vals.get(key, {}).get('flamapy-sat:glucose3')
        norm = {n: json.dumps(normalise(op, bdd_value(n, key), fs), sort_keys=True)
                for n in names if bdd_value(n, key) is not None}
        for n, v in norm.items():
            if n != 'pinned' and 'pinned' in norm:
                agree[(f'{n} vs pinned', v == norm['pinned'])] += 1
                if v != norm['pinned']:
                    examples[f'{n} vs pinned'].append((mid, op))
            if sat is not None and boolean and unique:
                same = v == json.dumps(normalise(op, sat, fs), sort_keys=True)
                agree[(f'{n} vs SAT', same)] += 1
                if not same:
                    examples[f'{n} vs SAT'].append((mid, op))
    lines += ['', '## Agreement of the results', '',
              'Feature lists compared as sets; "vs SAT" only on Boolean models. Models the manifest',
              'excludes (e.g. repeated feature names) are left out of every table.', '',
              '| Comparison | same | different |', '|---|---|---|']
    for c in ('opt vs pinned', 'nofast vs pinned', 'pinned vs SAT', 'opt vs SAT', 'nofast vs SAT'):
        lines.append(f'| {c} | {agree[(c, True)]} | {agree[(c, False)]} |')
    for c, ex in sorted(examples.items()):
        lines += ['', f'### {c}: different results', '']
        ops = collections.Counter(op for _, op in ex)
        lines.append('By operation: ' + ', '.join(f'{op} {k}' for op, k in ops.most_common()) + '.')
        lines += [f'* `{m}` {op}' for m, op in ex[:15]]
    out = ROOT / 'rq2/report_bdd_variants.md'
    out.write_text('\n'.join(lines) + '\n')
    print('\n'.join(lines))
    print(f'\nreport: {out.relative_to(ROOT)}')


if __name__ == '__main__':
    main()
