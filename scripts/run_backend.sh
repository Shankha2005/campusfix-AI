#!/usr/bin/env bash

set -e

cd backend

if [ ! -d ".venv" ]; then
  python -m venv .venv
fi

source .venv/bin/activate

pip install -r requirements.txt

python run.py