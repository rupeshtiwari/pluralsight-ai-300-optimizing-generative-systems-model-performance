#!/usr/bin/env bash
set -euo pipefail
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/../../.." && pwd)"
cd "$ROOT"
REPORT="${AI300_DEMO_REPORT_DIR:-$ROOT/app/docs/sample-reports}/m2-demo4-azure-report.json"
[ -f "$REPORT" ] || REPORT="$ROOT/app/docs/sample-reports/m2-demo4-azure-report.json"
bash "$ROOT/module2/demo4-tune-lora-rank-and-checkpoints/scripts/preflight_check.sh" --offline >/dev/null
echo "[OFFLINE SAMPLE] Sanitized sample report preview — NOT live Azure execution."
python3 - "$REPORT" <<'PY'
import json, sys
d = json.load(open(sys.argv[1]))
assert [r["rank"] for r in d["runs"]] == [4, 8]
print(json.dumps(d["runs"], indent=2))
PY
