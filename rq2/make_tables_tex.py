"""LaTeX fragments for the paper from rq2/tables_<run>/: the full first-call table (every tool,
every size bin, n per cell) and the paired comparison against the SAT baseline.

    python rq2/make_tables_tex.py [--tables rq2/tables_rq2_final] [--out rq2/tables_rq2_final]

Writes table5.tex (tabular body for the performance table) and paired.tex. Rerun after the
rq2_bdd_final / rq2_sat_auto reruns are spliced in.
"""
from __future__ import annotations

import argparse
import csv
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
TOOLS = [('flamapy-sat:glucose3', 'SAT'), ('flamapy-bdd', 'BDD'), ('flamapy-z3', 'Z3'),
         ('fama-sat4j', 'FaMa-Sat4j'), ('fama-choco', 'FaMa-Choco'), ('featureide', 'FeatureIDE')]
OPS = ['Satisfiable', 'CoreFeatures', 'DeadFeatures', 'FalseOptionalFeatures', 'ConfigurationsNumber']
BINS = ['1-50', '51-100', '101-200', '201-500', '501-1000', '1001-5000', '>5000']
BIN_LABEL = {'1-50': '$\\leq$50', '51-100': '51--100', '101-200': '101--200', '201-500': '201--500',
             '501-1000': '501--1000', '1001-5000': '1001--5000', '>5000': '$>$5000'}
NOT_OFFERED = {('fama-sat4j', 'CoreFeatures')}


def fmt_ms(seconds: float) -> str:
    ms = seconds * 1000
    if ms >= 1000:
        return f'{ms:,.0f}'.replace(',', '\\,')
    if ms >= 100:
        return f'{ms:.0f}'
    if ms >= 10:
        return f'{ms:.1f}'
    return f'{ms:.2f}'


def table5(tables: Path) -> str:
    rows = {}
    with open(tables / 'op_times.csv', newline='') as fh:
        for r in csv.DictReader(fh):
            rows[(r['tool'], r['operation'], r['size_bin'])] = r
    # One group-heading row per operation (as in the paper's Table 2) instead of a multirow
    # column, so that the table fits the text width.
    lines = ['\\begin{tabular*}{\\linewidth}{@{\\extracolsep{\\fill}}l' + 'r' * len(TOOLS) + '@{}}', '\\toprule',
             '\\textbf{Features} & ' + ' & '.join(f'\\textbf{{{label}}}' for _, label in TOOLS) + ' \\\\', '\\midrule']
    for op in OPS:
        lines.append(f'\\multicolumn{{{len(TOOLS) + 1}}}{{l}}{{\\textit{{{op}}}}} \\\\')
        for b in BINS:
            cells = []
            for tool, _ in TOOLS:
                if (tool, op) in NOT_OFFERED:
                    cells.append('n/a'); continue
                r = rows.get((tool, op, b))
                if r is None or not r['median_first_s'] or int(r['n_solved'] or 0) == 0:
                    cells.append('---'); continue
                n = int(r['n_solved']); cell = fmt_ms(float(r['median_first_s']))
                cells.append(f'{cell} ({n})' if n < 5 else cell)
            lines.append(f'  {BIN_LABEL[b]} & ' + ' & '.join(cells) + ' \\\\')
        lines.append('\\midrule')
    lines[-1] = '\\bottomrule'
    lines.append('\\end{tabular*}')
    return '\n'.join(lines) + '\n'


def paired(tables: Path) -> str:
    label = dict(TOOLS)
    lines = ['\\begin{tabular*}{\\linewidth}{@{\\extracolsep{\\fill}}llrrrrrl@{}}', '\\toprule',
             '\\textbf{Tool} & \\textbf{Operation} & $n$ & \\textbf{First call} & \\textbf{Warm} & $p$ (Holm) & $\\hat{A}_{12}$ & \\textbf{Effect} \\\\', '\\midrule']
    with open(tables / 'paired.csv', newline='') as fh:
        current = None
        for r in csv.DictReader(fh):
            if current is not None and r['tool'] != current:
                lines.append('\\midrule')
            current = r['tool']
            def num(v, fmt):
                return fmt.format(float(v)) if v not in ('', None) else '---'
            p = float(r['p_holm']) if r['p_holm'] else None
            ptxt = '---' if p is None else ('$<$0.001' if p < 0.001 else f'{p:.3f}')
            lines.append(f"{label.get(r['tool'], r['tool'])} & {r['operation']} & {r['n']} & {num(r['median_ratio'], '{:.2f}$\\times$')} & {num(r.get('median_warm_ratio'), '{:.2f}$\\times$')} & {ptxt} & {num(r['a12'], '{:.2f}')} & {r['magnitude'] or '---'} \\\\")
    lines += ['\\bottomrule', '\\end{tabular*}']
    return '\n'.join(lines) + '\n'


def main() -> None:
    ap = argparse.ArgumentParser(); ap.add_argument('--tables', default='rq2/tables_rq2_final'); ap.add_argument('--out', default=None)
    a = ap.parse_args()
    tables = ROOT / a.tables; out = ROOT / (a.out or a.tables)
    (out / 'table5.tex').write_text(table5(tables)); (out / 'paired.tex').write_text(paired(tables))
    print('wrote', out / 'table5.tex', 'and', out / 'paired.tex')


if __name__ == '__main__':
    main()
