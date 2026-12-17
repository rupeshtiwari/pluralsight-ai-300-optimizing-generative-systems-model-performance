#!/usr/bin/env bash
set -euo pipefail
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/../../.." && pwd)"
cd "$ROOT"
REPORT="${AI300_DEMO_REPORT_DIR:-$ROOT/app/docs/sample-reports}/m2-demo1-azure-report.json"
[ -f "$REPORT" ] || REPORT="$ROOT/app/docs/sample-reports/m2-demo1-azure-report.json"
bash "$ROOT/module2/demo1-fine-tune-domain-embeddings/scripts/preflight_check.sh" --offline >/dev/null
echo "[OFFLINE SAMPLE] Sanitized sample report preview — NOT live Azure execution."
python3 - "$REPORT" <<'PY'
import json, sys
d = json.load(open(sys.argv[1]))
m = d["metrics"]
assert m["tuned_vector_ndcg_at_5"] > m["bge_vector_ndcg_at_5"] > m["mini_vector_ndcg_at_5"]
print(json.dumps(m, indent=2))
PY
