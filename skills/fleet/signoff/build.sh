#!/bin/bash
# build.sh <dir>/<name>.body.html <title>: writes <dir>/<name>.html, a sign-off page.
# Adds the title, fonts, _style.css and _form.js from this folder, and replaces
# the marker lines <!-- answerbox --> and <!-- sendbar --> with the form blocks.
set -euo pipefail
K=$(cd "$(dirname "$0")" && pwd)
body=${1:?usage: build.sh <name>.body.html <title>}; title=${2:?usage: build.sh <name>.body.html <title>}
case $body in *.body.html) ;; *) echo "build.sh: $body is not a .body.html file" >&2; exit 2 ;; esac
out=${body%.body.html}.html
{
  printf '<title>%s</title>\n<meta name="claude:viewport-fit-sides" content="cover">\n' "$title"
  printf '<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>\n'
  printf '<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Instrument+Serif:ital@0;1&family=Inter:wght@400;500;600&family=JetBrains+Mono:wght@400;500;600&display=swap">\n'
  printf '<style>\n'; cat "$K/_style.css"; printf '</style>\n'
  awk -v a="$K/_answerbox.html" -v s="$K/_sendbar.html" '
    /^[[:space:]]*<!-- answerbox -->[[:space:]]*$/ { while ((getline l < a) > 0) print l; close(a); next }
    /^[[:space:]]*<!-- sendbar -->[[:space:]]*$/   { while ((getline l < s) > 0) print l; close(s); next }
    { print }' "$body"
  printf '<script>\n'; cat "$K/_form.js"; printf '</script>\n'
} > "$out"
echo "$out"
