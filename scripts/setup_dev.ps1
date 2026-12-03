# scripts/setup_dev.ps1 — Developer environment setup (Windows PowerShell)
# Owner: Member 4 (App, Bot & Integration)
#
# Usage: .\scripts\setup_dev.ps1
#
# What it does:
#   1. Creates a Python 3.11 virtual environment at .venv\
#   2. Installs dev tools: pre-commit, ruff, black, pytest
#   3. Runs pre-commit install to set up git hooks
#   4. Copies .env.example to .env if .env does not already exist

$ErrorActionPreference = "Stop"

$RepoRoot = Split-Path -Parent $PSScriptRoot
Set-Location $RepoRoot

Write-Host "==> Scam Shield dev setup"
Write-Host "    Repo root: $RepoRoot"

# ---------------------------------------------------------------------------
# 1. Create virtual environment
# ---------------------------------------------------------------------------
if (-Not (Test-Path ".venv")) {
    Write-Host "==> Creating .venv with Python 3.11..."
    try {
        py -3.11 -m venv .venv
    } catch {
        python -m venv .venv
    }
} else {
    Write-Host "==> .venv already exists, skipping creation"
}

# Activate
& ".venv\Scripts\Activate.ps1"

# Upgrade pip
pip install --upgrade pip --quiet

# ---------------------------------------------------------------------------
# 2. Install dev tools
# ---------------------------------------------------------------------------
Write-Host "==> Installing dev tools (pre-commit, ruff, black, pytest)..."
pip install --quiet pre-commit ruff black pytest

# ---------------------------------------------------------------------------
# 3. Install pre-commit hooks
# ---------------------------------------------------------------------------
Write-Host "==> Installing pre-commit hooks..."
pre-commit install

# ---------------------------------------------------------------------------
# 4. Copy .env.example -> .env (only if .env does not exist)
# ---------------------------------------------------------------------------
if (-Not (Test-Path ".env")) {
    Write-Host "==> Copying .env.example to .env ..."
    Copy-Item ".env.example" ".env"
    Write-Host "    Done. Edit .env and fill in real values before running docker compose."
} else {
    Write-Host "==> .env already exists, skipping copy"
}

Write-Host ""
Write-Host "==> Setup complete!"
Write-Host "    Activate the venv:  .venv\Scripts\Activate.ps1"
Write-Host "    Start all services: docker compose up --build"
Write-Host "    Run API tests:      cd services\api; pytest"
