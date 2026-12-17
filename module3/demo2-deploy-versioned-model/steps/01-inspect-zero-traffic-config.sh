#!/usr/bin/env bash
set -euo pipefail
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/../../.." && pwd)"
cd "$ROOT"
python3 - <<'PY'
import json
from pathlib import Path

cfg = json.loads(Path("app/configs/m3-demo2.json").read_text())
assert cfg["traffic"] == 0
demos_src = Path("app/ai300/demos.py").read_text()
assert "def model_deploy" in demos_src and "identity.json" in demos_src
print("Step 01 OK: app/configs/m3-demo2.json (traffic=0) & model_deploy verified")
PY
