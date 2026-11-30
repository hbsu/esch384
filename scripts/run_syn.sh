#!/bin/bash
# Usage: scripts/run_syn.sh [nalz] [period_ns] [part]   (default: 1, 15, syn/part.tcl)
#   Core-only place and route of esch384; reports go to
#   syn/reports/<part>_nalz<n>_<period>ns/. Fails if routing or timing fails.
set -u
source "$(dirname "$0")/env.sh"
N="${1:-1}"; P="${2:-15}"
PART="${3:-$(awk '/^set PART/{print $3}' "$REPO_ROOT/syn/part.tcl")}"
OUT="$REPO_ROOT/syn/reports/${PART}_nalz${N}_${P}ns"
W="$REPO_ROOT/sim/run_syn_${PART}_${N}_${P}"
mkdir -p "$W" "$OUT" && cd "$W" || exit 1
vivado -mode batch -nojournal -log impl.log -source "$REPO_ROOT/syn/run_syn.tcl" \
  -tclargs "$REPO_ROOT/rtl" "$PART" "$P" "$N" "$OUT" >/dev/null 2>&1 \
  || { grep "^ERROR" impl.log; echo "SYN FAILED"; exit 1; }
grep -E "^CRITICAL WARNING|inferring latch" impl.log && { echo "SYN FAILED"; exit 1; }
grep "^RESULT" impl.log | tee "$OUT/result.txt"
grep -q "^RESULT" impl.log || { echo "SYN FAILED"; exit 1; }
grep -qE " wns=-" "$OUT/result.txt" && { echo "TIMING NOT MET"; exit 1; }
echo "SYN PASSED"
