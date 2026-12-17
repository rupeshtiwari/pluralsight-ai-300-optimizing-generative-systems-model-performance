#!/usr/bin/env bash
set -euo pipefail
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/../../.." && pwd)"
cd "$ROOT"
REPORT="${AI300_DEMO_REPORT_DIR:-$ROOT/app/docs/sample-reports}/m3-demo2-azure-report.json"
[ -f "$REPORT" ] || REPORT="$ROOT/app/docs/sample-reports/m3-demo2-azure-report.json"
bash "$ROOT/module3/demo2-deploy-versioned-model/scripts/preflight_check.sh" --offline >/dev/null
echo "[OFFLINE SAMPLE] Sanitized sample report preview — NOT live Azure execution."
python3 - "$REPORT" <<'PY'
import json, sys
d = json.load(open(sys.argv[1]))
assert d["traffic"]["candidate_r8"] == 0 and d["direct_smoke_test"]["schema_valid"] is True
print(json.dumps({"traffic": d["traffic"], "direct_smoke_test": d["direct_smoke_test"]}, indent=2))
PY
