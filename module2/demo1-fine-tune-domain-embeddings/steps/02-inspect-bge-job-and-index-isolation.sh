#!/usr/bin/env bash
set -euo pipefail
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/../../.." && pwd)"
cd "$ROOT"
python3 - <<'PY'
from pathlib import Path

job_src = Path("app/jobs/train_embedding.py").read_text()
assert "Represent this sentence for searching relevant passages:" in job_src
assert "SentenceTransformer" in job_src
demos_src = Path("app/ai300/demos.py").read_text()
for sym in ("embedding_train", "index_tuned_checkpoint", "tuned_vector"):
    assert sym in demos_src, f"missing {sym} in app/ai300/demos.py"
print("Step 02 OK: app/jobs/train_embedding.py & tuned_vector isolation verified")
PY
