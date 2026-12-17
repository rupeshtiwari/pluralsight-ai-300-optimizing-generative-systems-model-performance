#!/usr/bin/env bash
set -euo pipefail
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/../../.." && pwd)"
cd "$ROOT"
python3 - <<'PY'
from pathlib import Path

common_src = Path("app/jobs/common.py").read_text()
assert "def response_features" in common_src and "-100" in common_src
train_src = Path("app/jobs/train_lora.py").read_text()
assert "LoraConfig" in train_src or "lora" in train_src.lower()
demos_src = Path("app/ai300/demos.py").read_text()
assert "def lora_train" in demos_src
print("Step 02 OK: response_features (-100 mask) & train_lora.py verified")
PY
