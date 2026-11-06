#!/usr/bin/env bash
# SoSyM RQ2 driver for screen. Usage: sosym_driver.sh setup_pilot | rq2
set -uo pipefail
. ~/opt/env17.sh
cd ~/code/2026-flamapy-benchmark
log() { echo "[driver $(date +%F_%T)] $*"; }
wait_runner() {  # $1 = outdir
    local pid; pid=$(cat "$1/runner.pid"); log "waiting for runner $pid ($1)"
    while kill -0 "$pid" 2>/dev/null; do sleep 60; done; log "runner $pid finished"
    .venv/bin/python -m campaign.runner status --out "$1" | tail -20
}
case "$1" in
setup_pilot)
    log "setup_env.sh"; bash scripts/setup_env.sh; rc=$?
    if [ ! -d .models ] || [ ! -d prepared/fama ]; then
        log "fresh clone: extracting models and building prepared/fama"
        cp prepared/manifest.csv /tmp/manifest.git.csv
        .venv/bin/python -m campaign.prepare --jobs 16 && log "prepare done"
        cmp -s prepared/manifest.csv /tmp/manifest.git.csv && log "manifest identical to git" || log "WARNING manifest differs from git"
        log "setup_env.sh again (self-check)"; bash scripts/setup_env.sh; rc=$?
    fi
    [ $rc -eq 0 ] || { log "SETUP FAILED rc=$rc"; exit 1; }
    log "SETUP OK"
    scripts/run_campaign.sh campaign/configs/pilot.json results/pilot_i9 && wait_runner results/pilot_i9
    log "PILOT DONE" ;;
pilot)
    scripts/run_campaign.sh campaign/configs/pilot.json results/pilot_i9 && wait_runner results/pilot_i9
    log "PILOT DONE" ;;
pilot_bdd_opt)
    scripts/run_campaign.sh ~/code/bdd_opt/pilot_bdd_opt.json results/pilot_i9_bdd_opt && wait_runner results/pilot_i9_bdd_opt
    log "PILOT_BDD_OPT DONE" ;;
rq2)
    scripts/run_campaign.sh campaign/configs/rq2_main.json results/rq2_main && wait_runner results/rq2_main
    log "RQ2_MAIN DONE"
    scripts/run_campaign.sh campaign/configs/rq2_sat_solvers.json results/rq2_sat_solvers && wait_runner results/rq2_sat_solvers
    log "RQ2_SAT_SOLVERS DONE"
    scripts/run_campaign.sh ~/code/bdd_opt/rq2_bdd_opt.json results/rq2_bdd_opt && wait_runner results/rq2_bdd_opt
    log "RQ2_BDD_OPT DONE" ;;
esac
