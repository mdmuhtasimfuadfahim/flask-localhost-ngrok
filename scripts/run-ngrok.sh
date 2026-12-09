#!/usr/bin/env bash
# Open an ngrok tunnel to the local Flask app.
# Requires: ngrok installed and `ngrok config add-authtoken <YOUR_TOKEN>` done once.
set -euo pipefail
PORT="${PORT:-5000}"

if ! command -v ngrok >/dev/null 2>&1; then
  echo "ngrok is not installed. Install it first (see README)." >&2
  exit 1
fi

echo "Opening tunnel to http://localhost:${PORT}"
exec ngrok http "${PORT}"
