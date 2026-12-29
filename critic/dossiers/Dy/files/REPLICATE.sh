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
    for d in bench6 bench7; do
        [ -f "$d/FROZEN"*.sha256 ] || continue
        ( cd "$d" && sha256sum -c FROZEN*.sha256 --quiet \
          && echo "$d: preregistration intact, $(cat FROZEN*_AT)" ) \
          || { echo "$d: PREREGISTRATION ALTERED"; exit 1; }
    done
    echo
    echo "== recompute every published statistic from the raw rows =="
    exec $PY recheck_all.py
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
    $PY -c "import openevolve" 2>/dev/null || { echo "openevolve is needed for two arms; see REPLICATE.md"; exit 1; }
    out=../rerun-$run-$(date -u +%Y%m%dT%H%M%SZ)
    echo "Rerunning $run from scratch into $out. This takes hours."
    echo "The preregistration is checked first; if it has been altered, nothing runs."
    ( cd "$bench" && sha256sum -c FROZEN*.sha256 --quiet \
      && WORKERS=${WORKERS:-3} $PY "$cmp" "$out" && $PY "$an" "$out" )
    echo
    echo "Compare the printed tests against $run/analysis.json in this repository."
    echo "If they differ, that is a finding. Please open an issue."
    ;;
*) sed -n '2,5p' "$0"; exit 2 ;;
esac
