#!/usr/bin/env bash
# Reruns flamapy-sat with the new core/dead/false-optional algorithms: rq2_sat_v2 (300 s, 5 reps) then
# the six-solver comparison rq2_sat_solvers_v2 (60 s, 3 reps).
set -uo pipefail
. ~/opt/env17.sh
cd ~/code/2026-flamapy-benchmark
log() { echo "[driver-sat-v2 $(date +%F_%T)] $*"; }
for name in rq2_sat_v2 rq2_sat_solvers_v2; do
    scripts/run_campaign.sh ~/code/sat_v2/$name.json results/$name || { log "$name launch failed"; exit 1; }
    pid=$(cat results/$name/runner.pid); log "waiting for runner $pid ($name)"
    while kill -0 "$pid" 2>/dev/null; do sleep 60; done
    .venv/bin/python -m campaign.runner status --out results/$name | tail -3
    log "${name^^} DONE"
done
