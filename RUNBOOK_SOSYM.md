# Runbook: SoSyM revision experiments (SOSYM-26-00005898)

Branch `sosym-revision`. This replaces the measurement setup of the submitted paper; the old
runner (`main.py`, `scripts/benchmark.py`) and its results (`results/flamapy_benchmark_2026.csv`)
are kept untouched for reference.

## What is measured

| Campaign | Config | Purpose | Where |
|---|---|---|---|
| `rq1_fama_suite` | `campaign/configs/rq1_fama_suite.json` | Ground truth: 44 FaMa test-suite models, 86 expected results, every tool | any machine |
| `pilot` | `campaign/configs/pilot.json` | 50 size-stratified models, every tool, 60 s timeout; checks the pipeline and calibrates cost | any machine |
| `rq2_main` | `campaign/configs/rq2_main.json` | **Main RQ2 run**: flamapy SAT/BDD/Z3, FaMa Sat4j/Choco, FeatureIDE; 1,551 models; 300 s for every tool; 5 repetitions | **lab i9 only** |
| `rq2_sat_solvers` | `campaign/configs/rq2_sat_solvers.json` | Six PySAT solvers, 60 s, 3 repetitions | **lab i9 only** |

RQ1 differential testing (`rq1/cross_check.py`) reuses the values recorded by `rq2_main`, so it
needs no separate run.

Timings that go into the paper must all come from the same machine. The runner refuses to resume a
result directory on a different host (`--allow-other-host` overrides; do not use it for `rq2_*`).

## 1. Set up the lab machine (once)

Needs git, curl, uv (or Python 3.12), JDK 17 with `javac`, Maven.
Without sudo, or where the distribution no longer ships JDK 17 (Fedora 44), unpack Temurin 17 and
Maven into `~/opt` and put them first on `PATH` (`JAVA_HOME=~/opt/jdk-17…`, `PATH=$JAVA_HOME/bin:~/opt/apache-maven-3.9.…/bin:$PATH`)
in the shell that runs `setup_env.sh` and the campaigns.

```bash
git clone -b sosym-revision https://github.com/diverso-lab/2026-flamapy-benchmark
cd 2026-flamapy-benchmark
bash scripts/setup_env.sh          # ~10 min: flamapy at pinned commits, venv, FaMa + FeatureIDE, manifest
```

`setup_env.sh` ends with a self-check and prints whether the BDD backend uses CUDD (`dd.cudd`) or
pure Python (`dd.autoref`). Note it in the paper's setup section either way.

Machine hygiene before `rq2_main`: no other heavy jobs, CPU governor `performance` if available
(`sudo cpupower frequency-set -g performance`), turbo left as is but stated in the paper.

## 2. Launch

```bash
scripts/run_campaign.sh campaign/configs/pilot.json results/pilot_i9        # ~20 min, sanity check on this host
scripts/run_campaign.sh campaign/configs/rq2_main.json results/rq2_main      # ~2 days
# after rq2_main finishes:
scripts/run_campaign.sh campaign/configs/rq2_sat_solvers.json results/rq2_sat_solvers
```

The runner is detached (`nohup`/`setsid`): closing the SSH session does not stop it. Workers are
pinned to CPUs 1–6 (`cpus` in the config) on Linux; CPU 0 and 7 stay free for the OS and the runner.

### Optional, after the RQ2 runs: knowledge compilers on the `auto` CNF models

`rq1/verify_cnf_methods.py` (ClauseSet `cnf_method` verification) could not compile SDD, sharpSAT
or the BDD reference on the 129 models where `auto` picks Tseytin (eCos-style, 313–6,467 features)
on the Mac within 30 min. To give each compilation more time on this machine, **after**
`rq2_sat_solvers` has finished (it would disturb the timings otherwise):

```bash
# needs the develop commits of flamapy_fw, pysat_metamodel and sdd_metamodel from 2026-11-02
# (HSDAG fix, Tseytin projection, SDD void core) and the sdd / sharpsat plugins:
for r in sdd_metamodel sharpsat_metamodel; do
    git clone -q -b develop https://github.com/flamapy/$r .build/flamapy/$r; done
git -C .build/flamapy/flamapy_fw checkout -q develop && git -C .build/flamapy/flamapy_fw pull -q
git -C .build/flamapy/pysat_metamodel checkout -q develop && git -C .build/flamapy/pysat_metamodel pull -q
uv pip install --python .venv/bin/python -e .build/flamapy/sdd_metamodel -e .build/flamapy/sharpsat_metamodel
nohup .venv/bin/python rq1/verify_cnf_methods.py --set auto --phases sdd,sharpsat,bdd \
    --aux-timeout 3600 --jobs 6 --out results/cnf_methods/final > results/cnf_methods/compilers.log 2>&1 &
.venv/bin/python rq1/check_cnf_methods.py results/cnf_methods/final
```

Each compiler × method gets its own process and budget (`sdd@tseytin`, …); `--phases` reruns only
those phases and the analyser merges them into the existing results (`results/cnf_methods/final/*.jsonl`
must be copied over from the Mac, they are not in git). Start with `--limit 10` to see the times.

### After the 2.9.0 freeze: the BDD column at the final code

The BDD column of the paper (`rq2_bdd_opt_nofast_v2`, 5 November) predates the 6 November BDD
commits (core/dead/false-optional from BDD traversals, decisions on exact probabilities). Once the
BDD code is frozen for 2.9.0, rerun the column (hours on the i9) and splice it:

```bash
nohup .venv/bin/python campaign/runner.py run --config campaign/configs/rq2_bdd_final.json \
    --out results/rq2_bdd_final --quiet > results/rq2_bdd_final.log 2>&1 &
.venv/bin/python rq2/analyze.py results/rq2_main --replace flamapy-sat:glucose3=results/rq2_sat_v3 \
    --replace flamapy-bdd=results/rq2_bdd_final
.venv/bin/python scripts/generate_plots_final.py --out plots_final
```

`ZENODO_DEPOSIT.md` lists what goes into the archived replication package once both reruns are in.

### Finished 2026-11-07 00:14: results spliced and analysed

`rq2_sat_auto` finished at 22:01 (130 models), `rq2_bdd_final` at 00:13 (1,538 models); the driver
spliced `results/rq2_sat_v3`. The three directories were copied to the Mac and
`rq2/analyze.py results/rq2_main --replace flamapy-sat:glucose3=results/rq2_sat_v3 --replace
flamapy-bdd=results/rq2_bdd_final --name rq2_final` regenerated the report, the tables and (via
`rq2/make_tables_tex.py`, `scripts/generate_plots_final.py`) the paper's Table 3/4 and Figures 15/17.
What moved: BDD core/dead 2.55x -> 1.05x vs SAT (negligible effect), BDD false-optional 0.82x ->
2.01x (slower on the small models, 3-16x faster than the old column above 200 features), SAT
coverage 1,534 -> 1,536 (`embtoolkit` encodes in 0.8 s with `auto`). Still not run on SAT:
`FiveGuys_2024` (references a missing feature) and `Bausatz_2022_Burgers`, whose 27-child [4..27]
group made the encoder enumerate 2^27 subsets; fixed after the campaign (flamapy-fm `bbc5d27`,
15 ms now). The v290 snapshot on the lab predates that fix.

### Launched 2026-11-06 20:11 (lab, screen session `v290`)

Both reruns were launched from the 2.9.0 snapshot `~/code/v290` (tarball of the six repositories
at the commits in `~/code/v290/COMMIT.txt`, each directory given a local snapshot commit whose
message carries the origin hash; venv `~/code/v290/venv`, Python 3.12) by
`~/code/sosym_driver_v290.sh` inside `screen -S v290`: `rq2_sat_auto` (130 models) first, then
`rq2_bdd_final` (1,538 models, hours), then `rq2/patch_results.py` splices the SAT subset into
`results/rq2_sat_v3`. Lab-side configs with the lab paths: `~/code/v290/rq2_sat_auto.json`,
`~/code/v290/rq2_bdd_final.json`.

```bash
ssh lab screen -r v290                      # attach (Ctrl-A D to detach); log: ~/code/sosym_v290.log
ssh lab 'cd ~/code/2026-flamapy-benchmark && .venv/bin/python -m campaign.runner status --out results/rq2_bdd_final'
# when ALL DONE appears in the log, copy results/rq2_sat_auto, results/rq2_sat_v3 and
# results/rq2_bdd_final back here and run:
python rq2/analyze.py results/rq2_main --replace flamapy-sat:glucose3=results/rq2_sat_v3 \
    --replace flamapy-bdd=results/rq2_bdd_final
python rq2/make_tables_tex.py && python scripts/generate_plots_final.py --out plots_final
```

### After the 2.9.0 freeze: the SAT column with the `auto` CNF default

flamapy 2.9.0 encodes cross-tree constraints with `cnf_method='auto'` (Tseytin only for the
constraints whose distributive expansion would be larger). That changes the clauses of 129 of the
1,538 models (`results/cnf_methods/final/auto.jsonl`, eCos/Linux style, 313–6,467 features) and
nothing else, so only those models plus `Bausatz_2022_Burgers` (a distributive-transform timeout in
`rq2_sat_v2`) need a rerun: `prepared/ids_cnf_auto_subset.json` (130 ids),
`campaign/configs/rq2_sat_auto.json`.

```bash
# pysat_metamodel and fm_metamodel at the 2.9.0 commits (auto default), same venv layout as rq2_sat_v2
nohup .venv/bin/python campaign/runner.py run --config campaign/configs/rq2_sat_auto.json \
    --out results/rq2_sat_auto --quiet > results/rq2_sat_auto.log 2>&1 &
# then splice the 130 models into the v2 column and regenerate the final report
.venv/bin/python rq2/patch_results.py results/rq2_sat_v2 results/rq2_sat_auto results/rq2_sat_v3
.venv/bin/python rq2/analyze.py ... --replace flamapy-sat:glucose3=results/rq2_sat_v3
```

Expected from the verification run on the Mac: identical values, transformation 2.5x faster on
those models, query times within 10%, and `embtoolkit` / `linux-2.6.33.3` encoded in under a second
instead of timing out.

## 3. Monitor

```bash
.venv/bin/python -m campaign.runner status --out results/rq2_main   # per-tool progress and statuses
tail -f results/rq2_main/runner.log                                  # one line per finished task
cat results/rq2_main/progress.json                                   # done/total, ETA
```

## 4. If something goes wrong

* **Machine rebooted / runner killed / Ctrl-C**: run the same `run_campaign.sh` command again. Finished
  (model, tool) tasks are skipped; only the tasks that were running are redone.
* **One tool misbehaves** (e.g. FeatureIDE): edit nothing in the result directory; fix the tool,
  delete that tool's four files (`featureide.csv`, `.values.jsonl`, `.done`, and nothing else) and
  resume. Other tools' results are unaffected because every tool has its own files.
* **Machine overloaded / swapping**: stop (`kill $(cat results/rq2_main/runner.pid)`), lower
  `workers` in the config, resume.
* Every resume appends a line to `runs.jsonl` with host, environment and package versions.

## 5. Analyse

```bash
.venv/bin/python rq1/check_ground_truth.py results/rq1_fama_suite   # -> rq1/report_ground_truth.md
.venv/bin/python rq1/cross_check.py results/rq2_main                # -> rq1/report_cross_check_rq2_main.md
.venv/bin/python rq2/analyze.py results/rq2_main                    # -> rq2/report_rq2_main.md + tables
```

## Design decisions (to cite in the response letter)

* **One timeout for every tool (300 s)**, enforced by killing the worker's process group. The old
  runner used `SIGALRM`, which cannot interrupt native solver code: its "60 s" PySAT timeouts often
  ran to 900 s, and FaMa got 900 s while flamapy got 60 s.
* **Phases timed separately**: process start-up (runner: spawn to first message), setup (imports /
  library initialisation), parse, transform (FM to solver model), then each operation. A one-shot
  CLI-style cost is rebuilt as start-up + setup + parse + transform + first call.
* **Cold and warm**: repetition 0 is the first call in a fresh process; repetitions 1–4 are warm
  (JIT-compiled for the JVM tools). Each repetition creates a fresh operation / analyser object so
  no cached result is reused; the solver model built in the transform phase is shared.
* **Same inputs**: flamapy and FeatureIDE read the original UVL; FaMa reads FaMa XML converted from
  it, and only for the 1,060 models whose constraints FaMa XML can express exactly. (The old run
  also ran FaMa on 302 models whose conversion dropped constraints, contrary to the paper's text.)
* **Models**: 1,611 files in the UVLHub archive; 20 composed models (UVL `imports`) and 1 file with a
  syntax error excluded; byte-identical duplicates counted once → 1,551 models. Models are identified
  by their path in the archive (the old runner used the file name, which is not unique).
* **Results compared, not just timed**: every first-call result is stored (`*.values.jsonl`) and
  cross-checked between tools (`rq1/cross_check.py`). FeatureIDE adds helper features for UVL group
  syntax; comparisons are restricted to the model's declared features.
* **PySAT solver choice applies to every operation**: flamapy-sat hard-codes glucose3 inside
  CoreFeatures/DeadFeatures (via `pysat_backbone`) and in operation constructors; the worker rebinds
  the solver so the six-solver comparison really varies the solver for all operations.
* **FaMa operations**: Valid, #Products and CoreFeatures questions; dead and false-optional features
  through DetectErrors restricted to the corresponding observations. Sat4j has no CoreFeatures
  implementation (reported as not supported); Choco implements all five.
* **FeatureIDE**: library v3.12.0; solver timeout raised from its built-in 10 s to the campaign
  timeout; configuration counting is by enumeration (`CountSolutionsAnalysis`), as in flamapy's SAT
  backend.
* **Software versions**: flamapy repositories pinned in `campaign/flamapy_commits.txt` (develop
  branches), Python packages in `campaign/requirements-lock.txt`, Java builds in
  `.build/java_versions.txt`; all recorded again in each result directory's `runs.jsonl`.

## Output files (per result directory)

| File | Content |
|---|---|
| `<tool>.csv` | one row per step: phase or operation × repetition, status, wall and CPU time |
| `<tool>.values.jsonl` | normalised result of every first call (for the cross-check) |
| `<tool>.done` | committed tasks (`model_id`, attempt); rows from other attempts are ignored |
| `runs.jsonl` | one entry per start/resume: host, packages, git commits, Java versions |
| `config.json`, `runner.log`, `progress.json` | the configuration used, the log, live progress |
