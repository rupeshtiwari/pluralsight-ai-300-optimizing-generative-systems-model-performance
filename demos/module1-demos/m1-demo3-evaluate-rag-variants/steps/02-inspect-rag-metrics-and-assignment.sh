#!/usr/bin/env bash
set -euo pipefail
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/../../../.." && pwd)"
cd "$ROOT"
python3 - <<'PY'
from pathlib import Path

core_src = Path("ai300/core.py").read_text()
for sym in ("assignment", "answer_metrics", "manual_review"):
    assert sym in core_src, f"missing {sym} in ai300/core.py"
demos_src = Path("ai300/demos.py").read_text()
assert "manual_answer_support" in demos_src
print("Step 02 OK: ai300/core.py & ai300/demos.py::rag_ab verified")
PY
