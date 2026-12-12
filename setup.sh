#!/usr/bin/env bash

set -e

mkdir -p app
python3 -m venv .venv
.venv/bin/pip install --upgrade pip
.venv/bin/pip install fastapi==0.115.6 uvicorn==0.34.0

echo "Setup complete. Activate with: source .venv/bin/activate."

