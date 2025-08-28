
#!/usr/bin/env bash
set -euo pipefail

# ===============================================
# Universal QA Framework - Environment Setup
# ===============================================
# Bootstraps a local dev environment:
#  - Verifies Python >= 3.11 and pip
#  - Creates/activates a virtual environment .venv
#  - Installs project requirements
#  - Installs Playwright browsers
#  - Sets up Appium without sudo (handles EACCES by using ~/.npm-global)
#  - Verifies AWS CLI (optional)
#
# Usage:
#   chmod +x setup.sh
#   ./setup.sh
# ===============================================

PROJECT_ROOT="$(pwd)"

log() { printf "\033[1;34m[setup]\033[0m %s\n" "$*"; }
warn() { printf "\033[1;33m[warn ]\033[0m %s\n" "$*"; }
err()  { printf "\033[1;31m[error]\033[0m %s\n" "$*"; }

require_cmd() {
  if ! command -v "$1" >/dev/null 2>&1; then
    err "Missing required command: $1"
    return 1
  fi
}

PY_MIN_MAJOR=3
PY_MIN_MINOR=11

check_python() {
  if command -v python >/dev/null 2>&1; then
    PY_BIN="$(command -v python)"
  elif command -v python3 >/dev/null 2>&1; then
    PY_BIN="$(command -v python3)"
  else
    err "Python not found. Please install Python >= ${PY_MIN_MAJOR}.${PY_MIN_MINOR}"
    exit 1
  fi

  PY_VER="$($PY_BIN -c 'import sys; print(".".join(map(str, sys.version_info[:3])))')"
  PY_MAJ="$($PY_BIN -c 'import sys; print(sys.version_info.major)')"
  PY_MIN="$($PY_BIN -c 'import sys; print(sys.version_info.minor)')"
  if [ "$PY_MAJ" -lt "$PY_MIN_MAJOR" ] || { [ "$PY_MAJ" -eq "$PY_MIN_MAJOR" ] && [ "$PY_MIN" -lt "$PY_MIN_MINOR" ]; }; then
    err "Python >= ${PY_MIN_MAJOR}.${PY_MIN_MINOR} required, found ${PY_VER}"
    exit 1
  fi
  log "Using Python: $PY_BIN ($PY_VER)"
  echo "$PY_BIN"
}

create_venv() {
  local pybin="$1"
  if [ ! -d ".venv" ]; then
    log "Creating virtual environment in .venv"
    "$pybin" -m venv .venv
  else
    log "Virtual environment .venv already exists"
  fi

  # Activate
  if [ -f ".venv/bin/activate" ]; then
    # shellcheck disable=SC1091
    source .venv/bin/activate
  elif [ -f ".venv/Scripts/activate" ]; then
    # shellcheck disable=SC1091
    source .venv/Scripts/activate
  else :
    err "Could not find venv activation script"
    exit 1
  fi
  log "Virtual environment activated"
}

install_python_deps() {
  log "Upgrading pip and installing requirements.txt"
  python -m pip install -U pip wheel
  if [ -f "requirements.txt" ]; then
    pip install -r requirements.txt
  else
    warn "requirements.txt not found in $PROJECT_ROOT"
  fi
}

install_playwright_browsers() {
  if python - <<'PY' >/dev/null 2>&1
try:
  import playwright  # noqa: F401
  print("ok")
except Exception:
  pass
PY
  then
    log "Installing Playwright browsers"
    python -m playwright install
  else
    warn "Playwright not installed yet (check requirements.txt). Skipping browser install."
  fi
}

ensure_npm_prefix_writable() {
  # Determine npm global prefix and make it writable for current user if needed by switching to ~/.npm-global
  local current_prefix
  current_prefix="$(npm config get prefix 2>/dev/null || true)"
  if [ -z "${current_prefix}" ]; then
    # Fallback: derive from npm root -g
    if npm root -g >/dev/null 2>&1; then
      current_prefix="$(npm root -g | sed 's#/lib/node_modules##')"
    else
      current_prefix="/usr/local"
    fi
  fi

  if [ ! -w "${current_prefix}" ]; then
    warn "npm global prefix '${current_prefix}' is not writable. Switching to '$HOME/.npm-global' (no sudo)."
    mkdir -p "$HOME/.npm-global"
    npm config set prefix "$HOME/.npm-global"
    export PATH="$HOME/.npm-global/bin:$PATH"
    # Persist PATH to common shell RCs if not present
    for rc in "$HOME/.bashrc" "$HOME/.zshrc"; do
      if [ -f "$rc" ] && ! grep -q 'npm-global/bin' "$rc"; then
        echo 'export PATH="$HOME/.npm-global/bin:$PATH"' >> "$rc"
      fi
    done
    log "npm prefix set to $(npm config get prefix). Make sure your PATH contains '$HOME/.npm-global/bin'."
  else
    log "npm global prefix '${current_prefix}' is writable."
  fi
}

install_appium_safely() {
  if ! command -v node >/dev/null 2>&1 || ! command -v npm >/dev/null 2>&1; then
    warn "Node/npm not found; skipping Appium setup. Install Node.js and re-run to enable mobile testing."
    return 0
  fi

  ensure_npm_prefix_writable

  if ! command -v appium >/dev/null 2>&1; then
    log "Installing Appium globally (no sudo)"
    if ! npm install -g appium; then
      warn "npm install -g appium failed. Retrying after forcing ~/.npm-global prefix."
      mkdir -p "$HOME/.npm-global"
      npm config set prefix "$HOME/.npm-global"
      export PATH="$HOME/.npm-global/bin:$PATH"
      npm install -g appium
    fi
  else
    log "Appium already installed"
  fi

  # Install Android driver
  if appium driver list --installed 2>/dev/null | grep -qi uiautomator2; then
    log "Appium driver 'uiautomator2' already installed"
  else
    log "Installing Appium driver 'uiautomator2'"
    appium driver install uiautomator2 || {
      warn "Failed to install 'uiautomator2' driver. Ensure Java/Android SDK are available if required."
    }
  fi
}

check_aws_cli() {
  if command -v aws >/dev/null 2>&1; then
    log "AWS CLI present: $(aws --version | head -n1)"
  else
    warn "AWS CLI not found. Install it if you plan to use AWS integrations."
  fi
}

print_next_steps() {
  cat <<'NOTE'

===============================================
✅ Setup complete.

Next steps:
  1) Select your environment (default: dev)
       export ENVIRONMENT=dev

  2) Run tests:
       # Web
       pytest -m "web" --headed -n auto --alluredir=allure-results

       # API
       pytest -m "api" -n auto --alluredir=allure-results

       # Mobile (requires Appium server & emulator/device)
       pytest -m "mobile" --alluredir=allure-results

       # BDD
       pytest -m "bdd" -q --alluredir=allure-results

  3) (Optional) Serve Allure:
       allure serve allure-results

If Appium was installed using ~/.npm-global and you still see 'command not found',
add this to your shell config and restart the terminal:
  export PATH="$HOME/.npm-global/bin:$PATH"
===============================================
NOTE
}

main() {
  pybin=$(check_python)
  create_venv "$pybin"
  install_python_deps
  install_playwright_browsers
  install_appium_safely
  check_aws_cli
  print_next_steps
}

main "$@"
