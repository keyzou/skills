# Screenshots

A screenshot is evidence. It shows one element in one state, cropped tight, with the part that matters boxed. A full-page capture makes the reader hunt for the point, so crop to the element.

Save every capture in the scratchpad directory, then read the PNG before you send it (SKILL.md step 4).

## Which tool

| What you capture | Tool |
|---|---|
| A public URL, a local HTML file, a dev server | `scripts/shot.mjs` (below) |
| A page that needs the user's login (claude.ai artifacts, dashboards) | T3 preview tab: `preview_open` the URL, then `preview_snapshot` with `save=true` returns `screenshotPath`. Crop it with ImageMagick. |
| A phone or emulator | `device_screenshot`, or `mcp__rea__capture_adb_screen` for an Android device over adb |
| A native desktop window | `grim -g "X,Y WxH" out.png`, with geometry from `hyprctl clients -j` (`.at`, `.size`). Always wrap it in `timeout 10`: grim hangs when the screen is off, which is the usual case here because the laptop runs with its lid closed and the user connects remotely. On timeout, capture the app another way (its web UI, its text output) or ask the user for a screenshot. |
| A photo, a map, a figure from a paper | Download the original from its source and credit it in the caption. |

Terminal output stays text: a fenced block is sharper than a picture of text and can be searched (see [evidence.md](evidence.md)).

## `scripts/shot.mjs`

Playwright drives the system Chromium (`/usr/bin/chromium`, override with `SHOT_CHROMIUM`). It captures at 2× density.

```sh
node ~/.agents/skills/illustrate/scripts/shot.mjs <url> <out.png> \
  [--el CSS] [--mark CSS]... [--click CSS]... [--width 1200] [--height 800] \
  [--pad 24] [--dark] [--full] [--wait ms]
```

- `--el` crops to the first *visible* element that matches, plus `--pad` px around it. It exits with an error when every match is hidden.
- `--mark` draws a red box over each match (repeatable). It is an overlay, so table rows and clipped parents box correctly.
- `--click` clicks a visible element before capture (repeatable, runs in order). Use it to open the right tab, accordion or menu.
- `--redact` covers each match with an opaque box (repeatable). It fails, and writes no file, when a selector matches nothing. Use it on anything that leaves the machine (see [page.md](page.md)).
- With `--el` or `--full`, sticky and fixed bars are unpinned first. Otherwise they repeat over the stitched capture.
- Selectors are Playwright selectors: CSS plus `:has-text("…")`, `:text-is("…")` and `:visible`. Target by visible text when there is no stable id: `--el 'li:has-text("overthinking")'`.
- `--width` changes the layout. Pick the width the reader actually uses: 1200 for a desktop page, 390 for a phone.

Quoting a source passage. The passage sits in a non-default tab, so open the tab first, then crop and mark:

```sh
node shot.mjs https://platform.claude.com/docs/en/build-with-claude/effort doc.png \
  --click '[role=tab]:text-is("Claude Opus 4.7")' \
  --el '[role=tabpanel]:not([hidden]) ul:has-text("overthinking")' \
  --mark 'li:visible:has-text("overthinking")' --pad 16 --width 1000
```

A crop can lose the context that makes the passage meaningful, such as which tab or which version. Put that context in the caption: *Doc Effort, tab Opus 4.7*.

## ImageMagick, for images you did not capture with shot.mjs

```sh
# crop, then box a region (coordinates in the cropped image)
magick in.png -crop 800x300+0+40 +repage \
  -fill none -stroke '#e5484d' -strokewidth 4 -draw "roundrectangle 10,40 700,200 8,8" out.png

# labelled before/after, side by side
magick \( before.png -gravity north -background '#f4f4f5' -splice 0x40 -pointsize 22 -annotate +0+8 'Before' \) \
       \( after.png  -gravity north -background '#f4f4f5' -splice 0x40 -pointsize 22 -annotate +0+8 'After' \) \
       +append +repage pair.png
```

For a before/after, capture both sides with the same `--width` and the same `--el`, so that only the change differs. Stack the two vertically (`-append`) when each side is wider than 700 px. Side by side, they become illegible at chat width.
