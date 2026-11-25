# Triage: a replay went red

A red replay means the app and the scenario disagree, or the replay itself is wrong. Triage names which, then either reports a KO or repairs.

## Read the failure

1. The reporter's message names the step (`<ID> · étape K`), the locator and the expected text. Often enough on its own.
2. Otherwise: the trace (`npx playwright show-trace results/artifacts/<test>/trace.zip`), the failure screenshot and the video in the same folder.
3. Before judging, look at the step live with `./explore.sh` when the trace leaves doubt.

## Classify

| Cause | How you know | What follows |
|---|---|---|
| The app is wrong | The screen breaks what the scenario promises, and no ticket, spec or commit changed that promise. | KO. The replay stays as it is. Report the step, the evidence (page text, screenshot) and the commit deployed (sandbox stamp). |
| The app changed on purpose | A ticket, spec or merged commit changed the behaviour or the label. Quote it. | Repair: the scenario text and the replay change in the same commit, and the replay keeps every check, expecting the new text or placement. |
| The replay is wrong | A timing, a hidden duplicate, a lazy list read too early; the screen matches the scenario. | Fix the replay; three greens in a row. |
| The org or data | Leftover test data, a deploy during the run (stamp changed), a missing user. | Clean up or restore, rerun once. |

An intended change you cannot trace to a ticket, spec or commit is a KO for the human to judge.

## Repair

A repair changes what a check expects and keeps the check. Run the repaired replay three times, and the whole suite once. Report: the cause row, the reference that justifies it, files and lines changed, runs until green.
