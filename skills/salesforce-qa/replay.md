# Replay: write a scenario's Playwright test

A replay plays one scenario unattended. It is good when it passes on today's app, fails with a message naming the step and the missing on-screen text when the app changes, and films a readable video. Writing or changing a scenario's text and writing its replay go in the same commit: the replay asserts the scenario's exact texts, so its first green run proves the text matches the screen.

## Where

In the replays folder the README names. A repo without one: copy this skill's `template/` there, set `org` in `harness/project.ts`, run `npm install`, then `SMOKE_USER='<recette user full name>' npx playwright test specs/smoke.spec.ts`; green means the harness reaches the org, logs in as that user and back. Then:
- `specs/<scenario-id in lowercase>.spec.ts`, test title `<ID> — <scenario title>`.
- `harness/data-<block>.ts`: create and delete the scenario's test data by Apex. Create refuses when leftovers exist; delete works by Id and is safe to call twice.
- `harness/salesforce.ts` is shared and generic; extend it only with what several specs need.

## Writing

1. Read the scenario and the harness (`harness/salesforce.ts`, `specs/smoke.spec.ts`).
2. Explore each step with `./explore.sh` (login, Login As, `snapshot`, `find`). For each element you will assert, take its locator from `generate-locator <ref>`, or write the role and accessible name the snapshot shows.
3. Write the spec:
   - Data in `beforeAll` / `afterAll`. `afterAll` first undoes the scenario's own writes (a checkbox the step ticks ends unticked), then deletes the data.
   - One `step('<ID> · étape K — <short French text>', …)` per scenario step: the label is the video caption and the report line.
   - Hard `expect` on every expected result the step states, with its exact text. Order checks compare bounding-box `y` (or `x` for columns). Absences: `toHaveCount(0)` after the page has fully loaded.
   - An écart (`SKILL.md` › Écart): assert what the screen shows, add `// ÉCART <cause>: <what the step says> → <what the screen shows>`, and propose the corrected step text in your report; once accepted, it lands in the scenario file in the same commit.
   - A result the scenario marks as informative (⚠): record it with `test.info().annotations.push({ type: 'info', description })`.
   - SOQL prepares a step or adds a check after the screen one.
4. Run it: `npm run typecheck`, then `npx playwright test specs/<file>`. Iterate until green, then run it twice more: three greens in a row, or the flaky wait is fixed. Then run it with the other specs, and check the test data is gone.

## Status per step

Report one status per scenario step, for the human who reads the replay once:

| Status | Meaning |
|---|---|
| asserted | Every expected result of the step is a hard check on screen. |
| écart | The replay asserts what the screen shows; the step's text needs the change you propose. |
| soql-only | No on-screen check was possible; say why. |
| guess | The test checks less than the step says, or you are unsure it checks the step's intent. Say what is missing. |

An `écart` or a `guess` is settled with the human before the replay counts as the scenario's replay: they accept the narrower check, or the scenario text changes, or the replay grows.

## Report

The status table, each écart with its proposed step text, harness changes (one line each), effort (`date -Is` at start and end, test runs until green, final run time per spec), and friction (one line per thing that cost a retry).
