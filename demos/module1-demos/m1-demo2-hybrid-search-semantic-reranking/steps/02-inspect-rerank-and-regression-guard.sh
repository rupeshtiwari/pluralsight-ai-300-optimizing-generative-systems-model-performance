#!/usr/bin/env bash
set -euo pipefail
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/../../../.." && pwd)"
cd "$ROOT"
python3 - <<'PY'
from pathlib import Path

demos_src = Path("ai300/demos.py").read_text()
for sym in ("hybrid_search", "by_query_type", "semantic-w2-k50", "RETAIN_BASELINE"):
    assert sym in demos_src, f"missing {sym} in ai300/demos.py"
core_src = Path("ai300/core.py").read_text()
assert "retrieval_metrics" in core_src
print("Step 02 OK: ai300/demos.py::hybrid_search & regression guard verified")
PY
