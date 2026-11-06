#!/usr/bin/env bash
# Reruns the optimized BDD with the exact-inclusion fix: no-fast first (release candidate), then native.
set -uo pipefail
. ~/opt/env17.sh
cd ~/code/2026-flamapy-benchmark
log() { echo "[driver-v2 $(date +%F_%T)] $*"; }
for name in rq2_bdd_opt_nofast_v2 rq2_bdd_opt_v2; do
    scripts/run_campaign.sh ~/code/bdd_opt/$name.json results/$name || { log "$name launch failed"; exit 1; }
    pid=$(cat results/$name/runner.pid); log "waiting for runner $pid ($name)"
    while kill -0 "$pid" 2>/dev/null; do sleep 60; done
    .venv/bin/python -m campaign.runner status --out results/$name | tail -3
    log "${name^^} DONE"
done
