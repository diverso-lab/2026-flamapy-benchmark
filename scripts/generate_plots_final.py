"""Journal figures from the final RQ2 results (rq2_final = rq2_main with the SAT column from
rq2_sat_v2 and the BDD column from rq2_bdd_opt_nofast_v2), reusing the plot functions of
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


def plot_scalability_loglog(df: pd.DataFrame, out: Path) -> None:
    """First-call time against model size, both axes logarithmic: every finished run as a point,
    and the median per tool over log-spaced size bins as a line (no straight-line fit)."""
    success = df[(df['status'] == 'success') & df['num_features'].notna()
                 & df['operation'].isin(gp.SHARED_OPS)].copy()
    success = success[success['num_features'] > 0]
    ops = sorted(success['operation'].unique())
    # Two columns sized for the paper's text width (about 5 in), so that the fonts stay
    # readable once the figure is scaled to \linewidth; the legend takes the empty cell.
    ncols = 2; nrows = (len(ops) + ncols) // ncols
    fig, axes = gp.plt.subplots(nrows, ncols, figsize=(6.2, 2.45 * nrows))
    axes_flat = axes.flatten()
    edges = np.logspace(np.log10(3), np.log10(20000), 14)
    for i, op in enumerate(ops):
        ax = axes_flat[i]
        sub = success[success['operation'] == op]
        for solver in gp.SOLVER_ORDER:
            s_sub = sub[sub['solver'] == solver]
            if s_sub.empty:
                continue
            color = gp.SOLVER_PALETTE[solver]
            ax.scatter(s_sub['num_features'], s_sub['time_seconds'].clip(lower=1e-6),
                       color=color, alpha=0.2, s=4, linewidths=0)
            bins = pd.cut(s_sub['num_features'], edges)
            med = s_sub.groupby(bins, observed=True)['time_seconds'].median()
            centers = [b.mid for b in med.index]
            ax.plot(centers, med.values, color=color, linewidth=1.8, label=gp.SOLVER_LABELS[solver])
        ax.set_xscale('log'); ax.set_yscale('log')
        ax.set_title(op, fontsize=10)
        ax.set_xlabel('# features', fontsize=9); ax.set_ylabel('First-call time (s)', fontsize=9)
        ax.tick_params(labelsize=8)
        ax.grid(True, which='major', alpha=0.3)
    handles, labels = axes_flat[0].get_legend_handles_labels()
    for j in range(len(ops), len(axes_flat)):
        axes_flat[j].axis('off')
    axes_flat[len(ops)].legend(handles, labels, loc='center', fontsize=10, frameon=False)
    fig.tight_layout()
    fig.savefig(out / 'fig4_scalability.pdf'); fig.savefig(out / 'fig4_scalability.png')
    gp.plt.close(fig)
    print('  [4] fig4_scalability saved (log-log, binned medians)')


def plot_operation_ranking_paired(df: pd.DataFrame, out: Path) -> None:
    """Medians over the models on which every ranked tool finished, with n per operation."""
    ranked = ['pysat', 'bdd', 'z3', 'featureide']
    success = df[(df['status'] == 'success') & df['operation'].isin(gp.SHARED_OPS)
                 & df['solver'].isin(ranked)]
    rows, counts = [], {}
    for op, sub in success.groupby('operation'):
        done = sub.groupby('model_name')['solver'].nunique()
        common = set(done[done == len(ranked)].index)
        counts[op] = len(common)
        paired = sub[sub['model_name'].isin(common)]
        for solver, s_sub in paired.groupby('solver'):
            rows.append({'operation': op, 'solver': solver,
                         'median_time': s_sub['time_seconds'].median()})
    summary = pd.DataFrame(rows)
    ops = sorted(counts)
    # Sized for the paper's text width (about 5 in) so the bar labels stay readable.
    fig, ax = gp.plt.subplots(figsize=(6.4, 3.6))
    x = np.arange(len(ops)); width = 0.2
    offsets = np.linspace(-(len(ranked) - 1) / 2, (len(ranked) - 1) / 2, len(ranked)) * width
    floor = 1e-6
    for solver, offset in zip(ranked, offsets):
        vals = []
        for op in ops:
            row = summary[(summary['operation'] == op) & (summary['solver'] == solver)]
            vals.append(float(row['median_time'].values[0]) if len(row) else np.nan)
        bars = ax.bar(x + offset, vals, width=width * 0.9, bottom=floor, label=gp.SOLVER_LABELS[solver],
                      color=gp.SOLVER_PALETTE[solver], edgecolor='white', linewidth=0.4)
        for bar, v in zip(bars, vals):
            if not np.isnan(v):
                label = (f'{v*1000:.0f} ms' if v >= 1e-2 else f'{v*1000:.2g} ms' if v >= 1e-3 else f'{v*1e6:.0f} µs')
                ax.text(bar.get_x() + bar.get_width() / 2, v * 1.15, label, ha='center', va='bottom',
                        fontsize=7, rotation=90)
    ax.set_yscale('log')
    ax.set_ylim(floor, 10)
    ax.set_xticks(x)
    def two_lines(op: str) -> str:  # CamelCase split before its last word: 'Core\nFeatures'
        words = re.findall(r'[A-Z][a-z]*', op)
        return op if len(words) < 2 else ''.join(words[:-1]) + '\n' + words[-1]
    ax.set_xticklabels([f'{two_lines(op)}\n(n={counts[op]})' for op in ops], rotation=0, fontsize=8)
    ax.tick_params(axis='y', labelsize=8)
    ax.set_ylabel('Median first-call time (s)', fontsize=9)
    ax.legend(loc='lower center', bbox_to_anchor=(0.5, 1.0), ncol=4, fontsize=8, frameon=False)
    fig.tight_layout()
    fig.savefig(out / 'fig8_operation_ranking.pdf'); fig.savefig(out / 'fig8_operation_ranking.png')
    gp.plt.close(fig)
    print('  [8] fig8_operation_ranking saved (paired, n per operation:', counts, ')')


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
