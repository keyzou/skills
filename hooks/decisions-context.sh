#!/usr/bin/env bash
# SessionStart hook: puts the current repo's decision log into context at startup, resume, clear and after compaction.
cwd=$(jq -r '.cwd // empty' 2>/dev/null)
file=$("$HOME/.agents/bin/decisions-path" "${cwd:-$PWD}") || exit 0
[ -f "$file" ] || exit 0
lines=$(wc -l < "$file")
echo "Decision log for this repo ($file). Settled entries stand until the user reverses them; provisional ones await their review."
if [ "$lines" -gt 300 ]; then
  echo "(Showing the last 300 of $lines lines; read the file for older entries.)"
  tail -n 300 "$file"
else
  cat "$file"
fi
