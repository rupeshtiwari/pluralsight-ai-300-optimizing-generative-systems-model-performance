#!/usr/bin/env bash
# MP01: One-click macOS setup & readiness check with verbose secret-redacted logging.
set -euo pipefail

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
APP="$ROOT/app"
LOG_DIR="$APP/.state"
LOG_FILE="$LOG_DIR/setup-mac.log"
mkdir -p "$LOG_DIR"

MODE="install"
for arg in "$@"; do
  case "$arg" in
    --check|--dry-run) MODE="check" ;;
    -h|--help)
      cat <<'USAGE'
Usage: ./setup-mac.sh [--check|--dry-run]
Checks macOS/Python 3.11+/Azure CLI, creates/updates .venv, installs pinned dependencies from app/requirements.txt,
verifies config.local.json readiness (without provisioning paid Azure resources), and writes verbose logs to app/.state/setup-mac.log.
USAGE
      exit 0 ;;
    *) echo "Unknown argument: $arg" >&2; exit 2 ;;
  esac
done

redact() {
  sed -E 's/(Bearer |api-key[=: ]+|AZURE_CLIENT_SECRET=|AZURE_SEARCH_KEY=|AZURE_OPENAI_API_KEY=|github_pat_|gho_)[A-Za-z0-9._-]+/\1[REDACTED]/g'
}

log() {
  local ts msg
  ts="$(date -u +"%Y-%m-%dT%H:%M:%SZ")"
  msg="[$ts] $*"
  printf '%s\n' "$msg" | redact | tee -a "$LOG_FILE"
}

: > "$LOG_FILE"
log "Starting AI-300 macOS setup (mode=$MODE, root=$ROOT)"
log "OS: $(uname -s) $(uname -m) $(sw_vers -productVersion 2>/dev/null || echo 'non-macOS')"

PY_BIN=""
for candidate in python3.12 python3.11 python3; do
  if command -v "$candidate" >/dev/null 2>&1; then
    if "$candidate" -c 'import sys; assert sys.version_info >= (3, 11)' >/dev/null 2>&1; then
      PY_BIN="$(command -v "$candidate")"
      break
    fi
  fi
done
if [ -z "$PY_BIN" ]; then
  log "ERROR: Python 3.11+ is required (Python 3.12.16 recommended). Install Python 3.12 and rerun ./setup-mac.sh."
  exit 2
fi
log "Python selected: $PY_BIN ($("$PY_BIN" --version))"

if command -v az >/dev/null 2>&1; then
  log "Azure CLI: $(az version --query '"azure-cli"' -o tsv 2>/dev/null || az --version | head -n1)"
  if az account show --query '{subscription:name,id:id,tenantId:tenantId}' -o json >/dev/null 2>&1; then
    log "Azure CLI login: ACTIVE ($(az account show --query id -o tsv 2>/dev/null || echo 'set'))"
  else
    log "Azure CLI login: NOT LOGGED IN (run 'az login' before live Azure runs; offline walkthroughs still work)"
  fi
else
  log "Azure CLI: NOT FOUND (install via 'brew install azure-cli' before live Azure runs)"
fi

REQ_FILE="$APP/requirements.txt"
[ -f "$REQ_FILE" ] || REQ_FILE="$APP/requirements-client.txt"
log "Requirements manifest: $REQ_FILE"

if [ "$MODE" = "install" ]; then
  if [ ! -d "$ROOT/.venv" ]; then
    log "Creating virtual environment at $ROOT/.venv..."
    "$PY_BIN" -m venv "$ROOT/.venv"
  else
    log "Updating existing virtual environment at $ROOT/.venv..."
  fi
  VENV_PY="$ROOT/.venv/bin/python3"
  log "Upgrading pip..."
  "$VENV_PY" -m pip install --upgrade pip 2>&1 | redact | tee -a "$LOG_FILE"
  if [ "$(uname -s)" = "Darwin" ]; then
    log "Installing torch==2.14.1 (macOS PyPI) + pinned client dependencies..."
    "$VENV_PY" -m pip install torch==2.14.1 -r "$REQ_FILE" 2>&1 | redact | tee -a "$LOG_FILE"
  else
    log "Installing CPU torch==2.14.1 + pinned client dependencies..."
    "$VENV_PY" -m pip install torch==2.14.1 --index-url https://download.pytorch.org/whl/cpu 2>&1 | redact | tee -a "$LOG_FILE"
    "$VENV_PY" -m pip install -r "$REQ_FILE" 2>&1 | redact | tee -a "$LOG_FILE"
  fi
  "$VENV_PY" -m pip check 2>&1 | redact | tee -a "$LOG_FILE"
  log "Installed package summary:"
  "$VENV_PY" -m pip list --format=columns 2>&1 | head -n 30 | redact | tee -a "$LOG_FILE"
else
  log "[dry-run] Skipping .venv package installation; checking existing environment only."
  if [ -x "$ROOT/.venv/bin/python3" ]; then
    log "Existing .venv Python: $("$ROOT/.venv/bin/python3" --version)"
  else
    log "Existing .venv: not created yet (run ./setup-mac.sh without --check to create .venv)"
  fi
fi

CFG_ROOT="$ROOT/config.local.json"
CFG_APP="$APP/config.local.json"
if [ -f "$CFG_ROOT" ]; then
  CFG_FOUND="$CFG_ROOT"
elif [ -f "$CFG_APP" ]; then
  CFG_FOUND="$CFG_APP"
else
  CFG_FOUND=""
fi

if [ -z "$CFG_FOUND" ]; then
  log "config.local.json: NOT FOUND (no Azure resources modified). To prepare live runs: cp app/config.example.json config.local.json"
else
  REPLACE_COUNT="$("$PY_BIN" -c 'import json,sys; d=json.load(open(sys.argv[1])); print(sum(1 for k,v in d.items() if isinstance(v,str) and "REPLACE" in v))' "$CFG_FOUND" 2>/dev/null || echo "unknown")"
  log "config.local.json: FOUND at $CFG_FOUND (placeholder REPLACE fields remaining: $REPLACE_COUNT)"
fi

log "Setup finished cleanly. Log saved to $LOG_FILE"
echo ""
echo "Next commands:"
echo "  1. Offline check (zero Azure needed): ./preflight-check --all"
echo "  2. Plan live setup (read-only):       PYTHONPATH=app python3 -m ai300.setup plan"
echo "  3. Live validation (opt-in Azure):    ./run-live-validation --demo m1-demo1"
