#!/usr/bin/env bash
set -u

BASE_URL="http://127.0.0.1:1234/v1"
MODEL="${1:-}"

echo "Checking $BASE_URL/models"
curl -s "$BASE_URL/models"
echo

if [ -z "$MODEL" ]; then
  echo "No model ID supplied. List output above, then rerun with the loaded model ID:"
  echo "  bash test-endpoint.sh <model-id>"
  exit 0
fi

echo "Sending test completion for model: $MODEL"
curl -s "$BASE_URL/chat/completions" \
  -H "Content-Type: application/json" \
  -d "{\"model\": \"$MODEL\", \"messages\": [{\"role\": \"user\", \"content\": \"Say ok\"}], \"max_tokens\": 16}"
echo
