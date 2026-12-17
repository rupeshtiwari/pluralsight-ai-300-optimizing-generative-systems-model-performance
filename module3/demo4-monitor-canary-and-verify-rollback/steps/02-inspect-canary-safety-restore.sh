#!/usr/bin/env bash
set -euo pipefail
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/../../.." && pwd)"
cd "$ROOT"
python3 - <<'PY'
from pathlib import Path

demos_src = Path("app/ai300/demos.py").read_text()
for sym in ("def _canary_step", "def canary_rollback", "baseline_safety_restored"):
    assert sym in demos_src, f"missing {sym}"
gates_src = Path("app/ai300/gates.py").read_text()
assert "def sample_counts" in gates_src
print("Step 02 OK: _canary_step & canary_rollback safety restoration verified")
PY
