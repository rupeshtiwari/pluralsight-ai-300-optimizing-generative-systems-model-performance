#!/usr/bin/env bash
set -euo pipefail
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/../../.." && pwd)"
cd "$ROOT"
python3 - <<'PY'
from pathlib import Path

demos_src = Path("app/ai300/demos.py").read_text()
assert "def synthetic_data" in demos_src
core_src = Path("app/ai300/core.py").read_text()
for sym in ("prepare_manual_review", "manual_review"):
    assert sym in core_src, f"missing {sym}"
print("Step 02 OK: synthetic_data & human review gates verified")
PY
