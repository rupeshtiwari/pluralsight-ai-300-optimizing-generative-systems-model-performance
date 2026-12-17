#!/usr/bin/env bash
set -euo pipefail
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/../../../.." && pwd)"
cd "$ROOT"
REPORT="${AI300_DEMO_REPORT_DIR:-$ROOT/docs/sample-reports}/m2-demo4-azure-report.json"
[ -f "$REPORT" ] || REPORT="$ROOT/docs/sample-reports/m2-demo4-azure-report.json"
bash "$ROOT/module2/m2-c6/scripts/preflight_check.sh" --offline >/dev/null
python3 - "$REPORT" <<'PY'
import json, sys
d = json.load(open(sys.argv[1]))
assert [r["rank"] for r in d["runs"]] == [4, 8]
print(json.dumps(d["runs"], indent=2))
PY
