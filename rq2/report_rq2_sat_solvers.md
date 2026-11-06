# RQ2 report: rq2_sat_solvers

Timeout 60 s for every tool, 3 repetitions, baseline for paired tests: `flamapy-sat:glucose3`. Tables in `rq2/tables_rq2_sat_solvers/`.

## Coverage (repetition 0)

| Tool | Operation | models | success | timeout | error/crash | not run |
|---|---|---|---|---|---|---|
| flamapy-sat:glucose3 | Satisfiable | 1538 | 1534 | 0 | 0 | 4 |
| flamapy-sat:glucose3 | CoreFeatures | 1538 | 1534 | 0 | 0 | 4 |
| flamapy-sat:glucose3 | DeadFeatures | 1538 | 1534 | 0 | 0 | 4 |
| flamapy-sat:glucose3 | FalseOptionalFeatures | 1538 | 1534 | 0 | 0 | 4 |
| flamapy-sat:glucose3 | ConfigurationsNumber | 1538 | 1104 | 430 | 0 | 4 |
| flamapy-sat:glucose4 | Satisfiable | 1538 | 1534 | 0 | 0 | 4 |
| flamapy-sat:glucose4 | CoreFeatures | 1538 | 1534 | 0 | 0 | 4 |
| flamapy-sat:glucose4 | DeadFeatures | 1538 | 1534 | 0 | 0 | 4 |
| flamapy-sat:glucose4 | FalseOptionalFeatures | 1538 | 1534 | 0 | 0 | 4 |
| flamapy-sat:glucose4 | ConfigurationsNumber | 1538 | 1114 | 420 | 0 | 4 |
| flamapy-sat:minisat22 | Satisfiable | 1538 | 1534 | 0 | 0 | 4 |
| flamapy-sat:minisat22 | CoreFeatures | 1538 | 1534 | 0 | 0 | 4 |
| flamapy-sat:minisat22 | DeadFeatures | 1538 | 1534 | 0 | 0 | 4 |
| flamapy-sat:minisat22 | FalseOptionalFeatures | 1538 | 1534 | 0 | 0 | 4 |
| flamapy-sat:minisat22 | ConfigurationsNumber | 1538 | 1135 | 399 | 0 | 4 |
| flamapy-sat:lingeling | Satisfiable | 1538 | 1534 | 0 | 0 | 4 |
| flamapy-sat:lingeling | CoreFeatures | 1538 | 1529 | 5 | 0 | 4 |
| flamapy-sat:lingeling | DeadFeatures | 1538 | 1529 | 5 | 0 | 4 |
| flamapy-sat:lingeling | FalseOptionalFeatures | 1538 | 1530 | 4 | 0 | 4 |
| flamapy-sat:lingeling | ConfigurationsNumber | 1538 | 1098 | 436 | 0 | 4 |
| flamapy-sat:maplesat | Satisfiable | 1538 | 1534 | 0 | 0 | 4 |
| flamapy-sat:maplesat | CoreFeatures | 1538 | 1534 | 0 | 0 | 4 |
| flamapy-sat:maplesat | DeadFeatures | 1538 | 1534 | 0 | 0 | 4 |
| flamapy-sat:maplesat | FalseOptionalFeatures | 1538 | 1534 | 0 | 0 | 4 |
| flamapy-sat:maplesat | ConfigurationsNumber | 1538 | 1113 | 421 | 0 | 4 |
| flamapy-sat:cadical153 | Satisfiable | 1538 | 1534 | 0 | 0 | 4 |
| flamapy-sat:cadical153 | CoreFeatures | 1538 | 1534 | 0 | 0 | 4 |
| flamapy-sat:cadical153 | DeadFeatures | 1538 | 1534 | 0 | 0 | 4 |
| flamapy-sat:cadical153 | FalseOptionalFeatures | 1538 | 1534 | 0 | 0 | 4 |
| flamapy-sat:cadical153 | ConfigurationsNumber | 1538 | 1107 | 427 | 0 | 4 |

## Median first-call time (ms) by number of features

### Satisfiable

| Features | flamapy-sat:glucose3 | flamapy-sat:glucose4 | flamapy-sat:minisat22 | flamapy-sat:lingeling | flamapy-sat:maplesat | flamapy-sat:cadical153 |
|---|---|---|---|---|---|---|
| 1-50 | 0.14 (n=1212) | 0.14 (n=1212) | 0.13 (n=1212) | 0.18 (n=1212) | 0.15 (n=1212) | 0.13 (n=1212) |
| 51-100 | 0.19 (n=113) | 0.20 (n=113) | 0.18 (n=113) | 0.27 (n=113) | 0.21 (n=113) | 0.18 (n=113) |
| 101-200 | 0.30 (n=23) | 0.30 (n=23) | 0.29 (n=23) | 0.45 (n=23) | 0.31 (n=23) | 0.30 (n=23) |
| 201-500 | 0.68 (n=20) | 0.70 (n=20) | 0.65 (n=20) | 1.12 (n=20) | 0.76 (n=20) | 0.70 (n=20) |
| 501-1000 | 0.85 (n=41) | 0.87 (n=41) | 0.83 (n=41) | 1.44 (n=41) | 0.99 (n=41) | 0.92 (n=41) |
| 1001-5000 | 2.42 (n=119) | 2.43 (n=119) | 2.36 (n=119) | 4.37 (n=119) | 2.71 (n=119) | 2.78 (n=119) |
| >5000 | 160.4 (n=6) | 162.3 (n=6) | 155.3 (n=6) | 309.5 (n=6) | 169.0 (n=6) | 196.0 (n=6) |

### CoreFeatures

| Features | flamapy-sat:glucose3 | flamapy-sat:glucose4 | flamapy-sat:minisat22 | flamapy-sat:lingeling | flamapy-sat:maplesat | flamapy-sat:cadical153 |
|---|---|---|---|---|---|---|
| 1-50 | 0.15 (n=1212) | 0.15 (n=1212) | 0.13 (n=1212) | 0.29 (n=1212) | 0.14 (n=1212) | 0.14 (n=1212) |
| 51-100 | 0.45 (n=113) | 0.47 (n=113) | 0.42 (n=113) | 1.34 (n=113) | 0.42 (n=113) | 0.34 (n=113) |
| 101-200 | 1.41 (n=23) | 1.40 (n=23) | 1.35 (n=23) | 5.59 (n=23) | 1.37 (n=23) | 0.98 (n=23) |
| 201-500 | 14.4 (n=20) | 15.0 (n=20) | 14.3 (n=20) | 61.4 (n=20) | 14.6 (n=20) | 11.0 (n=20) |
| 501-1000 | 28.0 (n=41) | 28.8 (n=41) | 27.9 (n=41) | 121.3 (n=41) | 28.4 (n=41) | 20.3 (n=41) |
| 1001-5000 | 55.9 (n=119) | 57.4 (n=119) | 56.2 (n=119) | 183.7 (n=119) | 57.0 (n=119) | 8.61 (n=119) |
| >5000 | 33,145 (n=6) | 35,684 (n=6) | 29,604 (n=6) | 15,057 (n=1) | 37,910 (n=6) | 35,607 (n=6) |

### DeadFeatures

| Features | flamapy-sat:glucose3 | flamapy-sat:glucose4 | flamapy-sat:minisat22 | flamapy-sat:lingeling | flamapy-sat:maplesat | flamapy-sat:cadical153 |
|---|---|---|---|---|---|---|
| 1-50 | 0.12 (n=1212) | 0.12 (n=1212) | 0.10 (n=1212) | 0.26 (n=1212) | 0.12 (n=1212) | 0.12 (n=1212) |
| 51-100 | 0.43 (n=113) | 0.44 (n=113) | 0.39 (n=113) | 1.34 (n=113) | 0.40 (n=113) | 0.32 (n=113) |
| 101-200 | 1.39 (n=23) | 1.37 (n=23) | 1.33 (n=23) | 5.61 (n=23) | 1.34 (n=23) | 0.95 (n=23) |
| 201-500 | 14.5 (n=20) | 15.0 (n=20) | 14.2 (n=20) | 61.5 (n=20) | 14.6 (n=20) | 10.9 (n=20) |
| 501-1000 | 27.9 (n=41) | 28.9 (n=41) | 27.9 (n=41) | 121.5 (n=41) | 28.3 (n=41) | 20.3 (n=41) |
| 1001-5000 | 55.5 (n=119) | 57.3 (n=119) | 56.6 (n=119) | 184.1 (n=119) | 57.2 (n=119) | 8.47 (n=119) |
| >5000 | 31,544 (n=6) | 36,706 (n=6) | 36,123 (n=6) | 15,433 (n=1) | 33,819 (n=6) | 34,017 (n=6) |

### FalseOptionalFeatures

| Features | flamapy-sat:glucose3 | flamapy-sat:glucose4 | flamapy-sat:minisat22 | flamapy-sat:lingeling | flamapy-sat:maplesat | flamapy-sat:cadical153 |
|---|---|---|---|---|---|---|
| 1-50 | 0.14 (n=1212) | 0.14 (n=1212) | 0.12 (n=1212) | 0.26 (n=1212) | 0.13 (n=1212) | 0.15 (n=1212) |
| 51-100 | 0.41 (n=113) | 0.41 (n=113) | 0.37 (n=113) | 1.39 (n=113) | 0.39 (n=113) | 0.43 (n=113) |
| 101-200 | 1.09 (n=23) | 1.14 (n=23) | 1.03 (n=23) | 5.45 (n=23) | 1.05 (n=23) | 1.26 (n=23) |
| 201-500 | 17.5 (n=20) | 17.8 (n=20) | 16.9 (n=20) | 71.8 (n=20) | 17.2 (n=20) | 20.2 (n=20) |
| 501-1000 | 40.1 (n=41) | 41.0 (n=41) | 39.6 (n=41) | 143.2 (n=41) | 41.0 (n=41) | 44.7 (n=41) |
| 1001-5000 | 34.4 (n=119) | 35.8 (n=119) | 35.6 (n=119) | 258.9 (n=119) | 35.6 (n=119) | 41.7 (n=119) |
| >5000 | 10,248 (n=6) | 11,125 (n=6) | 10,665 (n=6) | 36,433 (n=2) | 12,080 (n=6) | 13,620 (n=6) |

### ConfigurationsNumber

| Features | flamapy-sat:glucose3 | flamapy-sat:glucose4 | flamapy-sat:minisat22 | flamapy-sat:lingeling | flamapy-sat:maplesat | flamapy-sat:cadical153 |
|---|---|---|---|---|---|---|
| 1-50 | 0.64 (n=1076) | 0.67 (n=1085) | 0.70 (n=1104) | 2.40 (n=1073) | 0.59 (n=1085) | 0.99 (n=1080) |
| 51-100 | 203.7 (n=23) | 237.0 (n=24) | 144.5 (n=26) | 344.8 (n=21) | 186.8 (n=23) | 368.4 (n=23) |
| 101-200 | 91.3 (n=4) | 89.9 (n=4) | 53.7 (n=4) | 4.78 (n=3) | 156.4 (n=4) | 2.17 (n=3) |
| 201-500 | --- | --- | --- | --- | --- | --- |
| 501-1000 | 54.5 (n=1) | 55.9 (n=1) | 47.5 (n=1) | 1,190 (n=1) | 61.3 (n=1) | 98.3 (n=1) |
| 1001-5000 | --- | --- | --- | --- | --- | --- |
| >5000 | --- | --- | --- | --- | --- | --- |

## Paired comparison with the baseline

| Tool | Operation | n | median ratio | Holm p | A12 | magnitude | tool faster on |
|---|---|---|---|---|---|---|---|
| flamapy-sat:glucose4 | Satisfiable | 1534 | 1.02 | 6.5e-12 | 0.52 | negligible | 43% |
| flamapy-sat:glucose4 | CoreFeatures | 1534 | 1.02 | 4.6e-37 | 0.51 | negligible | 35% |
| flamapy-sat:glucose4 | DeadFeatures | 1534 | 1.02 | 3.6e-36 | 0.51 | negligible | 34% |
| flamapy-sat:glucose4 | FalseOptionalFeatures | 1534 | 1.02 | 3.3e-35 | 0.51 | negligible | 37% |
| flamapy-sat:glucose4 | ConfigurationsNumber | 1104 | 1.01 | 2.9e-06 | 0.50 | negligible | 39% |
| flamapy-sat:minisat22 | Satisfiable | 1534 | 0.96 | 6.8e-50 | 0.44 | small | 65% |
| flamapy-sat:minisat22 | CoreFeatures | 1534 | 0.888 | 8.1e-90 | 0.44 | small | 77% |
| flamapy-sat:minisat22 | DeadFeatures | 1534 | 0.863 | 1.1e-85 | 0.44 | small | 74% |
| flamapy-sat:minisat22 | FalseOptionalFeatures | 1534 | 0.896 | 2.1e-73 | 0.44 | negligible | 75% |
| flamapy-sat:minisat22 | ConfigurationsNumber | 1104 | 0.877 | 1.1e-66 | 0.48 | negligible | 76% |
| flamapy-sat:lingeling | Satisfiable | 1534 | 1.37 | 1.3e-249 | 0.76 | large | 2% |
| flamapy-sat:lingeling | CoreFeatures | 1529 | 2.21 | 4.5e-250 | 0.75 | large | 0% |
| flamapy-sat:lingeling | DeadFeatures | 1529 | 2.46 | 4.5e-250 | 0.75 | large | 0% |
| flamapy-sat:lingeling | FalseOptionalFeatures | 1530 | 2.22 | 3.2e-250 | 0.74 | large | 0% |
| flamapy-sat:lingeling | ConfigurationsNumber | 1095 | 3.03 | 2.8e-160 | 0.62 | small | 1% |
| flamapy-sat:maplesat | Satisfiable | 1534 | 1.08 | 1.1e-84 | 0.56 | small | 31% |
| flamapy-sat:maplesat | CoreFeatures | 1534 | 0.956 | 5e-20 | 0.47 | negligible | 67% |
| flamapy-sat:maplesat | DeadFeatures | 1534 | 0.945 | 3.7e-16 | 0.47 | negligible | 67% |
| flamapy-sat:maplesat | FalseOptionalFeatures | 1534 | 0.968 | 3e-09 | 0.48 | negligible | 62% |
| flamapy-sat:maplesat | ConfigurationsNumber | 1104 | 0.898 | 6.8e-50 | 0.49 | negligible | 75% |
| flamapy-sat:cadical153 | Satisfiable | 1534 | 0.95 | 6.7e-11 | 0.41 | small | 62% |
| flamapy-sat:cadical153 | CoreFeatures | 1534 | 0.949 | 5.6e-42 | 0.48 | negligible | 60% |
| flamapy-sat:cadical153 | DeadFeatures | 1534 | 0.932 | 1.4e-46 | 0.48 | negligible | 61% |
| flamapy-sat:cadical153 | FalseOptionalFeatures | 1534 | 1.07 | 1.3e-75 | 0.53 | negligible | 27% |
| flamapy-sat:cadical153 | ConfigurationsNumber | 1102 | 1.44 | 1.6e-109 | 0.54 | negligible | 9% |
