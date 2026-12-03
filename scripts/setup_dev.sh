#!/usr/bin/env bash
# scripts/setup_dev.sh — Developer environment setup (Linux / macOS)
# Owner: Member 4 (App, Bot & Integration)
#
# Usage: bash scripts/setup_dev.sh
#
# What it does:
#   1. Creates a Python 3.11 virtual environment at .venv/
#   2. Installs dev tools: pre-commit, ruff, black, pytest
#   3. Runs pre-commit install to set up git hooks
#   4. Copies .env.example to .env if .env does not already exist

set -euo pipefail

REPO_ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$REPO_ROOT"

echo "==> Scam Shield dev setup"
echo "    Repo root: $REPO_ROOT"

# ---------------------------------------------------------------------------
# 1. Create virtual environment
# ---------------------------------------------------------------------------
if [ ! -d ".venv" ]; then
    echo "==> Creating .venv with Python 3.11..."
    python3.11 -m venv .venv || python3 -m venv .venv
else
    echo "==> .venv already exists, skipping creation"
fi

# Activate
# shellcheck disable=SC1091
source .venv/bin/activate

# Upgrade pip silently
pip install --upgrade pip --quiet

# ---------------------------------------------------------------------------
# 2. Install dev tools
# ---------------------------------------------------------------------------
echo "==> Installing dev tools (pre-commit, ruff, black, pytest)..."
pip install --quiet pre-commit ruff black pytest

# ---------------------------------------------------------------------------
# 3. Install pre-commit hooks
# ---------------------------------------------------------------------------
echo "==> Installing pre-commit hooks..."
pre-commit install

# ---------------------------------------------------------------------------
# 4. Copy .env.example → .env (only if .env does not exist)
# ---------------------------------------------------------------------------
if [ ! -f ".env" ]; then
    echo "==> Copying .env.example to .env ..."
    cp .env.example .env
    echo "    Done. Edit .env and fill in real values before running docker compose."
else
    echo "==> .env already exists, skipping copy"
fi

echo ""
echo "==> Setup complete!"
echo "    Activate the venv:  source .venv/bin/activate"
echo "    Start all services: docker compose up --build"
echo "    Run API tests:      cd services/api && pytest"
