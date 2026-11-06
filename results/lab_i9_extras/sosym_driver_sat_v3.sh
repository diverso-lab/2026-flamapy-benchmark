#!/usr/bin/env bash
# Waits for the sat-v2 driver to finish, then reruns lingeling and cadical153 with the fixed code.
set -uo pipefail
. ~/opt/env17.sh
cd ~/code/2026-flamapy-benchmark
log() { echo "[driver-sat-v3 $(date +%F_%T)] $*"; }
while ! grep -aq "RQ2_SAT_SOLVERS_V2 DONE" ~/code/sosym_sat_v2.log; do sleep 60; done
log "sat-v2 driver finished"
name=rq2_sat_solvers_v3
scripts/run_campaign.sh ~/code/sat_v2/$name.json results/$name || { log "$name launch failed"; exit 1; }
pid=$(cat results/$name/runner.pid); log "waiting for runner $pid ($name)"
while kill -0 "$pid" 2>/dev/null; do sleep 60; done
.venv/bin/python -m campaign.runner status --out results/$name | tail -3
log "${name^^} DONE"
