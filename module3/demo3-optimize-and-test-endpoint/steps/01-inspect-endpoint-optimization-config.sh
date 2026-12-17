#!/usr/bin/env bash
set -euo pipefail
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/../../.." && pwd)"
cd "$ROOT"
python3 - <<'PY'
import json
from pathlib import Path

cfg = json.loads(Path("app/configs/m3-demo3.json").read_text())
assert cfg["token_limits"] == [64, 96]
assert cfg["latency_budget_ms"] == 30000
assert cfg["resource_gates"]["CpuUtilizationPercentage"] == 90
print("Step 01 OK: app/configs/m3-demo3.json verified")
PY
