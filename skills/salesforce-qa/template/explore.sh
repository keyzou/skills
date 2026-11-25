#!/usr/bin/env bash
# playwright-cli, driving the same Chromium as the replays (headless, 1280x800).
# Usage: ./explore.sh [-s=<session>] <command> [args]  (see ./explore.sh --help)
#        ./explore.sh [-s=<session>] login   opens the browser on a fresh admin session (sf CLI user)
set -euo pipefail
here=$(cd "$(dirname "$0")" && pwd)
cfg=$here/.playwright-cli/config.json
if [ ! -f "$cfg" ]; then
  mkdir -p "$(dirname "$cfg")"
  exe=$(cd "$here" && node -e "console.log(require('@playwright/test').chromium.executablePath())")
  printf '{"browser":{"browserName":"chromium","launchOptions":{"headless":true,"executablePath":"%s"},"contextOptions":{"viewport":{"width":1280,"height":800}}}}\n' "$exe" > "$cfg"
fi
args=()
if [ "${*: -1}" = login ]; then
  # The frontdoor URL carries a one-time session token: fetch it here and mask it in the output.
  org=${SF_ORG:-$(sed -nE "s/^ *org: '([^']+)'.*/\1/p" "$here/harness/project.ts")}
  url=$(sf org open -o "$org" --url-only --json 2>/dev/null | node -e "let d='';process.stdin.on('data',c=>d+=c).on('end',()=>{const j=JSON.parse(d.slice(d.search(/^\{/m)));if(j.status)process.exit(1);console.log(j.result.url)})")
  set -- "${@:1:$#-1}" open "$url"
  "$0" "$@" 2>&1 | sed -E 's/(otp|sid)=[^&"'"'"' )]*/\1=<masked>/g'
  exit "${PIPESTATUS[0]}"
fi
for a in "$@"; do
  args+=("$a")
  # The config is read when the browser starts, and only after the command name.
  [ "$a" = open ] && args+=(--config "$cfg")
done
exec "$here/node_modules/.bin/playwright-cli" "${args[@]}"
