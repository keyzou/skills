# Pass: play a scenario as an agent

You play each step on screen, as the user the scenario names, and write down what the screen shows. A pass judges the app; it never fixes metadata, code or scripts.

## Before the first step

- The scenario's prerequisites, as its file states them (a recette user active, data created by its script). A prerequisite you may not take stops the pass at step one, BLOQUÉ.
- The org stamp, quoted in the report.
- A pass holds at most 8 scenarios. A longer list is split into passes run one after another.

## Each step

1. Check who you are (the Login As banner, or its absence for the admin).
2. Play the step as written. A step that needs a record from an earlier step: replay that step first, unreported.
3. Take one screenshot of the expected result: `<scenario-id>-e<step>.png`.
4. Give the step one status:

| Status | When |
|---|---|
| OK | The screen shows every expected result. |
| KO | The app does something else than the step expects. Evidence first: the whole page or form text (field errors under fields included; a toast alone is not the message) and a screenshot. Dates are typed in the localized format and read back after save. |
| ÉCART | An écart (`SKILL.md` › Écart), with its cause. |
| BLOQUÉ | A prerequisite or an access is missing (name it and quote the message). |
| NON EXÉCUTÉ | Not played; say why. |

## Filming

When the task asks for video: one recording per scenario, started after login (`video-start --size=1280x800 <file>.webm`; without `--size` it shrinks to fit 800×800), a chapter per step (`video-chapter "<ID> · étape K — <short French text>"`), about 2 s on each expected result, `video-stop`. Convert to H.264 MP4: `ffmpeg -i in.webm -c:v libx264 -pix_fmt yuv420p -movflags +faststart out.mp4`. Recordings follow every tab; a user switch stays in the same tab.

## Report

One table per scenario: step | expected (short) | observed (exact on-screen texts, record numbers) | status | screenshot. Then: data created and its cleanup (control query and count), each KO with its evidence, each ÉCART with its cause, what you could not check, `date -Is` at start and end.

The pass runs in one turn up to its final message. Its first line is `done | blocked | needs-decision`; `blocked` names the blocker.
