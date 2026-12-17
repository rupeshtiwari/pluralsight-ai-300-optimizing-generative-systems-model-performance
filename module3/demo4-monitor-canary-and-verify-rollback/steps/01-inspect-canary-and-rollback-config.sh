#!/usr/bin/env bash
set -euo pipefail
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/../../.." && pwd)"
cd "$ROOT"
python3 - <<'PY'
import json
from pathlib import Path

cfg = json.loads(Path("app/configs/m3-demo4.json").read_text())
assert cfg["requests"] == 60 and cfg["latency_budget_ms"] == 30000
assert cfg["resource_gates"]["CpuMemoryUtilizationPercentage"] == 90
print("Step 01 OK: app/configs/m3-demo4.json canary & resource gates verified")
PY
