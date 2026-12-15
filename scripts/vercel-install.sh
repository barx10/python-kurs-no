#!/bin/bash
# Installerer verktøyene bygget trenger i Vercels byggemiljø:
# Python 3.12.1 (låst i pyproject.toml), Poetry, Python-avhengigheter og npm-pakker.
set -eux

export PATH="$HOME/.local/bin:$HOME/.cargo/bin:$PATH"
# Vercels byggemiljø har slått av nedlasting av Python i uv. Tillat den eksplisitte installasjonen under.
export UV_PYTHON_DOWNLOADS=manual

if ! command -v uv >/dev/null; then
  python3 -m pip install --user --quiet uv || curl -LsSf https://astral.sh/uv/install.sh | sh
fi

uv python install 3.12.1

if ! command -v poetry >/dev/null; then
  uv tool install poetry
fi

poetry env use "$(uv python find 3.12.1)"
poetry install --no-interaction

cd frontend
npm ci --no-audit --no-fund
