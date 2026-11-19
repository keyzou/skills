# Examples

Three real answers from November 2026, redone with this skill. Each one lists the original's shape, the points, the route each point took, and what the look step caught. The assets are in `assets/`.

## 1. "Why is the dev box's fan loud?" (system diagnosis)

**Original:** a 9-row table of sensor readings, then a second before/after table. From one reading taken during a test burst, it concluded that the machine "heats more than before". The next turn had to correct that conclusion.

| Point | Route | Result |
|---|---|---|
| The 88 °C reading was an 18-second spike, not the new normal | Numbers over time, with an event (the profile switch) | `assets/chart-sparse-readings.html`: three dots, a dashed line at the switch |
| What was burning CPU | What a system reported | A `ps` excerpt with the 4 `node` lines and the `postgres` line, the top one marked `◀` (routed only: the original readings were not kept) |
| The profile change persists after reboot | One fact | One sentence citing `state.ini: Profile=balanced` |

**The look step caught:** the first chart draft joined the three readings with a line. That line drew a gradual rise from 03:38 to 03:41 that nobody measured. Fixed with dots only, now a rule in [charts.md](charts.md). Charted, the single hot reading sits between two cool ones, so the wrong conclusion is hard to draw.

## 2. "Is max effort worth it?" (research summary)

**Original:** four sections of prose with benchmark numbers inline (59.6 / 59.6, 55.1 / 52.0, 93.3 / 92.5 / 91.7) and a ±2.6 caveat in a later paragraph.

| Point | Route | Result |
|---|---|---|
| Anthropic's own doc says `max` rarely pays and can overthink | A source when the exact wording matters | `assets/doc.png`: the doc passage, boxed, captioned *Doc Effort, onglet Opus 4.7* |
| The xhigh → max gaps are inside the noise | Numbers with known uncertainty | `assets/chart-errorbars.html`: dots with ±2.6 bands that overlap |
| The studies of degradation, and their limits | Options compared on criteria | Table: study · what it measured · result · limit (routed only, not rendered) |

**The look step caught:** the passage sits in a non-default tab, so the first capture matched a hidden element and timed out. `shot.mjs` now reports "none visible, open it with --click". Then the crop lost which tab it came from, and the caption now carries it. The noise bands were invisible in dark mode at 0.14 opacity and were raised to 0.3.

## 3. "What changed in the guide's add-ons annex?" (UI change)

**Original:** a list of changed files (`guide/GUIDE.md`, `kb/addons-reglages.md`…) and a sentence saying Baganator is now optional.

| Point | Route | Result |
|---|---|---|
| Baganator is now marked optional in the table | How a UI looks | `assets/addons-table.png`: the annex table, Baganator row boxed |
| Which files changed | One fact | One line, since the reader cares about the guide, not the files |

**The look step caught:** a full-section capture showed the guide's sticky toolbar pasted over the middle of the page, so `shot.mjs` now unpins sticky and fixed bars. The first box, drawn as a CSS outline on a `<tr>`, rendered as two horizontal lines, so marks are now overlay boxes.

## What the three have in common

Each original spent prose on something the reader could have *seen*: a reading over time, a quoted passage, a table row. In every case the look step found a defect that would have shipped otherwise. Skipping it is how a screenshot ends up worse than text.
