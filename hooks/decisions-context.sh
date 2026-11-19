#!/usr/bin/env bash
# SessionStart hook: puts the current repo's decision log into context at startup, resume, clear and after compaction.
# The whole log is always injected; over BUDGET bytes it adds a nudge to compact it with the `decisions` skill.
BUDGET=16000
cwd=$(jq -r '.cwd // empty' 2>/dev/null)
file=$("$HOME/.agents/bin/decisions-path" "${cwd:-$PWD}") || exit 0
[ -f "$file" ] || exit 0
bytes=$(wc -c < "$file")
echo "Decision log for this repo ($file). Settled entries stand until the user reverses them; provisional ones await their review."
cat "$file"
if [ "$bytes" -gt "$BUDGET" ]; then
  echo
  echo "This log is $((bytes / 1000)) KB, over its $((BUDGET / 1000)) KB budget. In your first reply, tell the user in one line and offer to compact it with the \`decisions\` skill."
fi
