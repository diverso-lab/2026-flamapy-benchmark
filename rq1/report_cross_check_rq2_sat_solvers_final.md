# RQ1 differential testing: rq2_sat_solvers_final

Results: `results/rq2_sat_solvers_v2`. A result counts only when the tool finished within the timeout. Feature lists are restricted to the features declared in the model (FeatureIDE helper features removed: none).

Values of `flamapy-sat:lingeling` taken from `results/rq2_sat_solvers_v3` (`--replace`).
Values of `flamapy-sat:cadical153` taken from `results/rq2_sat_solvers_v3` (`--replace`).
## Agreement with the majority answer

agree / compared (minority = differs from a strict majority; tie = no majority).

| Operation | flamapy-sat:glucose3 | flamapy-sat:glucose4 | flamapy-sat:minisat22 | flamapy-sat:lingeling | flamapy-sat:maplesat | flamapy-sat:cadical153 |
|---|---|---|---|---|---|---|
| Satisfiable | 1534/1534 | 1534/1534 | 1534/1534 | 1534/1534 | 1534/1534 | 1534/1534 |
| CoreFeatures | 1534/1534 | 1534/1534 | 1534/1534 | 1534/1534 | 1534/1534 | 1534/1534 |
| DeadFeatures | 1534/1534 | 1534/1534 | 1534/1534 | 1534/1534 | 1534/1534 | 1534/1534 |
| FalseOptionalFeatures | 1534/1534 | 1534/1534 | 1534/1534 | 1534/1534 | 1534/1534 | 1534/1534 |
| ConfigurationsNumber | 1103/1103 | 1114/1114 | 1117/1117 | 1098/1098 | 1113/1113 | 1105/1105 |

## Pairwise agreement

| Operation | Tool A | Tool B | agree | disagree |
|---|---|---|---|---|
| ConfigurationsNumber | flamapy-sat:glucose3 | flamapy-sat:cadical153 | 1100 | 0 |
| ConfigurationsNumber | flamapy-sat:glucose3 | flamapy-sat:glucose4 | 1103 | 0 |
| ConfigurationsNumber | flamapy-sat:glucose3 | flamapy-sat:lingeling | 1095 | 0 |
| ConfigurationsNumber | flamapy-sat:glucose3 | flamapy-sat:maplesat | 1103 | 0 |
| ConfigurationsNumber | flamapy-sat:glucose3 | flamapy-sat:minisat22 | 1103 | 0 |
| ConfigurationsNumber | flamapy-sat:glucose4 | flamapy-sat:cadical153 | 1103 | 0 |
| ConfigurationsNumber | flamapy-sat:glucose4 | flamapy-sat:lingeling | 1095 | 0 |
| ConfigurationsNumber | flamapy-sat:glucose4 | flamapy-sat:maplesat | 1111 | 0 |
| ConfigurationsNumber | flamapy-sat:glucose4 | flamapy-sat:minisat22 | 1114 | 0 |
| ConfigurationsNumber | flamapy-sat:lingeling | flamapy-sat:cadical153 | 1096 | 0 |
| ConfigurationsNumber | flamapy-sat:lingeling | flamapy-sat:maplesat | 1097 | 0 |
| ConfigurationsNumber | flamapy-sat:maplesat | flamapy-sat:cadical153 | 1104 | 0 |
| ConfigurationsNumber | flamapy-sat:minisat22 | flamapy-sat:cadical153 | 1105 | 0 |
| ConfigurationsNumber | flamapy-sat:minisat22 | flamapy-sat:lingeling | 1098 | 0 |
| ConfigurationsNumber | flamapy-sat:minisat22 | flamapy-sat:maplesat | 1113 | 0 |
| CoreFeatures | flamapy-sat:glucose3 | flamapy-sat:cadical153 | 1534 | 0 |
| CoreFeatures | flamapy-sat:glucose3 | flamapy-sat:glucose4 | 1534 | 0 |
| CoreFeatures | flamapy-sat:glucose3 | flamapy-sat:lingeling | 1534 | 0 |
| CoreFeatures | flamapy-sat:glucose3 | flamapy-sat:maplesat | 1534 | 0 |
| CoreFeatures | flamapy-sat:glucose3 | flamapy-sat:minisat22 | 1534 | 0 |
| CoreFeatures | flamapy-sat:glucose4 | flamapy-sat:cadical153 | 1534 | 0 |
| CoreFeatures | flamapy-sat:glucose4 | flamapy-sat:lingeling | 1534 | 0 |
| CoreFeatures | flamapy-sat:glucose4 | flamapy-sat:maplesat | 1534 | 0 |
| CoreFeatures | flamapy-sat:glucose4 | flamapy-sat:minisat22 | 1534 | 0 |
| CoreFeatures | flamapy-sat:lingeling | flamapy-sat:cadical153 | 1534 | 0 |
| CoreFeatures | flamapy-sat:lingeling | flamapy-sat:maplesat | 1534 | 0 |
| CoreFeatures | flamapy-sat:maplesat | flamapy-sat:cadical153 | 1534 | 0 |
| CoreFeatures | flamapy-sat:minisat22 | flamapy-sat:cadical153 | 1534 | 0 |
| CoreFeatures | flamapy-sat:minisat22 | flamapy-sat:lingeling | 1534 | 0 |
| CoreFeatures | flamapy-sat:minisat22 | flamapy-sat:maplesat | 1534 | 0 |
| DeadFeatures | flamapy-sat:glucose3 | flamapy-sat:cadical153 | 1534 | 0 |
| DeadFeatures | flamapy-sat:glucose3 | flamapy-sat:glucose4 | 1534 | 0 |
| DeadFeatures | flamapy-sat:glucose3 | flamapy-sat:lingeling | 1534 | 0 |
| DeadFeatures | flamapy-sat:glucose3 | flamapy-sat:maplesat | 1534 | 0 |
| DeadFeatures | flamapy-sat:glucose3 | flamapy-sat:minisat22 | 1534 | 0 |
| DeadFeatures | flamapy-sat:glucose4 | flamapy-sat:cadical153 | 1534 | 0 |
| DeadFeatures | flamapy-sat:glucose4 | flamapy-sat:lingeling | 1534 | 0 |
| DeadFeatures | flamapy-sat:glucose4 | flamapy-sat:maplesat | 1534 | 0 |
| DeadFeatures | flamapy-sat:glucose4 | flamapy-sat:minisat22 | 1534 | 0 |
| DeadFeatures | flamapy-sat:lingeling | flamapy-sat:cadical153 | 1534 | 0 |
| DeadFeatures | flamapy-sat:lingeling | flamapy-sat:maplesat | 1534 | 0 |
| DeadFeatures | flamapy-sat:maplesat | flamapy-sat:cadical153 | 1534 | 0 |
| DeadFeatures | flamapy-sat:minisat22 | flamapy-sat:cadical153 | 1534 | 0 |
| DeadFeatures | flamapy-sat:minisat22 | flamapy-sat:lingeling | 1534 | 0 |
| DeadFeatures | flamapy-sat:minisat22 | flamapy-sat:maplesat | 1534 | 0 |
| FalseOptionalFeatures | flamapy-sat:glucose3 | flamapy-sat:cadical153 | 1534 | 0 |
| FalseOptionalFeatures | flamapy-sat:glucose3 | flamapy-sat:glucose4 | 1534 | 0 |
| FalseOptionalFeatures | flamapy-sat:glucose3 | flamapy-sat:lingeling | 1534 | 0 |
| FalseOptionalFeatures | flamapy-sat:glucose3 | flamapy-sat:maplesat | 1534 | 0 |
| FalseOptionalFeatures | flamapy-sat:glucose3 | flamapy-sat:minisat22 | 1534 | 0 |
| FalseOptionalFeatures | flamapy-sat:glucose4 | flamapy-sat:cadical153 | 1534 | 0 |
| FalseOptionalFeatures | flamapy-sat:glucose4 | flamapy-sat:lingeling | 1534 | 0 |
| FalseOptionalFeatures | flamapy-sat:glucose4 | flamapy-sat:maplesat | 1534 | 0 |
| FalseOptionalFeatures | flamapy-sat:glucose4 | flamapy-sat:minisat22 | 1534 | 0 |
| FalseOptionalFeatures | flamapy-sat:lingeling | flamapy-sat:cadical153 | 1534 | 0 |
| FalseOptionalFeatures | flamapy-sat:lingeling | flamapy-sat:maplesat | 1534 | 0 |
| FalseOptionalFeatures | flamapy-sat:maplesat | flamapy-sat:cadical153 | 1534 | 0 |
| FalseOptionalFeatures | flamapy-sat:minisat22 | flamapy-sat:cadical153 | 1534 | 0 |
| FalseOptionalFeatures | flamapy-sat:minisat22 | flamapy-sat:lingeling | 1534 | 0 |
| FalseOptionalFeatures | flamapy-sat:minisat22 | flamapy-sat:maplesat | 1534 | 0 |
| Satisfiable | flamapy-sat:glucose3 | flamapy-sat:cadical153 | 1534 | 0 |
| Satisfiable | flamapy-sat:glucose3 | flamapy-sat:glucose4 | 1534 | 0 |
| Satisfiable | flamapy-sat:glucose3 | flamapy-sat:lingeling | 1534 | 0 |
| Satisfiable | flamapy-sat:glucose3 | flamapy-sat:maplesat | 1534 | 0 |
| Satisfiable | flamapy-sat:glucose3 | flamapy-sat:minisat22 | 1534 | 0 |
| Satisfiable | flamapy-sat:glucose4 | flamapy-sat:cadical153 | 1534 | 0 |
| Satisfiable | flamapy-sat:glucose4 | flamapy-sat:lingeling | 1534 | 0 |
| Satisfiable | flamapy-sat:glucose4 | flamapy-sat:maplesat | 1534 | 0 |
| Satisfiable | flamapy-sat:glucose4 | flamapy-sat:minisat22 | 1534 | 0 |
| Satisfiable | flamapy-sat:lingeling | flamapy-sat:cadical153 | 1534 | 0 |
| Satisfiable | flamapy-sat:lingeling | flamapy-sat:maplesat | 1534 | 0 |
| Satisfiable | flamapy-sat:maplesat | flamapy-sat:cadical153 | 1534 | 0 |
| Satisfiable | flamapy-sat:minisat22 | flamapy-sat:cadical153 | 1534 | 0 |
| Satisfiable | flamapy-sat:minisat22 | flamapy-sat:lingeling | 1534 | 0 |
| Satisfiable | flamapy-sat:minisat22 | flamapy-sat:maplesat | 1534 | 0 |

0 (model, operation) pairs with any disagreement: `rq1/disagreements_rq2_sat_solvers_final.csv`.
