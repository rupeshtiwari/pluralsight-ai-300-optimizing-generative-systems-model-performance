#!/usr/bin/env bash
# Same engine from a checkout, Git worktree or extracted source archive.
set -euo pipefail
script_dir="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)"
repo_root="$(cd -- "$script_dir/../../.." && pwd)"
app_root="$repo_root/app"
if [[ ! -f "$app_root/course-contract.json" || ! -d "$app_root/ai300" ]]; then
  echo "Missing learner source root beside this wrapper; extract the complete source tree." >&2
  exit 2
fi
cd "$app_root"
PYTHONPATH="$app_root${PYTHONPATH:+:$PYTHONPATH}" exec "${PYTHON:-python3}" -m ai300.cli --demo m3-demo4 check "$@"
