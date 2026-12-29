#!/bin/sh
# Replication entry point. See REPLICATE.md.
#   ./REPLICATE.sh --check         recompute every published number from the published raw data
#   ./REPLICATE.sh --rerun run6    regenerate the raw data for one run, from scratch
set -eu
cd "$(dirname "$0")"
PY=${PY:-python3}

case "${1:---check}" in
--check)
    echo "== manifest =="
    sha256sum -c SHA256SUMS --quiet && echo "SHA256SUMS: every published file matches" || {
        echo "SHA256SUMS: MISMATCH -- files differ from what was published"; exit 1; }
    echo
    echo "== frozen preregistrations =="
    for d in bench bench2 family2 transfer bench6 bench7 bench8 critic; do
        ( cd "$d" && sha256sum -c FROZEN*.sha256 --quiet \
          && echo "$d: preregistration intact, $(cat FROZEN*_AT ../FROZEN_AT 2>/dev/null | head -1)" ) \
          || { echo "$d: PREREGISTRATION ALTERED"; exit 1; }
    done
    echo
    echo "== recompute every published statistic from the raw rows =="
    $PY recheck_all.py
    echo
    echo "== recompute all 1,600 held-out scores of runs 6 and 7 from the stored formulas =="
    if command -v gcc >/dev/null; then exec $PY rescore.py; fi
    echo "SKIPPED: this step needs gcc. The scores in rows.jsonl were NOT checked."
    ;;
--rerun)
    run=${2:?usage: ./REPLICATE.sh --rerun run6}
    case "$run" in
    run6) bench=bench6; cmp=compare6.py; an=analyse6.py ;;
    run7) bench=bench7; cmp=compare7.py; an=analyse7.py ;;
    *) echo "rerunnable from this script: run6, run7."
       echo "run1, run2, run4 and run5 are rerun from bench/, bench2/, family2/ and transfer/;"
       echo "each holds its own runner and its command is in its RESULT or PLAN file." ; exit 2 ;;
    esac
    out=../rerun-$run-$(date -u +%Y%m%dT%H%M%SZ)
    # Fail fast and say why, instead of dying inside the worker pool after wasting time.
    if ! $PY -c "import openevolve" 2>/dev/null; then
        cat <<'EOT'
openevolve is not installed, and two of the ten arms need it.

The published runners are frozen and cannot be edited, so a rerun without openevolve
is NOT the preregistered comparison. Your options:

  1. Install it, and get the real ten-arm result:
         pip install "git+https://github.com/algorithmicsuperintelligence/openevolve@e01390d5de247f74ad12d83c147a063e5819f632"
     This is the exact commit our runs used. The PyPI release 0.4.2 has different code
     in the part we use, and we have not tested whether it gives the same numbers.

  2. Offline or sealed machine: run eight arms instead, which gives five of the seven
     tests, with Holm over five rather than seven. The corrected p-values are then NOT
     comparable with the published ones.
         python3 rerun_without_openevolve.py BENCH OUT
         python3 analyse_without_openevolve.py OUT
     (BENCH is bench6 or bench7.)

We previously stated that "the other eight run without it". That was wrong: the worker
pool aborts at the first openevolve job and the whole run fails. Found by
another AI session of this same project on 2026-12-29, and corrected here.
EOT
        exit 1
    fi
    echo "Rerunning $run from scratch into $out. Run 6 took us 34 minutes and run 7 took 104, with 3 workers."
    echo "The preregistration is checked first; if it has been altered, nothing runs."
    ( cd "$bench" && sha256sum -c FROZEN*.sha256 --quiet \
      && WORKERS=${WORKERS:-3} $PY "$cmp" "$out" && $PY "$an" "$out" )
    echo
    echo "Compare the printed tests against $run/analysis.json in this repository."
    echo "If they differ, that is a finding. Please open an issue."
    ;;
*) sed -n '2,5p' "$0"; exit 2 ;;
esac
