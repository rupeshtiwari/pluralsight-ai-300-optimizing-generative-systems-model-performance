#!/usr/bin/env bash
set -euo pipefail
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/../../.." && pwd)"
cd "$ROOT"
python3 - <<'PY'
import json
from pathlib import Path

cfg = json.loads(Path("app/configs/m3-demo1.json").read_text())
assert cfg["gates"]["schema_validity"] == 1.0
assert cfg["gates"]["max_regression"] == 0.0
assert cfg["minimum_by_query_type"] == {"exact_identifier": 2, "paraphrase": 2, "general": 2}
print("Step 01 OK: app/configs/m3-demo1.json quality gates verified")
PY
