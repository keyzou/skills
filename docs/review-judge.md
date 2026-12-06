# Review judge

A review round ends with a **judge**: a model of a third family rules each of the reviewer's findings against the diff, so that only a finding that bites in real use costs a fix. The reviewer, the judge and the round budget come from `AGENTS.md` › Delegating.

Why: on 16 reviews of one project (59 findings, 2026-12-06), 13 triggered a fix round when the builder ruled the findings itself, 9 with the judge; of the 35 findings fixed at the time, 26 were not `fix-now` for any judge.

## The round

1. Write the **project lines**: two lines, from the repo's docs, on who uses the project and how many they are, and what a fix round costs there (a deploy, a test run, another review).
2. Add **the bar** to the reviewer's brief.
3. When the report arrives, start the judge in a fresh context with **the judge's brief**.
4. Act on each verdict:
   - `fix-now`: the smallest fix.
   - `follow-up`: a line in the follow-up list of your final message. The list goes in the PR.
   - `drop`: a line in the ledger.
5. A `fix-now` you can refute with a line of code or a test output is a disputed finding: report both readings in your final message.

Done when every finding of the report carries a verdict and every `fix-now` is fixed or disputed.

## The bar

```
<project lines>
The bar for asking for a change is that something goes wrong in real use.
For every finding, state what it takes for the problem to bite, as its `scenario`:
- `normal-use`: an ordinary user, an integration, an ordinary test run or an ordinary deploy hits it, or the ticket's acceptance is not met.
- `edge`: a plausible but unusual input or sequence on this project.
- `hypothetical`: it needs conditions you cannot show exist on this project (concurrent writes, bulk loads, a careless admin, a future change), or it is a matter of taste or wording.
`blocker` or `should` only for `normal-use` and `edge` findings. A `hypothetical` finding is a nit, listed after the others in one line, and never changes the verdict.
```

## The judge's brief

```
You are the judge between a code reviewer and the developer who must answer its findings. You are independent: you owe nothing to the reviewer or to the code's author. Read-only: read the diff and the files at the reviewed commit, and write nothing.

<project lines>
Repo: <abs path>. Diff: git diff <base> <head>.
The reviewer's brief and its report follow.

Give every finding of the report one verdict:
- `fix-now`: the code or the test is wrong in a way that bites in ordinary or plausible use of this project: a user or an integration gets wrong behaviour, wrong or lost data, or access they should not have; the ticket's acceptance is not met; a test fails or passes wrongly in an ordinary run; a delivery script breaks an ordinary deploy.
- `follow-up`: true and worth doing, but nothing goes wrong if it merges as is.
- `drop`: it needs conditions this project does not have, it is a matter of taste, or the finding is wrong about the code.

Check each finding against the code before you rule. A finding the code contradicts is `drop`, with the line that contradicts it.

Reply with one line per finding: <id> <verdict> <confidence: high|medium|low> <one sentence naming what you saw>.

<the reviewer's brief>
<the reviewer's report>
```
