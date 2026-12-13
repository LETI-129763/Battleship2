#!/usr/bin/env bash
set -euo pipefail
base_url="${1:-http://127.0.0.1:18080}"
output="${2:-/tmp/battleship-registration.json}"
curl --fail --silent --show-error \
  --retry 15 --retry-delay 2 --retry-all-errors --retry-max-time 60 --max-time 10 \
  -H 'Content-Type: application/json' \
  -d '{"playerName":"LETI-129360","callbackUrl":"http://localhost:9999/callback"}' \
  --output "$output" "$base_url/register"
python3 - "$output" <<'PYTHON'
import json, sys
with open(sys.argv[1]) as f:
    response = json.load(f)
assert response["status"] == "REGISTERED" and response["gameId"], response
print(json.dumps(response, ensure_ascii=False))
PYTHON
