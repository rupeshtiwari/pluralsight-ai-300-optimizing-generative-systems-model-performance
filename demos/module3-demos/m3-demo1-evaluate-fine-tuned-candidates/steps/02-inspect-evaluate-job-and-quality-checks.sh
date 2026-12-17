#!/usr/bin/env bash
set -euo pipefail
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/../../../.." && pwd)"
cd "$ROOT"
python3 - <<'PY'
from pathlib import Path

eval_src = Path("jobs/evaluate.py").read_text()
assert "retrieved_context_sha256" in eval_src
gates_src = Path("ai300/gates.py").read_text()
assert "def quality_checks" in gates_src
demos_src = Path("ai300/demos.py").read_text()
assert "def model_evaluate" in demos_src
print("Step 02 OK: jobs/evaluate.py & ai300/gates.py verified")
PY
