#!/usr/bin/env bash
set -euo pipefail
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/../../../.." && pwd)"
cd "$ROOT"
REPORT="${AI300_DEMO_REPORT_DIR:-$ROOT/docs/sample-reports}/m3-demo1-azure-report.json"
[ -f "$REPORT" ] || REPORT="$ROOT/docs/sample-reports/m3-demo1-azure-report.json"
bash "$ROOT/module3/m3-c2/scripts/preflight_check.sh" --offline >/dev/null
python3 - "$REPORT" <<'PY'
import json, sys
d = json.load(open(sys.argv[1]))
assert len(d["candidates"]) == 3 and d["candidates"][-1]["policy_support"] > d["candidates"][0]["policy_support"]
print(json.dumps(d["candidates"], indent=2))
PY
