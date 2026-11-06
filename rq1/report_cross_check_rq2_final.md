# RQ1 differential testing: rq2_final

Results: `results/rq2_main`. A result counts only when the tool finished within the timeout. Feature lists are restricted to the features declared in the model (FeatureIDE helper features removed: {'featureide': 18223, 'fama-choco': 22}).

Values of `flamapy-sat:glucose3` taken from `results/rq2_sat_v2` (`--replace`).
## Agreement with the majority answer

agree / compared (minority = differs from a strict majority; tie = no majority).

| Operation | flamapy-sat:glucose3 | flamapy-bdd | flamapy-z3 | fama-sat4j | fama-choco | featureide |
|---|---|---|---|---|---|---|
| Satisfiable | 1534/1534 | 1342/1342 | 1528/1534 (minority 6) | 1059/1060 (minority 1) | 1059/1059 | 1488/1488 |
| CoreFeatures | 1533/1534 (tie 1) | 1335/1342 (minority 7) | 1521/1528 (tie 1, minority 6) |  | 942/948 (minority 6) | 1488/1488 |
| DeadFeatures | 1532/1534 (tie 2) | 1341/1342 (tie 1) | 1520/1528 (tie 2, minority 6) | 1058/1058 | 1054/1054 | 1479/1488 (minority 8, tie 1) |
| FalseOptionalFeatures | 1533/1534 (tie 1) | 1337/1337 | 1523/1530 (tie 1, minority 6) | 1058/1058 | 1059/1059 | 1481/1488 (minority 7) |
| ConfigurationsNumber | 1129/1129 | 1211/1215 (tie 4) | 1015/1021 (minority 3, tie 3) | 861/862 (tie 1) | 961/961 | 1083/1083 |

## Pairwise agreement

| Operation | Tool A | Tool B | agree | disagree |
|---|---|---|---|---|
| ConfigurationsNumber | fama-choco | featureide | 856 | 0 |
| ConfigurationsNumber | fama-sat4j | fama-choco | 858 | 0 |
| ConfigurationsNumber | fama-sat4j | featureide | 857 | 0 |
| ConfigurationsNumber | flamapy-bdd | fama-choco | 961 | 0 |
| ConfigurationsNumber | flamapy-bdd | fama-sat4j | 861 | 1 |
| ConfigurationsNumber | flamapy-bdd | featureide | 1081 | 0 |
| ConfigurationsNumber | flamapy-bdd | flamapy-z3 | 1013 | 6 |
| ConfigurationsNumber | flamapy-sat:glucose3 | fama-choco | 877 | 0 |
| ConfigurationsNumber | flamapy-sat:glucose3 | fama-sat4j | 861 | 0 |
| ConfigurationsNumber | flamapy-sat:glucose3 | featureide | 1083 | 0 |
| ConfigurationsNumber | flamapy-sat:glucose3 | flamapy-bdd | 1127 | 0 |
| ConfigurationsNumber | flamapy-sat:glucose3 | flamapy-z3 | 1015 | 3 |
| ConfigurationsNumber | flamapy-z3 | fama-choco | 812 | 0 |
| ConfigurationsNumber | flamapy-z3 | fama-sat4j | 814 | 0 |
| ConfigurationsNumber | flamapy-z3 | featureide | 1015 | 0 |
| CoreFeatures | fama-choco | featureide | 942 | 6 |
| CoreFeatures | flamapy-bdd | fama-choco | 942 | 6 |
| CoreFeatures | flamapy-bdd | featureide | 1324 | 7 |
| CoreFeatures | flamapy-bdd | flamapy-z3 | 1327 | 13 |
| CoreFeatures | flamapy-sat:glucose3 | fama-choco | 942 | 6 |
| CoreFeatures | flamapy-sat:glucose3 | featureide | 1486 | 0 |
| CoreFeatures | flamapy-sat:glucose3 | flamapy-bdd | 1335 | 7 |
| CoreFeatures | flamapy-sat:glucose3 | flamapy-z3 | 1519 | 7 |
| CoreFeatures | flamapy-z3 | fama-choco | 942 | 6 |
| CoreFeatures | flamapy-z3 | featureide | 1482 | 0 |
| DeadFeatures | fama-choco | featureide | 1052 | 1 |
| DeadFeatures | fama-sat4j | fama-choco | 1054 | 0 |
| DeadFeatures | fama-sat4j | featureide | 1056 | 1 |
| DeadFeatures | flamapy-bdd | fama-choco | 1048 | 0 |
| DeadFeatures | flamapy-bdd | fama-sat4j | 1050 | 0 |
| DeadFeatures | flamapy-bdd | featureide | 1323 | 8 |
| DeadFeatures | flamapy-bdd | flamapy-z3 | 1333 | 7 |
| DeadFeatures | flamapy-sat:glucose3 | fama-choco | 1054 | 0 |
| DeadFeatures | flamapy-sat:glucose3 | fama-sat4j | 1058 | 0 |
| DeadFeatures | flamapy-sat:glucose3 | featureide | 1477 | 9 |
| DeadFeatures | flamapy-sat:glucose3 | flamapy-bdd | 1342 | 0 |
| DeadFeatures | flamapy-sat:glucose3 | flamapy-z3 | 1518 | 8 |
| DeadFeatures | flamapy-z3 | fama-choco | 1054 | 0 |
| DeadFeatures | flamapy-z3 | fama-sat4j | 1058 | 0 |
| DeadFeatures | flamapy-z3 | featureide | 1474 | 8 |
| FalseOptionalFeatures | fama-choco | featureide | 1057 | 1 |
| FalseOptionalFeatures | fama-sat4j | fama-choco | 1058 | 0 |
| FalseOptionalFeatures | fama-sat4j | featureide | 1056 | 1 |
| FalseOptionalFeatures | flamapy-bdd | fama-choco | 1046 | 0 |
| FalseOptionalFeatures | flamapy-bdd | fama-sat4j | 1046 | 0 |
| FalseOptionalFeatures | flamapy-bdd | featureide | 1320 | 6 |
| FalseOptionalFeatures | flamapy-bdd | flamapy-z3 | 1329 | 6 |
| FalseOptionalFeatures | flamapy-sat:glucose3 | fama-choco | 1059 | 0 |
| FalseOptionalFeatures | flamapy-sat:glucose3 | fama-sat4j | 1058 | 0 |
| FalseOptionalFeatures | flamapy-sat:glucose3 | featureide | 1479 | 7 |
| FalseOptionalFeatures | flamapy-sat:glucose3 | flamapy-bdd | 1337 | 0 |
| FalseOptionalFeatures | flamapy-sat:glucose3 | flamapy-z3 | 1521 | 7 |
| FalseOptionalFeatures | flamapy-z3 | fama-choco | 1059 | 0 |
| FalseOptionalFeatures | flamapy-z3 | fama-sat4j | 1058 | 0 |
| FalseOptionalFeatures | flamapy-z3 | featureide | 1477 | 7 |
| Satisfiable | fama-choco | featureide | 1058 | 0 |
| Satisfiable | fama-sat4j | fama-choco | 1059 | 0 |
| Satisfiable | fama-sat4j | featureide | 1058 | 1 |
| Satisfiable | flamapy-bdd | fama-choco | 1050 | 0 |
| Satisfiable | flamapy-bdd | fama-sat4j | 1050 | 1 |
| Satisfiable | flamapy-bdd | featureide | 1331 | 0 |
| Satisfiable | flamapy-bdd | flamapy-z3 | 1334 | 6 |
| Satisfiable | flamapy-sat:glucose3 | fama-choco | 1059 | 0 |
| Satisfiable | flamapy-sat:glucose3 | fama-sat4j | 1059 | 1 |
| Satisfiable | flamapy-sat:glucose3 | featureide | 1486 | 0 |
| Satisfiable | flamapy-sat:glucose3 | flamapy-bdd | 1342 | 0 |
| Satisfiable | flamapy-sat:glucose3 | flamapy-z3 | 1526 | 6 |
| Satisfiable | flamapy-z3 | fama-choco | 1059 | 0 |
| Satisfiable | flamapy-z3 | fama-sat4j | 1059 | 1 |
| Satisfiable | flamapy-z3 | featureide | 1488 | 0 |

64 (model, operation) pairs with any disagreement: `rq1/disagreements_rq2_final.csv`.
