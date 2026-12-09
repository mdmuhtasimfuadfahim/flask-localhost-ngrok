#!/usr/bin/env bash
# Start the Flask app on port 5000, reachable on localhost, private IP and ngrok.
set -euo pipefail
cd "$(dirname "$0")/.."

if [ ! -d .venv ]; then
  python3 -m venv .venv
  ./.venv/bin/pip install --upgrade pip
  ./.venv/bin/pip install -r app/requirements.txt
fi

export PORT="${PORT:-5000}"
echo "Starting app on http://localhost:${PORT}"
exec ./.venv/bin/python app/app.py
