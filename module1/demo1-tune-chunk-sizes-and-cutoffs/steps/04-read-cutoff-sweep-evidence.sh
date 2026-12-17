#!/usr/bin/env bash
set -euo pipefail
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/../../.." && pwd)"
cd "$ROOT"
REPORT="${AI300_DEMO_REPORT_DIR:-$ROOT/app/docs/sample-reports}/m1-demo1-azure-report.json"
[ -f "$REPORT" ] || REPORT="$ROOT/app/docs/sample-reports/m1-demo1-azure-report.json"
echo "[OFFLINE SAMPLE] Sanitized sample report preview — NOT live Azure execution."
python3 - "$REPORT" <<'PY'
import json, sys
d = json.load(open(sys.argv[1]))
assert len(d["cutoff_sweep"]) == 2
print(json.dumps(d["cutoff_sweep"], indent=2))
PY
