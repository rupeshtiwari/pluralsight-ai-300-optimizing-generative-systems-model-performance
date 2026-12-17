#!/usr/bin/env bash
set -euo pipefail
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/../../.." && pwd)"
cd "$ROOT"
python3 - <<'PY'
import json
from pathlib import Path

cfg = json.loads(Path("app/configs/m1-demo1.json").read_text())
assert cfg["chunk_sizes"] == [64, 128, 192]
assert cfg["latency_budget_ms"] == 30000
az = Path("app/ai300/azure.py").read_text()
for sym in ("policy_filter", "encode", "rejected"):
    assert sym in az, f"missing {sym} in app/ai300/azure.py"
print("Step 01 OK: app/configs/m1-demo1.json & app/ai300/azure.py verified")
PY
