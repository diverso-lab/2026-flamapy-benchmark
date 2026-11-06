# RQ2 report: rq2_sat_solvers_final

Timeout 60 s for every tool, 3 repetitions, baseline for paired tests: `flamapy-sat:glucose3`. Tables in `rq2/tables_rq2_sat_solvers_final/`.
Rows of `flamapy-sat:lingeling` taken from `results/rq2_sat_solvers_v3` (`--replace`).
Rows of `flamapy-sat:cadical153` taken from `results/rq2_sat_solvers_v3` (`--replace`).

## Coverage (repetition 0)

| Tool | Operation | models | success | timeout | error/crash | not run |
|---|---|---|---|---|---|---|
| flamapy-sat:glucose3 | Satisfiable | 1538 | 1534 | 0 | 0 | 4 |
| flamapy-sat:glucose3 | CoreFeatures | 1538 | 1534 | 0 | 0 | 4 |
| flamapy-sat:glucose3 | DeadFeatures | 1538 | 1534 | 0 | 0 | 4 |
| flamapy-sat:glucose3 | FalseOptionalFeatures | 1538 | 1534 | 0 | 0 | 4 |
| flamapy-sat:glucose3 | ConfigurationsNumber | 1538 | 1103 | 431 | 0 | 4 |
| flamapy-sat:glucose4 | Satisfiable | 1538 | 1534 | 0 | 0 | 4 |
| flamapy-sat:glucose4 | CoreFeatures | 1538 | 1534 | 0 | 0 | 4 |
| flamapy-sat:glucose4 | DeadFeatures | 1538 | 1534 | 0 | 0 | 4 |
| flamapy-sat:glucose4 | FalseOptionalFeatures | 1538 | 1534 | 0 | 0 | 4 |
| flamapy-sat:glucose4 | ConfigurationsNumber | 1538 | 1114 | 420 | 0 | 4 |
| flamapy-sat:minisat22 | Satisfiable | 1538 | 1534 | 0 | 0 | 4 |
| flamapy-sat:minisat22 | CoreFeatures | 1538 | 1534 | 0 | 0 | 4 |
| flamapy-sat:minisat22 | DeadFeatures | 1538 | 1534 | 0 | 0 | 4 |
| flamapy-sat:minisat22 | FalseOptionalFeatures | 1538 | 1534 | 0 | 0 | 4 |
| flamapy-sat:minisat22 | ConfigurationsNumber | 1538 | 1134 | 400 | 0 | 4 |
| flamapy-sat:lingeling | Satisfiable | 1538 | 1534 | 0 | 0 | 4 |
| flamapy-sat:lingeling | CoreFeatures | 1538 | 1534 | 0 | 0 | 4 |
| flamapy-sat:lingeling | DeadFeatures | 1538 | 1534 | 0 | 0 | 4 |
| flamapy-sat:lingeling | FalseOptionalFeatures | 1538 | 1534 | 0 | 0 | 4 |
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
| flamapy-sat:cadical153 | ConfigurationsNumber | 1538 | 1105 | 429 | 0 | 4 |

## Median first-call time (ms) by number of features

### Satisfiable

| Features | flamapy-sat:glucose3 | flamapy-sat:glucose4 | flamapy-sat:minisat22 | flamapy-sat:lingeling | flamapy-sat:maplesat | flamapy-sat:cadical153 |
|---|---|---|---|---|---|---|
| 1-50 | 0.13 (n=1212) | 0.14 (n=1212) | 0.12 (n=1212) | 0.18 (n=1212) | 0.14 (n=1212) | 0.13 (n=1212) |
| 51-100 | 0.18 (n=113) | 0.20 (n=113) | 0.18 (n=113) | 0.27 (n=113) | 0.21 (n=113) | 0.18 (n=113) |
| 101-200 | 0.29 (n=23) | 0.30 (n=23) | 0.28 (n=23) | 0.43 (n=23) | 0.31 (n=23) | 0.31 (n=23) |
| 201-500 | 0.66 (n=20) | 0.71 (n=20) | 0.65 (n=20) | 1.12 (n=20) | 0.77 (n=20) | 0.74 (n=20) |
| 501-1000 | 0.86 (n=41) | 0.87 (n=41) | 0.80 (n=41) | 1.44 (n=41) | 0.96 (n=41) | 0.94 (n=41) |
| 1001-5000 | 2.40 (n=119) | 2.51 (n=119) | 2.37 (n=119) | 4.45 (n=119) | 2.77 (n=119) | 2.80 (n=119) |
| >5000 | 157.7 (n=6) | 160.7 (n=6) | 156.0 (n=6) | 305.2 (n=6) | 170.1 (n=6) | 195.9 (n=6) |

### CoreFeatures

| Features | flamapy-sat:glucose3 | flamapy-sat:glucose4 | flamapy-sat:minisat22 | flamapy-sat:lingeling | flamapy-sat:maplesat | flamapy-sat:cadical153 |
|---|---|---|---|---|---|---|
| 1-50 | 0.13 (n=1212) | 0.13 (n=1212) | 0.12 (n=1212) | 0.21 (n=1212) | 0.13 (n=1212) | 0.15 (n=1212) |
| 51-100 | 0.24 (n=113) | 0.24 (n=113) | 0.22 (n=113) | 0.48 (n=113) | 0.25 (n=113) | 0.28 (n=113) |
| 101-200 | 0.55 (n=23) | 0.56 (n=23) | 0.53 (n=23) | 1.23 (n=23) | 0.57 (n=23) | 0.91 (n=23) |
| 201-500 | 1.13 (n=20) | 1.19 (n=20) | 1.14 (n=20) | 3.01 (n=20) | 1.25 (n=20) | 1.58 (n=20) |
| 501-1000 | 1.43 (n=41) | 1.40 (n=41) | 1.32 (n=41) | 3.81 (n=41) | 1.51 (n=41) | 1.79 (n=41) |
| 1001-5000 | 3.91 (n=119) | 3.93 (n=119) | 3.89 (n=119) | 10.5 (n=119) | 4.60 (n=119) | 4.86 (n=119) |
| >5000 | 1,938 (n=6) | 2,061 (n=6) | 2,153 (n=6) | 23,494 (n=6) | 3,223 (n=6) | 46,804 (n=6) |

### DeadFeatures

| Features | flamapy-sat:glucose3 | flamapy-sat:glucose4 | flamapy-sat:minisat22 | flamapy-sat:lingeling | flamapy-sat:maplesat | flamapy-sat:cadical153 |
|---|---|---|---|---|---|---|
| 1-50 | 0.10 (n=1212) | 0.10 (n=1212) | 0.09 (n=1212) | 0.18 (n=1212) | 0.10 (n=1212) | 0.11 (n=1212) |
| 51-100 | 0.20 (n=113) | 0.21 (n=113) | 0.18 (n=113) | 0.45 (n=113) | 0.22 (n=113) | 0.25 (n=113) |
| 101-200 | 0.51 (n=23) | 0.51 (n=23) | 0.51 (n=23) | 1.20 (n=23) | 0.51 (n=23) | 0.87 (n=23) |
| 201-500 | 1.07 (n=20) | 1.14 (n=20) | 1.08 (n=20) | 2.95 (n=20) | 1.18 (n=20) | 1.51 (n=20) |
| 501-1000 | 1.36 (n=41) | 1.34 (n=41) | 1.26 (n=41) | 3.79 (n=41) | 1.46 (n=41) | 1.77 (n=41) |
| 1001-5000 | 3.79 (n=119) | 3.78 (n=119) | 3.77 (n=119) | 10.4 (n=119) | 4.50 (n=119) | 4.70 (n=119) |
| >5000 | 1,956 (n=6) | 2,049 (n=6) | 2,180 (n=6) | 22,555 (n=6) | 3,121 (n=6) | 48,596 (n=6) |

### FalseOptionalFeatures

| Features | flamapy-sat:glucose3 | flamapy-sat:glucose4 | flamapy-sat:minisat22 | flamapy-sat:lingeling | flamapy-sat:maplesat | flamapy-sat:cadical153 |
|---|---|---|---|---|---|---|
| 1-50 | 0.17 (n=1212) | 0.18 (n=1212) | 0.16 (n=1212) | 0.27 (n=1212) | 0.17 (n=1212) | 0.19 (n=1212) |
| 51-100 | 0.46 (n=113) | 0.46 (n=113) | 0.43 (n=113) | 0.77 (n=113) | 0.47 (n=113) | 0.51 (n=113) |
| 101-200 | 0.87 (n=23) | 0.86 (n=23) | 0.83 (n=23) | 1.48 (n=23) | 0.90 (n=23) | 0.94 (n=23) |
| 201-500 | 12.3 (n=20) | 12.3 (n=20) | 12.1 (n=20) | 16.9 (n=20) | 12.5 (n=20) | 12.5 (n=20) |
| 501-1000 | 29.9 (n=41) | 29.9 (n=41) | 29.6 (n=41) | 32.2 (n=41) | 30.0 (n=41) | 30.5 (n=41) |
| 1001-5000 | 18.5 (n=119) | 18.8 (n=119) | 18.5 (n=119) | 46.5 (n=119) | 17.1 (n=119) | 24.5 (n=119) |
| >5000 | 345.4 (n=6) | 364.1 (n=6) | 353.8 (n=6) | 624.0 (n=6) | 384.5 (n=6) | 454.4 (n=6) |

### ConfigurationsNumber

| Features | flamapy-sat:glucose3 | flamapy-sat:glucose4 | flamapy-sat:minisat22 | flamapy-sat:lingeling | flamapy-sat:maplesat | flamapy-sat:cadical153 |
|---|---|---|---|---|---|---|
| 1-50 | 0.65 (n=1076) | 0.68 (n=1085) | 0.70 (n=1103) | 2.45 (n=1073) | 0.57 (n=1085) | 0.97 (n=1078) |
| 51-100 | 181.7 (n=22) | 237.6 (n=24) | 143.8 (n=26) | 358.1 (n=21) | 184.0 (n=23) | 357.7 (n=23) |
| 101-200 | 90.7 (n=4) | 92.3 (n=4) | 54.2 (n=4) | 4.76 (n=3) | 150.0 (n=4) | 2.13 (n=3) |
| 201-500 | --- | --- | --- | --- | --- | --- |
| 501-1000 | 54.8 (n=1) | 55.9 (n=1) | 47.8 (n=1) | 1,188 (n=1) | 61.8 (n=1) | 97.3 (n=1) |
| 1001-5000 | --- | --- | --- | --- | --- | --- |
| >5000 | --- | --- | --- | --- | --- | --- |

## Paired comparison with the baseline

| Tool | Operation | n | median ratio | Holm p | A12 | magnitude | tool faster on |
|---|---|---|---|---|---|---|---|
| flamapy-sat:glucose4 | Satisfiable | 1534 | 1.02 | 1.8e-14 | 0.52 | negligible | 41% |
| flamapy-sat:glucose4 | CoreFeatures | 1534 | 1.01 | 2.2e-10 | 0.50 | negligible | 41% |
| flamapy-sat:glucose4 | DeadFeatures | 1534 | 1.01 | 1.3e-13 | 0.50 | negligible | 36% |
| flamapy-sat:glucose4 | FalseOptionalFeatures | 1534 | 1.01 | 6.3e-07 | 0.50 | negligible | 44% |
| flamapy-sat:glucose4 | ConfigurationsNumber | 1103 | 1.01 | 0.00014 | 0.50 | negligible | 40% |
| flamapy-sat:minisat22 | Satisfiable | 1534 | 0.952 | 4e-74 | 0.42 | small | 70% |
| flamapy-sat:minisat22 | CoreFeatures | 1534 | 0.918 | 3.6e-91 | 0.44 | negligible | 77% |
| flamapy-sat:minisat22 | DeadFeatures | 1534 | 0.889 | 7.6e-73 | 0.44 | small | 77% |
| flamapy-sat:minisat22 | FalseOptionalFeatures | 1534 | 0.942 | 2.6e-61 | 0.46 | negligible | 74% |
| flamapy-sat:minisat22 | ConfigurationsNumber | 1103 | 0.869 | 7.4e-65 | 0.48 | negligible | 76% |
| flamapy-sat:lingeling | Satisfiable | 1534 | 1.41 | 7.1e-250 | 0.77 | large | 2% |
| flamapy-sat:lingeling | CoreFeatures | 1534 | 1.81 | 7.2e-251 | 0.76 | large | 0% |
| flamapy-sat:lingeling | DeadFeatures | 1534 | 2.06 | 7.2e-251 | 0.77 | large | 0% |
| flamapy-sat:lingeling | FalseOptionalFeatures | 1534 | 1.6 | 1.1e-249 | 0.70 | medium | 0% |
| flamapy-sat:lingeling | ConfigurationsNumber | 1095 | 3.06 | 1.5e-163 | 0.62 | small | 1% |
| flamapy-sat:maplesat | Satisfiable | 1534 | 1.08 | 5.8e-86 | 0.56 | small | 30% |
| flamapy-sat:maplesat | CoreFeatures | 1534 | 1 | 1e-06 | 0.49 | negligible | 50% |
| flamapy-sat:maplesat | DeadFeatures | 1534 | 1 | 3.8e-08 | 0.49 | negligible | 49% |
| flamapy-sat:maplesat | FalseOptionalFeatures | 1534 | 0.998 | 0.9 | 0.50 | negligible | 51% |
| flamapy-sat:maplesat | ConfigurationsNumber | 1103 | 0.898 | 2.3e-51 | 0.49 | negligible | 76% |
| flamapy-sat:cadical153 | Satisfiable | 1534 | 0.976 | 0.31 | 0.44 | negligible | 56% |
| flamapy-sat:cadical153 | CoreFeatures | 1534 | 1.18 | 2.3e-203 | 0.59 | small | 12% |
| flamapy-sat:cadical153 | DeadFeatures | 1534 | 1.19 | 4.2e-161 | 0.58 | small | 16% |
| flamapy-sat:cadical153 | FalseOptionalFeatures | 1534 | 1.12 | 1.4e-172 | 0.56 | small | 16% |
| flamapy-sat:cadical153 | ConfigurationsNumber | 1100 | 1.45 | 6.4e-110 | 0.54 | negligible | 9% |
