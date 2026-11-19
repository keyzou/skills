---
name: correction-audit
description: Mine the messages the user typed to agents over recent weeks for repeated corrections and manual toil, and propose a deterministic check for each.
disable-model-invocation: true
---

# Correction audit

Each time the user corrects an agent by hand, they are acting as the **oracle** (finding the bug by using the thing) or the **rule repeater** (typing the same instruction again). Find those moments across many sessions, and move each up the **check pyramid**, cheapest rung first:

1. **Code**: an API or architecture that makes the wrong move impossible.
2. **Static check**: a lint rule, type, hook, test or script that fails on it.
3. **Verification**: a check the agent runs on its own output (the running app, the data, a screenshot).
4. **Prose**: a rule in `AGENTS.md` or a skill.
5. **Human**: the user notices.

A prose rule that already exists and still gets corrected is the strongest evidence that it needs to move to a check.

## 1. Extract

Pick the **root** and the **start date**:

- Root `~/.claude` by default. JBP work lives in `~/.claude-jbp`; audit it as its own run with its own report, since personal and JBP work stay out of each other's documents.
- The start date is the `date` of the last line for that root in `~/.local/state/agents/correction-audit-log.jsonl`. With no such line, go 30 days back, unless the user names a date.

```bash
python3 -I <skill dir>/scripts/extract.py --root <root> --since <date> --out <scratchpad>/correction-audit
```

The script prints the openings seen more than twice and every long one-off message. Sort out what an agent, scheduler or T3 wrote (briefs, heartbeats, handoffs) from what the user typed:

- An opening that **recurs** and names no client or project goes in `automated-prefixes.txt`.
- A **one-off** goes in `<out>/drop.txt` as `<timestamp> <session>`, exactly as printed. Rerun with `--drop-file <out>/drop.txt`.

Done when both printed lists hold only things the user typed.

## 2. Read

Dispatch one general-purpose reader per `chunk<N>.md`, all in one message, on the *Routine* tier. Each reader's brief is [`reader-brief.md`](reader-brief.md) with `{CHUNK}` replaced by the chunk's absolute path. Done when every chunk has a report.

## 3. Check against live state

Merge the reports into **candidates**: one per distinct correction or toil, with counts summed across chunks and the best two or three quotes kept.

For each candidate you might propose:

- **Confirm the evidence.** Find its quotes in `messages.md`. Readers sometimes take an agent's brief for the user's words.
- **Find what exists.** `projects.tsv` maps each project folder to its working directory; a worktree folder belongs to the repo it was cut from. Look at:
  - hooks: both configs' `settings.json`, the repo's `.claude/settings.json`, its git hooks, its plugins' hooks;
  - rules: `~/.agents/AGENTS.md` and `~/.agents/AGENTS.local.md`, the skills, the repo's `CLAUDE.md` / `AGENTS.md`;
  - the repo itself: its tests, its lint config, and `git log origin/main` since the first occurrence. A bug the user reported may already have a regression test.
- **Score earlier adopted checks.** Take the checks in the log's `adopted` lists, plus any check `git log` shows was added in response to a correction. Compare how often the correction came up before and after. If it didn't fall, the check failed: say so. With no log, say there is nothing to score yet.

Done when every candidate has a status, named with the file, test or commit that shows it:

- *handled*: something fails or blocks on the next occurrence.
- *partly handled*: a fix or a rule exists, but nothing would fail on the next occurrence. This covers one bug fixed while the class of bug stays open, and a rule that exists only as prose.
- *open*: nothing exists.

## 4. Propose

For each open or partly handled candidate, propose the lowest pyramid rung that would catch it. Each proposal gives:

- one concrete scenario (date, project, what the user typed, what went wrong);
- the count;
- the check, and where it would live;
- what the next audit should see if it works (the correction count falls).

Rank by count times the **cost** of one occurrence:

- *high*: the user hunted a bug or redid work.
- *medium*: a round trip of explaining.
- *low*: a one-word reply.

When a check depends on something you could not verify (an API a client exposes, a hook event), say so and size the spike that would settle it.

## 5. Hand back

- In chat, on one screen:
  - the verdict;
  - the top five proposals;
  - what is working: the handled candidates and the readers' *Working* sections;
  - the limits of the evidence: messages read, the readers' tier, roots and sources left out.
- The full candidate list with quotes goes on a review page.
- Build a proposal only once the user approves it.
- Then append `{"date":"YYYY-MM-DD","root":"<root>","since":"<date>","messages":<messages kept>,"adopted":[{"id":"…","check":"…","status":"adopted|provisional|rejected"}]}` to `~/.local/state/agents/correction-audit-log.jsonl`.
