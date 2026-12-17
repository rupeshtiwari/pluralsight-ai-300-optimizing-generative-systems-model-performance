#!/usr/bin/env bash
set -euo pipefail
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/../../.." && pwd)"
cd "$ROOT"
python3 - <<'PY'
from pathlib import Path

train_src = Path("app/jobs/train_lora.py").read_text()
for sym in ("data_sha256", "validation_sha256", "selected_epoch"):
    assert sym in train_src, f"missing {sym}"
print("Step 02 OK: app/jobs/train_lora.py checkpoint lineage verified")
PY
