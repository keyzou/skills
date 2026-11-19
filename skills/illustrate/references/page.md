# Pages

A page is read by someone who never saw the conversation, often later, sometimes forwarded. Every visual has to stand on its own.

## Before writing

Follow the Artifact tool's own rules for a new artifact: `quickstart` first (an explainer is `intent: "other"`), then the design guidance it returns. This file only adds what illustrating needs.

## Structure

- The **first screen** holds the answer as one sentence plus the visual that proves it.
- After that comes **one section per point**: a heading written as a sentence (*Baganator is now optional*, not *Add-ons*), then the visual, then a caption, then 1 to 3 lines of text.
- End with **sources**: links, plus the date each capture was taken.

## Standalone visuals

- Each caption names what to look at and where it comes from: *Doc Effort, tab Opus 4.7, captured 6 Nov 2026*.
- Define every term the first time it appears. Write nothing that refers back to the conversation ("as discussed", "the earlier table").
- Write in the readers' language, which is not always the language of the conversation.

## Images and video on a page

- Publish captures as supporting files through the Artifact tool's `files` map, and reference them by relative path (`<img src="img/addons.png" alt="…">`). Base64 bloats the page, which has a 16 MB cap.
- MP4 plays in a `<video controls muted playsinline>` tag.
- The chart templates in `assets/` use T3 theme variables (`--chart-1`, `--foreground`…), and those do not exist on a page. Map them to the page's own color tokens, defined for light and dark, or draw the chart with `diagram-design`.

## Redact before sharing

A capture shows everything on screen. Before a page leaves the machine, check each image for emails, names, tokens, API keys, internal URLs and other people's data.

- With `shot.mjs`: `--redact CSS` draws an opaque box over each match. It fails, and writes no file, when the selector matches nothing, so a typo cannot leak the secret.
- On any other image, use a solid box: `magick in.png -fill '#1f2937' -draw "rectangle X1,Y1 X2,Y2" out.png`. A light blur can be reversed on short strings like tokens, so use a solid box for secrets.
- Then read the redacted image again.

## Check before publishing

Render the local HTML with `shot.mjs` at phone and desktop width, and read both captures:

```sh
node ~/.agents/skills/illustrate/scripts/shot.mjs file:///abs/page.html phone.png --width 390 --full
node ~/.agents/skills/illustrate/scripts/shot.mjs file:///abs/page.html desk.png --width 1200 --full
```

The page passes when:
- images load (relative paths resolve next to the HTML file);
- nothing overflows at 390 px;
- the text inside every image is still readable in the phone capture;
- the first screen alone gives the answer.

A capture taken at 900 px wide shrinks to under half its size on a phone, and its text becomes unreadable (this happened with the add-ons table). Crop tighter, to the row or the cell that carries the point, or capture a second version at `--width 390` and serve it with `<picture><source media="(max-width: 600px)" srcset="img/x-phone.png">…</picture>`.
