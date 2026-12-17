#!/usr/bin/env bash
# MP06: Safe transient state reset. Preserves immutable run evidence, consumed final-test ledger, and Azure resources.
set -euo pipefail

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
STATE_DIR="$ROOT/app/.state"
TARGET="${1:-all}"

ALL_DEMOS=(m1-demo1 m1-demo2 m1-demo3 m2-demo1 m2-demo2 m2-demo3 m2-demo4 m3-demo1 m3-demo2 m3-demo3 m3-demo4)

validate_demo() {
  for d in "${ALL_DEMOS[@]}"; do
    [ "$d" = "$1" ] && return 0
  done
  return 1
}

echo "[reset-lab] Preserving immutable evidence (app/evidence/), consumed final-test ledger (app/.state/consumed-final-tests/), and Azure resources."
mkdir -p "$STATE_DIR"

if [ "$TARGET" = "all" ]; then
  for d in "${ALL_DEMOS[@]}"; do
    if [ -f "$STATE_DIR/${d}.json" ]; then
      rm -f "$STATE_DIR/${d}.json"
      echo "[reset-lab] Cleared transient run pointer: app/.state/${d}.json"
    fi
  done
else
  validate_demo "$TARGET" || { echo "Unknown demo: $TARGET (expected m1-demo1..m3-demo4 or all)" >&2; exit 2; }
  if [ -f "$STATE_DIR/${TARGET}.json" ]; then
    rm -f "$STATE_DIR/${TARGET}.json"
    echo "[reset-lab] Cleared transient run pointer: app/.state/${TARGET}.json"
  else
    echo "[reset-lab] No transient run pointer found for $TARGET"
  fi
fi

echo "[reset-lab] Done. Consumed final-test ledger and retained evidence folders are untouched; no Azure resources were modified."
