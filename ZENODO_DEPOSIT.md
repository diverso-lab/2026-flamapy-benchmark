# Zenodo deposit for the SoSyM revision (to be published by the maintainer after flamapy 2.9.0)

New version of https://doi.org/10.5281/zenodo.20156322 ("flamapy: replication package of the
correctness and performance studies"). Publish only after flamapy 2.9.0 is on PyPI and the two
pending lab reruns (`rq2_bdd_final`, `rq2_sat_auto`) are spliced in; then paste the new DOI into
the paper's Open science section and the response letter.

## Files to upload

| Path in the deposit | Source | Notes |
|---|---|---|
| `README.md` | this file, renamed | what is inside and how to rerun |
| `manifest.csv` | `prepared/manifest.csv` | 1,611 UVLHub files, the 1,538 analysable models, exclusion reasons |
| `models/` | `models/` (git) | the 1,611 UVL files of the UVLHub bulk download of 13 March 2026 (1,538 analysable), byte-identical to `manifest.csv`; `models/README.md` gives the source, authors, DOI and licence (CC BY 4.0) of each of the 40 UVLHub datasets |
| `ids_cnf_auto_subset.json` | `prepared/ids_cnf_auto_subset.json` | the 130 models rerun for the `auto` CNF default |
| `configs/*.json` | `campaign/configs/` and `results/*/config.json` | every campaign configuration, with the flamapy commits |
| `results/rq2_main/`, `results/rq2_sat_v2/`, `results/rq2_bdd_opt_nofast_v2/`, `results/rq2_sat_solvers_v2/`, `results/rq2_sat_solvers_v3/` | lab machine | per-tool `*.csv`, `*.done`, `*.values.jsonl`, `runs.jsonl` (not in git) |
| `results/rq2_bdd_final/`, `results/rq2_sat_auto/`, `results/rq2_sat_v3/` | lab machine, after the reruns | the BDD column at 2.9.0 and the SAT column with `cnf_method='auto'` |
| `results/rq1_oracle/`, `results/rq1_oracle_sat_v2/`, `results/rq1_fama_suite/` | lab machine | exhaustive oracle and test-suite results |
| `results/cnf_methods/final/` | this machine | encoding verification (`auto.jsonl`, `oracle.jsonl`, `resources.jsonl`, `report.md`) |
| `rq1/report_*.md`, `rq2/report_*.md`, `rq2/tables_rq2_final/*.csv` | git | the reports and tables the paper cites |
| `plots_final/*.pdf` | git | the paper's figures |
| `scripts/`, `rq1/*.py`, `rq2/*.py`, `campaign/*.py` | git | everything needed to regenerate reports, tables and figures |
| `flamapy-2.9.0-wheels.zip` | GitHub release asset of flamapy 2.9.0 | the exact wheels the campaigns ran (also pinned by commit in the configs) |

## Metadata

- Title: flamapy: correctness and performance studies on 1,538 UVLHub models (SoSyM revision, flamapy 2.9.0)
- Version 2 of the 2.9.0 package (new version of https://doi.org/10.5281/zenodo.24636539): adds the 1,538
  benchmark models (UVLHub snapshot of 13 March 2026) in `models/`, with the 73 excluded and duplicate files,
  because UVLHub has changed since the snapshot
- Related identifiers: the paper (isSupplementTo), https://github.com/diverso-lab/2026-flamapy-benchmark branch `sosym-revision` (isDerivedFrom), UVLHub bulk download of 2026-03-13 (isDerivedFrom), flamapy 2.9.0 on PyPI (requires)
- Keywords: automated analysis of feature models, UVL, benchmark, SAT, BDD, SMT, replication package
- Licence: data CC-BY-4.0; scripts LGPL-3.0 (as the flamapy repositories). The UVL models in `models/` stay
  under the CC BY 4.0 licence of their UVLHub datasets and belong to their authors (`models/README.md`)

## How to regenerate what the paper shows

```bash
python rq2/analyze.py results/rq2_main --replace flamapy-sat:glucose3=results/rq2_sat_v3 \
    --replace flamapy-bdd=results/rq2_bdd_final          # tables and report_rq2_final.md
python scripts/generate_plots_final.py --out plots_final  # Figures 7, 15, 16, 17
python rq1/check_cnf_methods.py results/cnf_methods/final  # encoding verification report
```
