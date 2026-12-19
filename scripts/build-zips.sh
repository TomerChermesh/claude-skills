#!/usr/bin/env bash
# Builds one ZIP per skill into dist/: dist/<skill>.zip containing <skill>/SKILL.md (+ any files next to it).
# That is the layout Claude expects when you upload a skill as a ZIP.
set -euo pipefail

ROOT="$(cd "$(dirname "$0")/.." && pwd)"
DIST="$ROOT/dist"
rm -rf "$DIST"
mkdir -p "$DIST"

count=0
for skill_dir in "$ROOT"/plugins/*/skills/*/; do
  skill_dir="${skill_dir%/}"
  [ -f "$skill_dir/SKILL.md" ] || continue
  name="$(basename "$skill_dir")"
  if [ -e "$DIST/$name.zip" ]; then
    echo "Duplicate skill name: $name" >&2
    exit 1
  fi
  (cd "$(dirname "$skill_dir")" && zip -qr -X "$DIST/$name.zip" "$name" -x '*.DS_Store')
  echo "built dist/$name.zip"
  count=$((count + 1))
done

[ "$count" -gt 0 ] || { echo "No skills found" >&2; exit 1; }
