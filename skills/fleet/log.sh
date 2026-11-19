#!/usr/bin/env bash
# Append one line to a fleet log, stamped with the real UTC time.
# Usage: log.sh <file> <text...>
set -euo pipefail
[ $# -ge 2 ] || { echo "usage: log.sh <file> <text...>" >&2; exit 2; }
file=$1; shift
printf -- '- %s %s\n' "$(date -u +%Y-%m-%dT%H:%MZ)" "$*" >> "$file"
