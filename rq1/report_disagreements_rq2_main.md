# Cross-tool disagreements in rq2_main, classified

Source: `rq1/disagreements_rq2_main.csv`, from `rq1/cross_check.py results/rq2_main`: the
(model, operation) pairs where the tools that answered within 300 s disagree. Classified by hand
on 2026-11-05 with the manifest's language level, the SAT solver's satisfiability and the
models' feature names.

**Excluded since (decision 2026-11-05):** 13 models that repeat feature names (12 of them
`dataset_56/*_gft`, e.g. `axTLS_gft.uvl`: 30,925 features, 86 names). UVL requires unique names;
SAT, BDD and FeatureIDE identify features by name, so the copies merge and the tree becomes
contradictory (void), while Z3 keeps the copies apart and finds it satisfiable. They caused 44
of the 108 disagreements of the first analysis. `campaign/prepare.py` now excludes them
(`exclusion_reason` = repeated feature names), leaving 1,538 analysable models and the 64
disagreements below.

| Cases | Models | Cause | Verdict |
|---|---|---|---|
| 35 | 8 | Non-Boolean models (ARITHMETIC / TYPE level): Z3 reasons about the arithmetic and typed constraints, the Boolean tools drop them. | Expected semantic difference |
| 15 | 8 | Void models: FeatureIDE returns `[]` for dead and false-optional features; the others list them (vacuously true). | Convention (as in RQ1) |
| 7 | 7 | Pinned flamapy-bdd misses core features. Core = feature inclusion probability `>= 1.0` computed from float model counts. | Bug in pinned flamapy-bdd; see `rq2/report_bdd_variants.md` |
| 5 | 5 | FaMa-Choco leaves the root out of the core features (e.g. `fame_dbms_fm.uvl`). | FaMa |
| 2 | 1 | `dataset_5/uvl/berkeleydb.uvl`: FaMa-Sat4j says unsatisfiable (count 0), every other tool satisfiable; FaMa-Choco raises a NullPointerException on all operations. | FaMa (reader or our FaMa XML conversion of this model): to check |

Other non-results in rq2_main: 5 flamapy-sat memory-outs (Glucose `OutOfMemoryException`) counting
configurations by enumeration on `automotive01`, `automotive02_01`, `automotive02_03`,
`automotive2_4` and `linux-2.6.33.3`; FaMa-Sat4j does not implement CoreFeatures (1,060 errors)
and raises 2 NullPointerExceptions (DeadFeatures, FalseOptionalFeatures).
