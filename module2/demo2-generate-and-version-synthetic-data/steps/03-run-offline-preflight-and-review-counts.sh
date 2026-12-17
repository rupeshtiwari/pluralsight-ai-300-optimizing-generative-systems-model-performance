#!/usr/bin/env bash
set -euo pipefail
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/../../.." && pwd)"
cd "$ROOT"
REPORT="${AI300_DEMO_REPORT_DIR:-$ROOT/app/docs/sample-reports}/m2-demo2-azure-report.json"
[ -f "$REPORT" ] || REPORT="$ROOT/app/docs/sample-reports/m2-demo2-azure-report.json"
bash "$ROOT/module2/demo2-generate-and-version-synthetic-data/scripts/preflight_check.sh" --offline >/dev/null
echo "[OFFLINE SAMPLE] Sanitized sample report preview — NOT live Azure execution."
python3 - "$REPORT" <<'PY'
import json, sys
d = json.load(open(sys.argv[1]))
assert d["human_reviewed_approved"] + d["rejected_policy_drift"] == d["generated_pairs"]
print(json.dumps({k: d[k] for k in ("generated_pairs", "human_reviewed_approved", "rejected_policy_drift", "splits")}, indent=2))
PY
