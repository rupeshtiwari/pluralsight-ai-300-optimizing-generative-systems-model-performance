#!/usr/bin/env bash
set -euo pipefail
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/../../../.." && pwd)"
cd "$ROOT"
REPORT="${AI300_DEMO_REPORT_DIR:-$ROOT/docs/sample-reports}/m3-demo3-azure-report.json"
[ -f "$REPORT" ] || REPORT="$ROOT/docs/sample-reports/m3-demo3-azure-report.json"
bash "$ROOT/module3/m3-c4/scripts/preflight_check.sh" --offline >/dev/null
python3 - "$REPORT" <<'PY'
import json, sys
d = json.load(open(sys.argv[1]))
assert [b["max_new_tokens"] for b in d["benchmark"]] == [64, 96]
assert d["benchmark"][1]["ns922_revocation_clipped"] is False
print(json.dumps(d["benchmark"], indent=2))
PY
