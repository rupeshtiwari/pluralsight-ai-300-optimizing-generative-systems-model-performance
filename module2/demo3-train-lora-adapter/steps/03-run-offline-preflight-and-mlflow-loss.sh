#!/usr/bin/env bash
set -euo pipefail
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/../../.." && pwd)"
cd "$ROOT"
REPORT="${AI300_DEMO_REPORT_DIR:-$ROOT/app/docs/sample-reports}/m2-demo3-azure-report.json"
[ -f "$REPORT" ] || REPORT="$ROOT/app/docs/sample-reports/m2-demo3-azure-report.json"
bash "$ROOT/module2/demo3-train-lora-adapter/scripts/preflight_check.sh" --offline >/dev/null
echo "[OFFLINE SAMPLE] Sanitized sample report preview — NOT live Azure execution."
python3 - "$REPORT" <<'PY'
import json, sys
d = json.load(open(sys.argv[1]))
assert d["mlflow"]["epoch_2_val_loss"] < d["mlflow"]["epoch_1_val_loss"]
print(json.dumps({"lora": d["lora"], "mlflow": d["mlflow"]}, indent=2))
PY
