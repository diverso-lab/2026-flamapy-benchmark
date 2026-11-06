# RQ2 report: rq2_main

Timeout 300 s for every tool, 5 repetitions, baseline for paired tests: `flamapy-sat:glucose3`. Tables in `rq2/tables_rq2_main/`.

## Coverage (repetition 0)

| Tool | Operation | models | success | timeout | error/crash | not run |
|---|---|---|---|---|---|---|
| flamapy-sat:glucose3 | Satisfiable | 1538 | 1534 | 0 | 0 | 4 |
| flamapy-sat:glucose3 | CoreFeatures | 1538 | 1534 | 0 | 0 | 4 |
| flamapy-sat:glucose3 | DeadFeatures | 1538 | 1534 | 0 | 0 | 4 |
| flamapy-sat:glucose3 | FalseOptionalFeatures | 1538 | 1534 | 0 | 0 | 4 |
| flamapy-sat:glucose3 | ConfigurationsNumber | 1538 | 1132 | 397 | 5 | 4 |
| flamapy-bdd | Satisfiable | 1538 | 1342 | 0 | 0 | 196 |
| flamapy-bdd | CoreFeatures | 1538 | 1342 | 0 | 0 | 196 |
| flamapy-bdd | DeadFeatures | 1538 | 1342 | 0 | 0 | 196 |
| flamapy-bdd | FalseOptionalFeatures | 1538 | 1337 | 5 | 0 | 196 |
| flamapy-bdd | ConfigurationsNumber | 1538 | 1342 | 0 | 0 | 196 |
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
| 1-50 | 0.14 (n=1212) | 0.01 (n=1212) | 0.94 (n=1210) | 60.7 (n=947) | 146.0 (n=947) | 89.9 (n=1204) |
| 51-100 | 0.19 (n=113) | 0.01 (n=112) | 1.43 (n=113) | 66.5 (n=90) | 171.1 (n=89) | 94.3 (n=110) |
| 101-200 | 0.29 (n=23) | 0.01 (n=18) | 2.56 (n=23) | 73.2 (n=15) | 198.1 (n=15) | 99.2 (n=23) |
| 201-500 | 0.68 (n=20) | --- | 13.4 (n=20) | 105.1 (n=6) | 271.7 (n=6) | 123.0 (n=10) |
| 501-1000 | 0.85 (n=41) | --- | 18.0 (n=41) | 267.3 (n=1) | 373.0 (n=1) | 265.2 (n=14) |
| 1001-5000 | 2.38 (n=119) | --- | 38.9 (n=120) | 1,179 (n=1) | 764.9 (n=1) | 212.1 (n=120) |
| >5000 | 159.0 (n=6) | --- | 683.7 (n=7) | --- | --- | 526.6 (n=7) |

### CoreFeatures

| Features | flamapy-sat:glucose3 | flamapy-bdd | flamapy-z3 | fama-sat4j | fama-choco | featureide |
|---|---|---|---|---|---|---|
| 1-50 | 0.14 (n=1212) | 0.53 (n=1212) | 4.33 (n=1210) | --- | 56.8 (n=916) | 10.5 (n=1204) |
| 51-100 | 0.45 (n=113) | 55.0 (n=112) | 18.4 (n=113) | --- | 6,427 (n=30) | 23.4 (n=110) |
| 101-200 | 1.37 (n=23) | 2,781 (n=18) | 61.0 (n=23) | --- | 13,473 (n=2) | 36.1 (n=23) |
| 201-500 | 14.4 (n=20) | --- | 595.6 (n=20) | --- | --- | 63.2 (n=10) |
| 501-1000 | 27.7 (n=41) | --- | 961.5 (n=40) | --- | --- | 624.1 (n=14) |
| 1001-5000 | 55.5 (n=119) | --- | 1,597 (n=120) | --- | --- | 141.7 (n=120) |
| >5000 | 30,706 (n=6) | --- | 41,849 (n=2) | --- | --- | 4,059 (n=7) |

### DeadFeatures

| Features | flamapy-sat:glucose3 | flamapy-bdd | flamapy-z3 | fama-sat4j | fama-choco | featureide |
|---|---|---|---|---|---|---|
| 1-50 | 0.12 (n=1212) | 0.45 (n=1212) | 4.13 (n=1210) | 38.2 (n=947) | 70.6 (n=947) | 5.41 (n=1204) |
| 51-100 | 0.43 (n=113) | 54.9 (n=112) | 18.2 (n=113) | 179.2 (n=89) | 541.9 (n=89) | 9.06 (n=110) |
| 101-200 | 1.35 (n=23) | 2,743 (n=18) | 60.7 (n=23) | 639.9 (n=15) | 1,271 (n=13) | 17.6 (n=23) |
| 201-500 | 14.5 (n=20) | --- | 594.1 (n=20) | 2,226 (n=6) | 3,484 (n=4) | 29.7 (n=10) |
| 501-1000 | 27.7 (n=41) | --- | 960.6 (n=40) | 14,276 (n=1) | 14,875 (n=1) | 266.4 (n=14) |
| 1001-5000 | 55.5 (n=119) | --- | 1,605 (n=120) | --- | --- | 79.7 (n=120) |
| >5000 | 29,995 (n=6) | --- | 42,329 (n=2) | --- | --- | 2,484 (n=7) |

### FalseOptionalFeatures

| Features | flamapy-sat:glucose3 | flamapy-bdd | flamapy-z3 | fama-sat4j | fama-choco | featureide |
|---|---|---|---|---|---|---|
| 1-50 | 0.13 (n=1212) | 0.16 (n=1212) | 1.55 (n=1210) | 10.0 (n=947) | 23.3 (n=947) | 8.57 (n=1204) |
| 51-100 | 0.42 (n=113) | 40.8 (n=111) | 5.20 (n=113) | 49.3 (n=89) | 77.0 (n=89) | 12.5 (n=110) |
| 101-200 | 1.07 (n=23) | 2,086 (n=14) | 13.0 (n=23) | 201.7 (n=15) | 184.1 (n=15) | 15.2 (n=23) |
| 201-500 | 17.4 (n=20) | --- | 129.2 (n=20) | 866.7 (n=6) | 518.5 (n=6) | 33.8 (n=10) |
| 501-1000 | 40.0 (n=41) | --- | 215.1 (n=41) | 12,646 (n=1) | 4,140 (n=1) | 155.3 (n=14) |
| 1001-5000 | 34.3 (n=119) | --- | 315.3 (n=120) | --- | 78,976 (n=1) | 131.0 (n=120) |
| >5000 | 9,900 (n=6) | --- | 32,602 (n=3) | --- | --- | 312.0 (n=7) |

### ConfigurationsNumber

| Features | flamapy-sat:glucose3 | flamapy-bdd | flamapy-z3 | fama-sat4j | fama-choco | featureide |
|---|---|---|---|---|---|---|
| 1-50 | 0.69 (n=1102) | 0.03 (n=1212) | 108.0 (n=998) | 17.0 (n=846) | 9.99 (n=925) | 21.9 (n=1058) |
| 51-100 | 259.6 (n=25) | 0.76 (n=112) | 4,394 (n=19) | 732.3 (n=15) | 1,421 (n=34) | 1,558 (n=21) |
| 101-200 | 88.0 (n=4) | 32.0 (n=18) | 981.2 (n=3) | 29.9 (n=1) | 1,246 (n=2) | 55.6 (n=3) |
| 201-500 | --- | --- | --- | --- | --- | --- |
| 501-1000 | 54.6 (n=1) | --- | 20,628 (n=1) | --- | --- | 561.9 (n=1) |
| 1001-5000 | --- | --- | --- | --- | --- | --- |
| >5000 | --- | --- | --- | --- | --- | --- |

## Paired comparison with the baseline

| Tool | Operation | n | median ratio | Holm p | A12 | magnitude | tool faster on |
|---|---|---|---|---|---|---|---|
| flamapy-bdd | Satisfiable | 1342 | 0.0507 | 9.2e-220 | 0.00 | large | 100% |
| flamapy-bdd | CoreFeatures | 1342 | 4.51 | 7e-219 | 0.90 | large | 1% |
| flamapy-bdd | DeadFeatures | 1342 | 4.63 | 6.3e-217 | 0.86 | large | 2% |
| flamapy-bdd | FalseOptionalFeatures | 1337 | 1.32 | 7.4e-103 | 0.59 | small | 30% |
| flamapy-bdd | ConfigurationsNumber | 1130 | 0.0384 | 2.7e-185 | 0.04 | large | 100% |
| flamapy-z3 | Satisfiable | 1532 | 7.37 | 1.5e-250 | 0.92 | large | 0% |
| flamapy-z3 | CoreFeatures | 1526 | 32.7 | 1.3e-249 | 0.90 | large | 0% |
| flamapy-z3 | DeadFeatures | 1526 | 36.8 | 1.3e-249 | 0.90 | large | 0% |
| flamapy-z3 | FalseOptionalFeatures | 1528 | 12.1 | 6.3e-250 | 0.89 | large | 0% |
| flamapy-z3 | ConfigurationsNumber | 1018 | 161 | 1.9e-167 | 0.88 | large | 0% |
| fama-sat4j | Satisfiable | 1060 | 442 | 6e-174 | 1.00 | large | 0% |
| fama-sat4j | CoreFeatures | 0 | (too few paired models) | | | | |
| fama-sat4j | DeadFeatures | 1058 | 355 | 9.3e-174 | 1.00 | large | 0% |
| fama-sat4j | FalseOptionalFeatures | 1058 | 91.7 | 9.3e-174 | 1.00 | large | 0% |
| fama-sat4j | ConfigurationsNumber | 861 | 25.6 | 4.7e-142 | 0.80 | large | 0% |
| fama-choco | Satisfiable | 1059 | 1.07e+03 | 8e-174 | 1.00 | large | 0% |
| fama-choco | CoreFeatures | 948 | 495 | 4e-156 | 1.00 | large | 0% |
| fama-choco | DeadFeatures | 1054 | 652 | 3.1e-173 | 1.00 | large | 0% |
| fama-choco | FalseOptionalFeatures | 1059 | 177 | 8e-174 | 1.00 | large | 0% |
| fama-choco | ConfigurationsNumber | 879 | 12.8 | 6e-14 | 0.75 | large | 21% |
| featureide | Satisfiable | 1486 | 615 | 3.9e-243 | 1.00 | large | 0% |
| featureide | CoreFeatures | 1486 | 70.7 | 3.5e-234 | 0.91 | large | 0% |
| featureide | DeadFeatures | 1486 | 35.1 | 6.7e-225 | 0.91 | large | 1% |
| featureide | FalseOptionalFeatures | 1486 | 55.3 | 4.6e-233 | 0.91 | large | 1% |
| featureide | ConfigurationsNumber | 1083 | 28.8 | 1.2e-177 | 0.79 | large | 0% |
