# Review judge

Read this before a review's first round. A review runs `sol-loop` with three things replaced: the reviewer's brief carries **the bar**, a **judge** rules the findings, and the **budget** sets the rounds and the end. The reviewer and the judge come from `AGENTS.md` › Delegating.

The judge is a model other than the builder's and the reviewer's, of a third family whenever one is available, that rules each finding against the diff, so that only a finding that bites in real use costs a fix.

Why: on 16 reviews of one project (59 findings, 2026-12-06), 13 triggered a fix round when the builder ruled the findings itself, 9 with the judge; rounds 3 and later found one defect in original code in 75 reports.

## Budget

A review gets two rounds, and a third only to check the fix of a `fix-now` defect a user would see. It ends on the first of:

- the reviewer approves with no `blocker` or `should`;
- the judge rules no finding of a round `fix-now`;
- the rounds are spent and every `fix-now` finding is fixed or overruled.

This replaces `sol-loop`'s Budget and its rules for the next round and for stopping. The end of a review is yours to call from these three lines.

## The round

1. Write the **project lines**: two lines, from the repo's docs, on who uses the project and how many they are, and what a fix round costs there (a deploy, a test run, another review).
2. Add **the bar** to the reviewer's brief.
3. When the report asks for changes, or holds a `blocker` or a `should`, start the judge in a fresh context with **the judge's brief**. A report of nits needs no judge.
4. Write each verdict in the ledger with the judge's reason, and act on it:
   - `fix-now`: the smallest fix.
   - `follow-up`: a line in the follow-up list of your final message. The list goes in the PR.
   - `drop`: the ledger line is all.
5. A `fix-now` you can refute with a line of code or a test output is **overruled**: the evidence goes in the ledger and in your final message.
6. When the judge's model is unavailable, rule the findings yourself as `sol-loop` says, within the same budget.

Done when every finding of the report carries a verdict in the ledger and every `fix-now` is fixed or overruled.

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
You are the judge between a code reviewer and the developer who must answer its findings. You are independent: you owe nothing to the reviewer or to the code's author. Read-only: read the diff and the code around it, and write nothing.

<project lines>
Repo: <abs path>. Diff: <the diff command of the reviewer's brief>.
The reviewer's brief and its report follow.

Give every finding of the report one verdict:
- `fix-now`: the code or the test is wrong in a way that bites in ordinary or plausible use of this project: a user or an integration gets wrong behaviour, wrong or lost data, or access they should not have; the ticket's acceptance is not met; a test fails or passes wrongly in an ordinary run; a delivery script breaks an ordinary deploy.
- `follow-up`: true and worth doing, but nothing goes wrong if it merges as is.
- `drop`: it needs conditions this project does not have, it is a matter of taste, or the finding is wrong about the code.

Check each finding against the code before you rule. A finding the code contradicts is `drop`, with the line that contradicts it.

Reply with one line per finding: <id> <verdict> <one sentence naming what you saw>.

<the reviewer's brief>
<the reviewer's report>
```
