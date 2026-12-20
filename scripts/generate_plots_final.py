"""Journal figures from the final RQ2 results (rq2_final = rq2_main with the SAT column from
rq2_sat_v3 and the BDD column from rq2_bdd_final), reusing the plot functions of
generate_plots.py on a frame with the schema of the first campaign.

    python scripts/generate_plots_final.py [--out plots_final]

Figures: fig4_scalability (first call, six tools), fig6_pysat_variants (rq2_sat_solvers_v2 with
lingeling/cadical153 from v3), fig7_dataset_distribution (prepared/manifest.csv, 1,538 models),
fig8_operation_ranking (paired: medians over the models on which SAT, BDD, Z3 and FeatureIDE all
finished; FaMa is shown only where it runs, hence it is left out of the paired ranking).
"""
from __future__ import annotations

import argparse
import csv
import re
import sys
from pathlib import Path

import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'scripts'))
sys.path.insert(0, str(ROOT))
import generate_plots as gp  # noqa: E402
from rq2.analyze import load  # noqa: E402

TOOLS = {  # results dir, tool csv stem -> (solver, variant)
    ('results/rq2_sat_v3', 'flamapy-sat_glucose3'): ('pysat', 'glucose3'),
    ('results/rq2_bdd_final', 'flamapy-bdd'): ('bdd', ''),
    ('results/rq2_main', 'flamapy-z3'): ('z3', ''),
    ('results/rq2_main', 'fama-sat4j'): ('fama', 'sat4j'),
    ('results/rq2_main', 'fama-choco'): ('fama', 'choco'),
    ('results/rq2_main', 'featureide'): ('featureide', ''),
}
STATUS = {'success': 'success', 'timeout': 'timeout'}


def manifest() -> dict[str, tuple[int, int]]:
    with open(ROOT / 'prepared/manifest.csv', newline='') as fh:
        return {r['model_id']: (int(r['n_features'] or 0), int(r['n_constraints'] or 0))
                for r in csv.DictReader(fh) if not r['excluded'] and not r['duplicate_of']}


def rows_of(res_dir: str, stem: str, solver: str, variant: str, sizes) -> list[dict]:
    out = []
    for r in load(ROOT / res_dir):
        if r['tool'].replace(':', '_') != stem or r['step'] != 'op' or r['rep'] != '0':
            continue
        nf, nc = sizes.get(r['model_id'], (None, None))
        out.append({'model_name': r['model_id'], 'num_features': nf, 'num_constraints': nc,
                    'solver': solver, 'solver_variant': variant or r.get('tool', ''),
                    'operation': r['operation'], 'time_seconds': float(r['time_s'] or 'nan'),
                    'status': STATUS.get(r['status'], 'error'),
                    'timeout_reached': r['status'] == 'timeout', 'result_summary': ''})
    return out


def final_frame(sizes) -> pd.DataFrame:
    rows: list[dict] = []
    for (res_dir, stem), (solver, variant) in TOOLS.items():
        rows += rows_of(res_dir, stem, solver, variant, sizes)
    return pd.DataFrame(rows)


def variants_frame(sizes) -> pd.DataFrame:
    rows: list[dict] = []
    for res_dir, wanted in (('results/rq2_sat_solvers_v2', None),
                            ('results/rq2_sat_solvers_v3', {'lingeling', 'cadical153'})):
        for r in load(ROOT / res_dir):
            variant = r['tool'].split(':')[-1]
            if wanted is not None and variant not in wanted:
                continue
            if wanted is None and variant in {'lingeling', 'cadical153'}:
                continue
            if r['step'] != 'op' or r['rep'] != '0':
                continue
            nf, nc = sizes.get(r['model_id'], (None, None))
            rows.append({'model_name': r['model_id'], 'num_features': nf, 'num_constraints': nc,
                         'solver': 'pysat', 'solver_variant': variant, 'operation': r['operation'],
                         'time_seconds': float(r['time_s'] or 'nan'),
                         'status': STATUS.get(r['status'], 'error')})
    return pd.DataFrame(rows)


# Lines distinguished by colour, line style and marker, so the figure also reads in grayscale:
# Okabe-Ito colours that differ in lightness, one dash pattern and one marker per tool.
SCALABILITY_TOOLS = [  # (solver, solver_variant or None, label, style)
    ('pysat', None, 'flamapy SAT', dict(color='#0072B2', ls='-', marker='o', mfc='#0072B2')),
    ('bdd', None, 'flamapy BDD', dict(color='#E69F00', ls='--', marker='s', mfc='white')),
    ('z3', None, 'flamapy Z3', dict(color='#009E73', ls='-.', marker='^', mfc='#009E73')),
    ('featureide', None, 'FeatureIDE', dict(color='#CC79A7', ls=':', marker='D', mfc='white')),
    ('fama', 'sat4j', 'FaMa-Sat4j', dict(color='#000000', ls=(0, (5, 1.5, 1, 1.5, 1, 1.5)),
                                          marker='v', mfc='black')),
    ('fama', 'choco', 'FaMa-Choco', dict(color='#D55E00', ls=(0, (8, 2)), marker='P', mfc='white')),
]
SCALABILITY_OPS = ['Satisfiable', 'CoreFeatures', 'DeadFeatures', 'FalseOptionalFeatures',
                   'ConfigurationsNumber']


def plot_scalability_loglog(df: pd.DataFrame, out: Path) -> None:
    """First-call time against model size, both axes logarithmic: per tool, the median over
    log-spaced size bins (bins with at least three finished runs) as a line, and the
    interquartile range of the same bins as a shaded band. FaMa's two reasoners are drawn
    separately."""
    success = df[(df['status'] == 'success') & df['num_features'].notna()
                 & df['operation'].isin(SCALABILITY_OPS)].copy()
    success = success[success['num_features'] > 0]
    gp.plt.rcParams.update({'font.family': 'serif', 'font.size': 8})
    # Two rows of three panels; the legend takes the sixth cell.
    fig, axes = gp.plt.subplots(2, 3, figsize=(6.2, 4.6), sharex=True)
    flat = axes.flatten()
    edges = np.logspace(np.log10(3), np.log10(20000), 14)
    for i, op in enumerate(SCALABILITY_OPS):
        ax = flat[i]
        sub = success[success['operation'] == op]
        for solver, variant, label, st in SCALABILITY_TOOLS:
            t = sub[sub['solver'] == solver]
            if variant is not None:
                t = t[t['solver_variant'] == variant]
            if t.empty:
                continue
            g = t.groupby(pd.cut(t['num_features'], edges), observed=True)['time_seconds']
            med, q1, q3, n = g.median(), g.quantile(0.25), g.quantile(0.75), g.size()
            keep = (n >= 3).values
            if not keep.any():
                continue
            x = np.array([b.mid for b in med.index])[keep]
            ax.fill_between(x, q1.values[keep].clip(min=1e-6), q3.values[keep].clip(min=1e-6),
                            color=st['color'], alpha=0.15, linewidth=0)
            ax.plot(x, med.values[keep].clip(min=1e-6), color=st['color'], linestyle=st['ls'],
                    linewidth=1.2, marker=st['marker'], markersize=3.2, markerfacecolor=st['mfc'],
                    markeredgecolor=st['color'], markeredgewidth=0.8, label=label)
        ax.set_xscale('log'); ax.set_yscale('log'); ax.set_xlim(3, 20000)
        ax.set_title(op, fontsize=8.5)
        ax.grid(True, which='major', color='0.85', linewidth=0.5)
        ax.tick_params(labelsize=7)
        if i % 3 == 0:
            ax.set_ylabel('First-call time (s)', fontsize=8)
        # Every panel names its x axis: the top row is not read against the bottom one.
        ax.set_xlabel('Number of features', fontsize=8)
        ax.set_xticks([1e1, 1e2, 1e3, 1e4])
        ax.xaxis.set_tick_params(labelbottom=True)
    flat[5].axis('off')
    handles, labels = flat[0].get_legend_handles_labels()
    for ax in flat[1:5]:  # a tool missing from the first panel still gets a legend entry
        for h, lab in zip(*ax.get_legend_handles_labels()):
            if lab not in labels:
                handles.append(h); labels.append(lab)
    flat[5].legend(handles, labels, loc='center', frameon=False, fontsize=8, handlelength=3)
    fig.tight_layout()
    fig.savefig(out / 'fig4_scalability.pdf'); fig.savefig(out / 'fig4_scalability.png', dpi=200)
    gp.plt.close(fig)
    print('  [4] fig4_scalability saved (log-log, binned medians and IQR, B&W-safe)')


def plot_operation_ranking_paired(df: pd.DataFrame, out: Path) -> None:
    """Distribution of the first-call time over the models on which every ranked tool finished.

    One horizontal box per tool inside each operation, on a logarithmic time axis: the box is
    the interquartile range, the line the median (its value is written at the right), the
    whiskers reach the last model within 1.5 IQR of the box, computed on log10(time), and the
    dots are the models beyond. Rows are named, so the figure does not depend on colour."""
    ranked = ['pysat', 'bdd', 'z3', 'featureide']
    style = {solver: (label, st) for solver, _variant, label, st in SCALABILITY_TOOLS
             if solver in ranked}
    success = df[(df['status'] == 'success') & df['operation'].isin(SCALABILITY_OPS)
                 & df['solver'].isin(ranked)]
    times, counts = {}, {}
    for op, sub in success.groupby('operation'):
        done = sub.groupby('model_name')['solver'].nunique()
        common = set(done[done == len(ranked)].index)
        counts[op] = len(common)
        paired = sub[sub['model_name'].isin(common)]
        for solver, s_sub in paired.groupby('solver'):
            times[(op, solver)] = s_sub['time_seconds'].to_numpy(dtype=float)
    ops = [op for op in SCALABILITY_OPS if op in counts]

    def fmt(v: float) -> str:
        return (f'{v:.1f} s' if v >= 1 else f'{v*1000:.0f} ms' if v >= 1e-2
                else f'{v*1000:.2g} ms' if v >= 1e-3 else f'{v*1e6:.0f} µs')

    def box_stats(values: np.ndarray) -> dict:
        logs = np.log10(np.clip(values, 1e-7, None))
        q1, med, q3 = np.percentile(logs, [25, 50, 75])
        iqr = q3 - q1
        inside = logs[(logs >= q1 - 1.5 * iqr) & (logs <= q3 + 1.5 * iqr)]
        fliers = logs[(logs < q1 - 1.5 * iqr) | (logs > q3 + 1.5 * iqr)]
        return {'q1': 10 ** q1, 'med': 10 ** med, 'q3': 10 ** q3, 'whislo': 10 ** inside.min(),
                'whishi': 10 ** inside.max(), 'fliers': 10 ** fliers}

    gp.plt.rcParams.update({'font.family': 'serif', 'font.size': 8})
    fig, ax = gp.plt.subplots(figsize=(6.2, 5.0))
    step, gap = 1.0, 1.5
    y, yticks, ylabels, medians = 0.0, [], [], {}
    for op in ops:
        ax.text(0.0, y - 0.95, f'{op} (n = {counts[op]:,})'.replace(',', ' '), transform=ax.get_yaxis_transform(),
                ha='left', va='center', fontsize=8, fontweight='bold')
        for solver in ranked:
            values = times.get((op, solver))
            label, st = style[solver]
            if values is not None and len(values):
                b = box_stats(values)
                medians[(op, solver)] = b['med']
                ax.bxp([b], positions=[y], vert=False, widths=0.62, patch_artist=True, manage_ticks=False,
                       boxprops=dict(facecolor=st['color'], alpha=0.30, edgecolor=st['color'], linewidth=0.9),
                       medianprops=dict(color='black', linewidth=1.3),
                       whiskerprops=dict(color=st['color'], linewidth=0.9),
                       capprops=dict(color=st['color'], linewidth=0.9),
                       flierprops=dict(marker='o', markersize=1.6, markerfacecolor=st['color'],
                                       markeredgecolor='none', alpha=0.35))
                ax.text(1.01, y, fmt(b['med']), transform=ax.get_yaxis_transform(), ha='left',
                        va='center', fontsize=7, color='black')
            yticks.append(y); ylabels.append(label)
            y += step
        y += gap
    ax.text(1.01, -1.0, 'median', transform=ax.get_yaxis_transform(), ha='left', va='center',
            fontsize=7, fontstyle='italic')
    ax.set_xscale('log')
    lo = min(v.min() for v in times.values()); hi = max(v.max() for v in times.values())
    ax.set_xlim(10 ** np.floor(np.log10(lo)), 10 ** np.ceil(np.log10(hi)))
    decades = {1e-6: '1 µs', 1e-5: '10 µs', 1e-4: '100 µs', 1e-3: '1 ms', 1e-2: '10 ms',
               1e-1: '100 ms', 1e0: '1 s', 1e1: '10 s', 1e2: '100 s', 1e3: '1 000 s'}
    shown = [d for d in decades if ax.get_xlim()[0] <= d <= ax.get_xlim()[1]]
    ax.set_xticks(shown); ax.set_xticklabels([decades[d] for d in shown])
    ax.xaxis.set_minor_locator(gp.plt.NullLocator())
    ax.set_ylim(y - gap - step / 2 + 0.15, -1.5)
    ax.set_yticks(yticks); ax.set_yticklabels(ylabels, fontsize=7.5)
    ax.tick_params(axis='y', length=0)
    ax.tick_params(axis='x', labelsize=7.5)
    ax.grid(True, axis='x', which='major', color='0.9', linewidth=0.5, zorder=0)
    ax.grid(False, axis='y')
    ax.set_axisbelow(True)
    for side in ('top', 'right', 'left'):
        ax.spines[side].set_visible(False)
    ax.spines['bottom'].set_color('0.6'); ax.spines['bottom'].set_linewidth(0.6)
    ax.set_xlabel('First-call time (logarithmic scale)', fontsize=8)
    fig.tight_layout()
    fig.subplots_adjust(right=0.90)
    fig.savefig(out / 'fig8_operation_ranking.pdf')
    fig.savefig(out / 'fig8_operation_ranking.png', dpi=200)
    gp.plt.close(fig)
    print('  [8] fig8_operation_ranking saved (paired box plots, n per operation:', counts, ')')
    print('      medians:', {k: fmt(v) for k, v in sorted(medians.items())})


def main() -> None:
    ap = argparse.ArgumentParser(); ap.add_argument('--out', default='plots_final')
    args = ap.parse_args()
    out = ROOT / args.out; out.mkdir(parents=True, exist_ok=True)
    gp.SOLVER_ORDER = ['pysat', 'bdd', 'z3', 'fama', 'featureide']
    gp.SOLVER_LABELS = {'pysat': 'flamapy SAT', 'bdd': 'flamapy BDD', 'z3': 'flamapy Z3',
                        'fama': 'FaMa', 'featureide': 'FeatureIDE'}
    gp.SOLVER_PALETTE = {'pysat': '#4C72B0', 'bdd': '#DD8452', 'z3': '#55A868',
                         'fama': '#C44E52', 'featureide': '#8172B2'}
    sizes = manifest()
    df = final_frame(sizes)
    print(f'final frame: {len(df):,} rows, {df["model_name"].nunique()} models, tools',
          sorted(df['solver'].unique()))
    plot_scalability_loglog(df, out)
    plot_operation_ranking_paired(df, out)
    variants = variants_frame(sizes)
    print(f'variants frame: {len(variants):,} rows, variants', sorted(variants['solver_variant'].unique()))
    gp.plot_pysat_variants(variants, out)
    models = pd.DataFrame([{'model_name': m, 'num_features': f, 'num_constraints': c}
                           for m, (f, c) in sizes.items()])
    gp.plot_dataset_distribution(models, out)
    print('models in the distribution figure:', len(models))


if __name__ == '__main__':
    main()
