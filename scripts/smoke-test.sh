#!/usr/bin/env bash
# Check every endpoint over localhost, the private IP, and (optionally) a public URL.
# Usage: ./scripts/smoke-test.sh [https://your-ngrok-url]
set -uo pipefail
PORT="${PORT:-5000}"
PUBLIC_URL="${1:-}"

LOCAL_IP="$(ipconfig getifaddr en0 2>/dev/null || ipconfig getifaddr en1 2>/dev/null \
  || hostname -I 2>/dev/null | awk '{print $1}')"

check() { # check <base-url>
  local base="$1" path code
  for path in / /about /health; do
    code="$(curl -s -o /dev/null -w '%{http_code}' --max-time 10 "${base}${path}")"
    printf '  %-8s -> %s\n' "$path" "$code"
  done
}

echo "localhost  (http://localhost:${PORT})"
check "http://localhost:${PORT}"

if [ -n "${LOCAL_IP}" ]; then
  echo "private IP (http://${LOCAL_IP}:${PORT})"
  check "http://${LOCAL_IP}:${PORT}"
fi

if [ -n "${PUBLIC_URL}" ]; then
  echo "public URL (${PUBLIC_URL})"
  check "${PUBLIC_URL%/}"
fi
