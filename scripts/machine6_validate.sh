#!/bin/bash
# Fixture for machine 6: update the checkout, then run pytest in a persistent venv
# without reinstalling the project package.
set -euo pipefail
ROOT="$(cd "$(dirname "$0")/.." && pwd)"
cd "$ROOT"
if [ ! -x .venv/bin/python ]; then
  echo "machine6_validate: missing .venv" >&2
  exit 2
fi
if [ "${1-}" != "" ]; then
  git checkout -q "$1"
fi
.venv/bin/python -m pytest -q
