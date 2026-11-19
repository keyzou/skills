#!/usr/bin/env bash
# Screenshot a brief in light and dark, at desktop and phone width, cut into slices short enough to read.
#
# Usage: shoot.sh page.html OUT_DIR
# Writes OUT_DIR/{light,dark}-{desktop,phone}-NN.png and prints each path.
set -euo pipefail

page=$(realpath "$1")
out=$2
mkdir -p "$out"
max=16000   # tallest page chromium renders in one shot
slice=1600

for mode in light dark; do
  flags=()
  [[ $mode == dark ]] && flags=(--force-dark-mode)
  for size in desktop:1280 phone:390; do
    name=${size%%:*} width=${size##*:}
    full="$out/$mode-$name-full.png"
    chromium --headless=new --disable-gpu --hide-scrollbars --virtual-time-budget=4000 \
      --window-size="$width,$max" "${flags[@]}" --screenshot="$full" "file://$page" 2>/dev/null
    # The page ends where the content's bounding box ends; below it is empty background.
    box=$(magick "$full" -trim -format '%@' info:)   # WxH+X+Y
    h=${box#*x} h=${h%%+*} y=${box##*+}
    bottom=$((h + y + 40))
    ((bottom >= max)) && echo "warning: $mode-$name is cut at ${max}px" >&2
    magick "$full" -crop "${width}x${bottom}+0+0" +repage -crop "${width}x${slice}" +repage \
      "$out/$mode-$name-%02d.png"
    rm "$full"
  done
done
ls "$out"/*.png
