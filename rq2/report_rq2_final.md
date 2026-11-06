# RQ2 report: rq2_final

Timeout 300 s for every tool, 5 repetitions, baseline for paired tests: `flamapy-sat:glucose3`. Tables in `rq2/tables_rq2_final/`.
Rows of `flamapy-sat:glucose3` taken from `results/rq2_sat_v2` (`--replace`).
Rows of `flamapy-bdd` taken from `results/rq2_bdd_opt_nofast_v2` (`--replace`).

## Coverage (repetition 0)

| Tool | Operation | models | success | timeout | error/crash | not run |
|---|---|---|---|---|---|---|
| flamapy-sat:glucose3 | Satisfiable | 1538 | 1534 | 0 | 0 | 4 |
| flamapy-sat:glucose3 | CoreFeatures | 1538 | 1534 | 0 | 0 | 4 |
| flamapy-sat:glucose3 | DeadFeatures | 1538 | 1534 | 0 | 0 | 4 |
| flamapy-sat:glucose3 | FalseOptionalFeatures | 1538 | 1534 | 0 | 0 | 4 |
| flamapy-sat:glucose3 | ConfigurationsNumber | 1538 | 1129 | 401 | 4 | 4 |
| flamapy-bdd | Satisfiable | 1538 | 1399 | 0 | 0 | 139 |
| flamapy-bdd | CoreFeatures | 1538 | 1399 | 0 | 0 | 139 |
| flamapy-bdd | DeadFeatures | 1538 | 1399 | 0 | 0 | 139 |
| flamapy-bdd | FalseOptionalFeatures | 1538 | 1399 | 0 | 0 | 139 |
| flamapy-bdd | ConfigurationsNumber | 1538 | 1399 | 0 | 0 | 139 |
| flamapy-z3 | Satisfiable | 1538 | 1534 | 0 | 0 | 4 |
| flamapy-z3 | CoreFeatures | 1538 | 1528 | 6 | 0 | 4 |
| flamapy-z3 | DeadFeatures | 1538 | 1528 | 6 | 0 | 4 |
| flamapy-z3 | FalseOptionalFeatures | 1538 | 1530 | 4 | 0 | 4 |
| flamapy-z3 | ConfigurationsNumber | 1538 | 1021 | 513 | 0 | 4 |
| fama-sat4j | Satisfiable | 1060 | 1060 | 0 | 0 | 0 |
| fama-sat4j | CoreFeatures | 1060 | 0 | 0 | 1060 | 0 |
| fama-sat4j | DeadFeatures | 1060 | 1058 | 1 | 1 | 0 |
| fama-sat4j | FalseOptionalFeatures | 1060 | 1058 | 1 | 1 | 0 |
| fama-sat4j | ConfigurationsNumber | 1060 | 862 | 198 | 0 | 0 |
| fama-choco | Satisfiable | 1060 | 1059 | 0 | 1 | 0 |
| fama-choco | CoreFeatures | 1060 | 948 | 111 | 1 | 0 |
| fama-choco | DeadFeatures | 1060 | 1054 | 5 | 1 | 0 |
| fama-choco | FalseOptionalFeatures | 1060 | 1059 | 0 | 1 | 0 |
| fama-choco | ConfigurationsNumber | 1060 | 961 | 98 | 1 | 0 |
| featureide | Satisfiable | 1538 | 1488 | 0 | 0 | 50 |
| featureide | CoreFeatures | 1538 | 1488 | 0 | 0 | 50 |
| featureide | DeadFeatures | 1538 | 1488 | 0 | 0 | 50 |
| featureide | FalseOptionalFeatures | 1538 | 1488 | 0 | 0 | 50 |
| featureide | ConfigurationsNumber | 1538 | 1083 | 405 | 0 | 50 |

## Median first-call time (ms) by number of features

### Satisfiable

| Features | flamapy-sat:glucose3 | flamapy-bdd | flamapy-z3 | fama-sat4j | fama-choco | featureide |
|---|---|---|---|---|---|---|
| 1-50 | 0.13 (n=1212) | 0.01 (n=1212) | 0.94 (n=1210) | 60.7 (n=947) | 146.0 (n=947) | 89.9 (n=1204) |
| 51-100 | 0.19 (n=113) | 0.01 (n=113) | 1.43 (n=113) | 66.5 (n=90) | 171.1 (n=89) | 94.3 (n=110) |
| 101-200 | 0.29 (n=23) | 0.01 (n=23) | 2.56 (n=23) | 73.2 (n=15) | 198.1 (n=15) | 99.2 (n=23) |
| 201-500 | 0.69 (n=20) | 0.01 (n=20) | 13.4 (n=20) | 105.1 (n=6) | 271.7 (n=6) | 123.0 (n=10) |
| 501-1000 | 0.84 (n=41) | 0.01 (n=29) | 18.0 (n=41) | 267.3 (n=1) | 373.0 (n=1) | 265.2 (n=14) |
| 1001-5000 | 2.40 (n=119) | 0.01 (n=2) | 38.9 (n=120) | 1,179 (n=1) | 764.9 (n=1) | 212.1 (n=120) |
| >5000 | 158.9 (n=6) | --- | 683.7 (n=7) | --- | --- | 526.6 (n=7) |

### CoreFeatures

| Features | flamapy-sat:glucose3 | flamapy-bdd | flamapy-z3 | fama-sat4j | fama-choco | featureide |
|---|---|---|---|---|---|---|
| 1-50 | 0.12 (n=1212) | 0.29 (n=1212) | 4.33 (n=1210) | --- | 56.8 (n=916) | 10.5 (n=1204) |
| 51-100 | 0.23 (n=113) | 1.05 (n=113) | 18.4 (n=113) | --- | 6,427 (n=30) | 23.4 (n=110) |
| 101-200 | 0.54 (n=23) | 2.59 (n=23) | 61.0 (n=23) | --- | 13,473 (n=2) | 36.1 (n=23) |
| 201-500 | 1.14 (n=20) | 269.4 (n=20) | 595.6 (n=20) | --- | --- | 63.2 (n=10) |
| 501-1000 | 1.37 (n=41) | 991.3 (n=29) | 961.5 (n=40) | --- | --- | 624.1 (n=14) |
| 1001-5000 | 3.86 (n=119) | 278.7 (n=2) | 1,597 (n=120) | --- | --- | 141.7 (n=120) |
| >5000 | 1,995 (n=6) | --- | 41,849 (n=2) | --- | --- | 4,059 (n=7) |

### DeadFeatures

| Features | flamapy-sat:glucose3 | flamapy-bdd | flamapy-z3 | fama-sat4j | fama-choco | featureide |
|---|---|---|---|---|---|---|
| 1-50 | 0.09 (n=1212) | 0.22 (n=1212) | 4.13 (n=1210) | 38.2 (n=947) | 70.6 (n=947) | 5.41 (n=1204) |
| 51-100 | 0.20 (n=113) | 0.95 (n=113) | 18.2 (n=113) | 179.2 (n=89) | 541.9 (n=89) | 9.06 (n=110) |
| 101-200 | 0.51 (n=23) | 2.44 (n=23) | 60.7 (n=23) | 639.9 (n=15) | 1,271 (n=13) | 17.6 (n=23) |
| 201-500 | 1.08 (n=20) | 271.4 (n=20) | 594.1 (n=20) | 2,226 (n=6) | 3,484 (n=4) | 29.7 (n=10) |
| 501-1000 | 1.31 (n=41) | 981.1 (n=29) | 960.6 (n=40) | 14,276 (n=1) | 14,875 (n=1) | 266.4 (n=14) |
| 1001-5000 | 3.75 (n=119) | 265.9 (n=2) | 1,605 (n=120) | --- | --- | 79.7 (n=120) |
| >5000 | 2,005 (n=6) | --- | 42,329 (n=2) | --- | --- | 2,484 (n=7) |

### FalseOptionalFeatures

| Features | flamapy-sat:glucose3 | flamapy-bdd | flamapy-z3 | fama-sat4j | fama-choco | featureide |
|---|---|---|---|---|---|---|
| 1-50 | 0.17 (n=1212) | 0.12 (n=1212) | 1.55 (n=1210) | 10.0 (n=947) | 23.3 (n=947) | 8.57 (n=1204) |
| 51-100 | 0.46 (n=113) | 0.84 (n=113) | 5.20 (n=113) | 49.3 (n=89) | 77.0 (n=89) | 12.5 (n=110) |
| 101-200 | 0.86 (n=23) | 3.23 (n=23) | 13.0 (n=23) | 201.7 (n=15) | 184.1 (n=15) | 15.2 (n=23) |
| 201-500 | 12.1 (n=20) | 2,706 (n=20) | 129.2 (n=20) | 866.7 (n=6) | 518.5 (n=6) | 33.8 (n=10) |
| 501-1000 | 29.8 (n=41) | 2,866 (n=29) | 215.1 (n=41) | 12,646 (n=1) | 4,140 (n=1) | 155.3 (n=14) |
| 1001-5000 | 18.2 (n=119) | 5,965 (n=2) | 315.3 (n=120) | --- | 78,976 (n=1) | 131.0 (n=120) |
| >5000 | 351.1 (n=6) | --- | 32,602 (n=3) | --- | --- | 312.0 (n=7) |

### ConfigurationsNumber

| Features | flamapy-sat:glucose3 | flamapy-bdd | flamapy-z3 | fama-sat4j | fama-choco | featureide |
|---|---|---|---|---|---|---|
| 1-50 | 0.70 (n=1099) | 0.12 (n=1212) | 108.0 (n=998) | 17.0 (n=846) | 9.99 (n=925) | 21.9 (n=1058) |
| 51-100 | 264.7 (n=25) | 0.40 (n=113) | 4,394 (n=19) | 732.3 (n=15) | 1,421 (n=34) | 1,558 (n=21) |
| 101-200 | 91.5 (n=4) | 0.96 (n=23) | 981.2 (n=3) | 29.9 (n=1) | 1,246 (n=2) | 55.6 (n=3) |
| 201-500 | --- | 102.2 (n=20) | --- | --- | --- | --- |
| 501-1000 | 54.7 (n=1) | 377.0 (n=29) | 20,628 (n=1) | --- | --- | 561.9 (n=1) |
| 1001-5000 | --- | 93.1 (n=2) | --- | --- | --- | --- |
| >5000 | --- | --- | --- | --- | --- | --- |

## Paired comparison with the baseline

| Tool | Operation | n | median ratio | Holm p | A12 | magnitude | tool faster on |
|---|---|---|---|---|---|---|---|
| flamapy-bdd | Satisfiable | 1398 | 0.0408 | 6.8e-229 | 0.00 | large | 100% |
| flamapy-bdd | CoreFeatures | 1398 | 2.55 | 2.9e-221 | 0.86 | large | 2% |
| flamapy-bdd | DeadFeatures | 1398 | 2.58 | 2.1e-219 | 0.83 | large | 2% |
| flamapy-bdd | FalseOptionalFeatures | 1398 | 0.819 | 0.033 | 0.40 | small | 65% |
| flamapy-bdd | ConfigurationsNumber | 1129 | 0.146 | 9.3e-170 | 0.16 | large | 91% |
| flamapy-z3 | Satisfiable | 1532 | 7.35 | 1.5e-250 | 0.92 | large | 0% |
| flamapy-z3 | CoreFeatures | 1526 | 40.7 | 1.3e-249 | 0.96 | large | 0% |
| flamapy-z3 | DeadFeatures | 1526 | 51.9 | 1.3e-249 | 0.96 | large | 0% |
| flamapy-z3 | FalseOptionalFeatures | 1528 | 9.9 | 6.3e-250 | 0.89 | large | 0% |
| flamapy-z3 | ConfigurationsNumber | 1018 | 163 | 1.9e-167 | 0.88 | large | 0% |
| fama-sat4j | Satisfiable | 1060 | 447 | 6.6e-174 | 1.00 | large | 0% |
| fama-sat4j | CoreFeatures | 0 | (too few paired models) | | | | |
| fama-sat4j | DeadFeatures | 1058 | 480 | 1e-173 | 1.00 | large | 0% |
| fama-sat4j | FalseOptionalFeatures | 1058 | 72.9 | 1e-173 | 1.00 | large | 0% |
| fama-sat4j | ConfigurationsNumber | 861 | 25.9 | 4.7e-142 | 0.80 | large | 0% |
| fama-choco | Satisfiable | 1059 | 1.08e+03 | 8.8e-174 | 1.00 | large | 0% |
| fama-choco | CoreFeatures | 948 | 544 | 4e-156 | 1.00 | large | 0% |
| fama-choco | DeadFeatures | 1054 | 853 | 3.6e-173 | 1.00 | large | 0% |
| fama-choco | FalseOptionalFeatures | 1059 | 143 | 8.8e-174 | 1.00 | large | 0% |
| fama-choco | ConfigurationsNumber | 877 | 12.8 | 3.9e-14 | 0.75 | large | 21% |
| featureide | Satisfiable | 1486 | 625 | 3.9e-243 | 1.00 | large | 0% |
| featureide | CoreFeatures | 1486 | 81 | 3.9e-243 | 0.98 | large | 0% |
| featureide | DeadFeatures | 1486 | 47.3 | 6.8e-242 | 0.96 | large | 0% |
| featureide | FalseOptionalFeatures | 1486 | 46.2 | 1.8e-238 | 0.92 | large | 0% |
| featureide | ConfigurationsNumber | 1083 | 29 | 1.3e-177 | 0.79 | large | 0% |
