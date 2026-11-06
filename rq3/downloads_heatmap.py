"""Figure 18 of the paper: monthly downloads of the seven flamapy packages (without mirrors), from
rq3/downloads_monthly.csv (the submitted heatmap's values up to March 2026, PyPI Stats' daily API
from April 2026; the `source` column says which).

    python rq3/downloads_heatmap.py [--out plots_final]
"""
import argparse, csv
from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np

ROOT = Path(__file__).resolve().parents[1]
ap = argparse.ArgumentParser(); ap.add_argument('--out', default='plots_final'); a = ap.parse_args()
ap_bq = ROOT / 'rq3/bigquery_monthly.csv'   # export of query 1 in rq3/bigquery_downloads.sql, if present
if ap_bq.exists():
    import collections
    monthly = collections.Counter()
    for r in csv.DictReader(open(ap_bq)):
        y, m = r['month'][:4], r['month'][5:7]
        monthly[(int(y), int(m))] += int(r['downloads'])
    rows = [{'year': y, 'month': m, 'downloads': v, 'source': 'BigQuery'} for (y, m), v in sorted(monthly.items())]
    print('using BigQuery export:', ap_bq)
else:
    rows = list(csv.DictReader(open(ROOT / 'rq3/downloads_monthly.csv')))
years = sorted({int(r['year']) for r in rows})
grid = np.full((len(years), 12), np.nan)
for r in rows:
    grid[years.index(int(r['year'])), int(r['month']) - 1] = int(r['downloads'])
fig, ax = plt.subplots(figsize=(12, 4.2))
im = ax.imshow(np.nan_to_num(grid), cmap='YlOrRd', aspect='auto')
ax.set_xticks(range(12)); ax.set_xticklabels(['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec'])
ax.set_yticks(range(len(years))); ax.set_yticklabels(years)
vmax = np.nanmax(grid)
for i in range(len(years)):
    for j in range(12):
        v = grid[i, j]
        if not np.isnan(v):
            ax.text(j, i, f'{int(v):,}', ha='center', va='center', fontsize=7,
                    color='white' if v > 0.6 * vmax else 'black')
ax.set_title('Monthly downloads of the flamapy packages (without mirrors)', fontsize=11)
fig.colorbar(im, ax=ax, label='Downloads')
fig.tight_layout()
out = ROOT / a.out; out.mkdir(exist_ok=True)
fig.savefig(out / 'fig_downloads_heatmap.pdf'); fig.savefig(out / 'fig_downloads_heatmap.png', dpi=200)
print('saved', out / 'fig_downloads_heatmap.pdf')
