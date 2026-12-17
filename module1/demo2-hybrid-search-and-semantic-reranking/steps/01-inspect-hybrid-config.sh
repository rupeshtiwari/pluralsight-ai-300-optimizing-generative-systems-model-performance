#!/usr/bin/env bash
set -euo pipefail
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/../../.." && pwd)"
cd "$ROOT"
python3 - <<'PY'
import json
from pathlib import Path

cfg = json.loads(Path("app/configs/m1-demo2.json").read_text())
assert cfg["semantic_candidates"] == 50
assert cfg["latency_budget_ms"] == 30000
az = Path("app/ai300/azure.py").read_text()
assert "semantic" in az and "hybrid" in az
print("Step 01 OK: app/configs/m1-demo2.json & app/ai300/azure.py verified")
PY
