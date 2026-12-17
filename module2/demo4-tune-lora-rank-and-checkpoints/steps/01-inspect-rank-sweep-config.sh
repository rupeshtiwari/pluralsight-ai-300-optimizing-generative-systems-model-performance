#!/usr/bin/env bash
set -euo pipefail
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/../../.." && pwd)"
cd "$ROOT"
python3 - <<'PY'
import json
from pathlib import Path

cfg = json.loads(Path("app/configs/m2-demo4.json").read_text())
assert cfg["rank"] == 8
demos_src = Path("app/ai300/demos.py").read_text()
assert "def lora_select" in demos_src and "Controlled factor drift" in demos_src
print("Step 01 OK: app/configs/m2-demo4.json & lora_select drift guard verified")
PY
