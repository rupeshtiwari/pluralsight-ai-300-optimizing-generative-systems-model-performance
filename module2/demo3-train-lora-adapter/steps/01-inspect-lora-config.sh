#!/usr/bin/env bash
set -euo pipefail
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/../../.." && pwd)"
cd "$ROOT"
python3 - <<'PY'
import json
from pathlib import Path

cfg = json.loads(Path("app/configs/m2-demo3.json").read_text())
assert cfg["rank"] == 4 and cfg["target_modules"] == ["q_proj", "v_proj"]
assert cfg["batch_size"] == 1 and cfg["max_length"] == 512
print("Step 01 OK: app/configs/m2-demo3.json verified")
PY
