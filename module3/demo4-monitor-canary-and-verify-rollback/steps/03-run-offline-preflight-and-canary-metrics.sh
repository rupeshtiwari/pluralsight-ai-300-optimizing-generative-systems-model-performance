#!/usr/bin/env bash
set -euo pipefail
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/../../.." && pwd)"
cd "$ROOT"
REPORT="${AI300_DEMO_REPORT_DIR:-$ROOT/app/docs/sample-reports}/m3-demo4-azure-report.json"
[ -f "$REPORT" ] || REPORT="$ROOT/app/docs/sample-reports/m3-demo4-azure-report.json"
bash "$ROOT/module3/demo4-monitor-canary-and-verify-rollback/scripts/preflight_check.sh" --offline >/dev/null
echo "[OFFLINE SAMPLE] Sanitized sample report preview — NOT live Azure execution."
python3 - "$REPORT" <<'PY'
import json, sys
d = json.load(open(sys.argv[1]))
assert d["canary_90_10"]["candidate_pct"] == 10
assert d["rollback_rehearsal"]["baseline_pct"] == 100 and d["rollback_rehearsal"]["routed_identity_verified"] is True
print(json.dumps({"canary_90_10": d["canary_90_10"], "rollback_rehearsal": d["rollback_rehearsal"]}, indent=2))
PY
