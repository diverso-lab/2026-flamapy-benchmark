#!/usr/bin/env bash
# Runs rq2_bdd_opt_nofast after the main driver (screen sosym) logs RQ2_BDD_OPT DONE.
set -uo pipefail
. ~/opt/env17.sh
cd ~/code/2026-flamapy-benchmark
log() { echo "[driver-nofast $(date +%F_%T)] $*"; }
log "waiting for RQ2_BDD_OPT DONE in ~/code/sosym_rq2.log"
until grep -q "RQ2_BDD_OPT DONE" ~/code/sosym_rq2.log 2>/dev/null; do sleep 300; done
scripts/run_campaign.sh ~/code/bdd_opt/rq2_bdd_opt_nofast.json results/rq2_bdd_opt_nofast || { log "launch failed"; exit 1; }
pid=$(cat results/rq2_bdd_opt_nofast/runner.pid); log "waiting for runner $pid"
while kill -0 "$pid" 2>/dev/null; do sleep 60; done
.venv/bin/python -m campaign.runner status --out results/rq2_bdd_opt_nofast | tail -5
log "RQ2_BDD_OPT_NOFAST DONE"
