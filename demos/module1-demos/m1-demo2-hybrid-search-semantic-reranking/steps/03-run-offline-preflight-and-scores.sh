#!/usr/bin/env bash
set -euo pipefail
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/../../../.." && pwd)"
cd "$ROOT"
REPORT="${AI300_DEMO_REPORT_DIR:-$ROOT/docs/sample-reports}/m1-demo2-azure-report.json"
[ -f "$REPORT" ] || REPORT="$ROOT/docs/sample-reports/m1-demo2-azure-report.json"
bash "$ROOT/module1/m1-c3/scripts/preflight_check.sh" --offline >/dev/null
python3 - "$REPORT" <<'PY'
import json, sys
d = json.load(open(sys.argv[1]))
assert "rrf_fused_score" in d["scores"] and "semantic_reranker_score" in d["scores"]
print(json.dumps(d["scores"], indent=2))
PY
