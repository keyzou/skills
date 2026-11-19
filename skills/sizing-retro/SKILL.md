---
name: sizing-retro
description: Retrospective on how models and efforts were sized across recent threads; proposes changes to the Delegating rules from repeated patterns and tests them.
disable-model-invocation: true
---

# Sizing retro

Learn from many threads how well models and efforts were matched to tasks, and improve the rules that pick them. A single thread is an **anecdote**; a proposal rests on a **pattern**, and a lower tier is trusted only after an **experiment** shows it works.

## 1. Gather

- The **sizing log**: `~/.local/state/agents/sizing-log.jsonl`, one line per `verdict` run. Drop every line a later line `supersedes`. Take the lines since the last `"type":"retro"` line for new evidence, and all lines for the scores.
- The **run table**: `~/.agents/bin/t3-runs since <date>` (default 14 days back) gives every run's model, effort, status, duration and relation (`top`, `subagent`, `fork`, `side`). Delegations (`subagent`) are where the rules apply; `top` threads are the user's own pick, so report them apart.
- The **rules**: the *Delegating* section of `~/.config/agents/AGENTS.md`, the single source of truth for tiers, and the `adopted` lists of earlier retro lines. Delegating skills (`council`, `sol-loop`, …) defer to the rules; read one only when a finding concerns its procedure.

Done: the live log lines, the run counts per relation, model and effort, and the rules currently adopted.

## 2. Score

For each `kind` × tier (model and effort) with log lines, count `under`, `right` and `over`, and the mean `rounds`. `rounds` and `worst_finding` come from the review, not the judge: when they disagree with `fit`, trust them. A tier is **sufficient** for a kind when under-sized lines are at most one in five; it is a **candidate for a lower tier** when three or more lines are `over` and none of that kind failed at the lower tier.

Also report:

- **Rule drift**: delegations whose tier differs from what the rules give for their kind. Classify each from its brief (the first message, via `t3_thread_read`); past 20 in a tier, classify the 20 most recent and say it is a sample.
- **Judge agreement**: from `panel` votes and from threads judged twice (lines that do not supersede each other), the share that agree on `fit`, overall and per panelist; leave out votes marked `reviewer`. Below 70 %, weigh `rounds` over `fit` in every score. On `[exp]` threads the outcome is known, so also report how often each panelist called it right.
- **Blind spots**: share of runs with unknown effort; kinds never run at a lower tier, so their sufficiency is untested.
- **Adopted rules**: for each rule an earlier retro adopted, the under-sized share of its kind before and after. A rise is a finding: propose reverting it.

Done: a score table per kind and tier, with the thread ids behind each count.

## 3. Propose

Each proposal is one change to the *Delegating* section (or, for a procedure, to one named skill), with:

- the score behind it, citing thread ids, and the strongest counter-example, or "none found in <period>";
- for a lower tier, an **experiment** instead of a direct switch: a provisional rule that one delegation in four of that kind runs at the lower tier with `[exp]` in its title, plus one past brief of that kind, ready to re-run at the lower tier and judge on the same checks;
- for a higher tier: the direct change only when that tier already has log lines showing it sufficient for this kind; otherwise an experiment as above, at the higher tier (the next five delegations of that kind, `[exp]`), since which lever helps (effort or model) is still a guess.

A pattern below the thresholds is reported as *watching*, with its counts.

## 4. Hand back

Present the proposals in order of rounds saved or tier lowered. More than a handful go on a review page. Edit `AGENTS.md` or a skill only after the user approves that proposal, loading `writing-for-agents` first; run a re-run experiment only after the user approves its cost. Then append `{"type":"retro","date":"YYYY-MM-DD","adopted":[{"id":"…","rule":"…","status":"provisional|adopted|reverted"}]}` to the sizing log, and commit `~/.agents`.
