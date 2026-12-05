#!/usr/bin/env bash
# Install TER-AI LM Studio presets on macOS or Linux.
# Run from the folder containing the .preset.json files.
set -euo pipefail

SRC_DIR="$(cd "$(dirname "$0")" && pwd)"
DEST_DIR="$HOME/.lmstudio/config-presets"

mkdir -p "$DEST_DIR"

count=0
for f in "$SRC_DIR"/*.preset.json; do
  [ -e "$f" ] || continue
  cp "$f" "$DEST_DIR/"
  echo "Installed $(basename "$f")"
  count=$((count+1))
done

if [ "$count" -eq 0 ]; then
  echo "ERROR: no .preset.json files found in $SRC_DIR" >&2
  exit 1
fi

# Validate JSON syntax when python3 is available.
if command -v python3 >/dev/null 2>&1; then
  for f in "$DEST_DIR"/*.preset.json; do
    python3 -m json.tool "$f" >/dev/null
  done
  echo "JSON validation passed for $count preset(s)."
fi

echo "Done. Reopen LM Studio, then select a preset from the Preset dropdown."
echo "Destination: $DEST_DIR"
