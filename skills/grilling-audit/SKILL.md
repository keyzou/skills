---
name: grilling-audit
description: Measure what the user does with interview questions (accept, change, discuss, skip), per interview format and per number of sessions running at once.
disable-model-invocation: true
---

# Grilling audit

Two interview skills ask the user numbered questions: `grilling` (each question worded so "yes" accepts the recommendation) and `crux` (each question asks for what only the user knows). Both leave the same markers in the session transcripts. This audit reads those transcripts and reports, per **format**, what became of each question.

Two files in `~/.local/state/agents/grilling-audit/` carry the audit from one run to the next: `labels.jsonl`, so a round is read once, and `rounds.jsonl`, each round's counts. Claude Code deletes a transcript about 30 days after its last message; a round extracted before that stays in every later report, and one never extracted is lost.

## 1. Extract

```bash
python3 -I <skill dir>/scripts/extract.py --out <scratchpad>/grilling-audit --labels ~/.local/state/agents/grilling-audit/labels.jsonl --rounds ~/.local/state/agents/grilling-audit/rounds.jsonl
```

It covers both Claude configs (`~/.claude`, `~/.claude-jbp`); `--since YYYY-MM-DD` narrows the period. Rounds answered by one short blanket reply, or by nothing, are labelled by the script. The rest land in `chunk<N>.md`. Done when it prints how many rounds are left to read. Read them in this run: a round whose transcript goes before a reader labels it leaves the report.

## 2. Read

Dispatch one reader per chunk, all in one message, on the *Routine* tier. Each reader's brief is [`reader-brief.md`](reader-brief.md) with `{CHUNK}` replaced by the chunk's absolute path and `{OUT}` by `<out>/results<N>.json`. Done when every chunk has its results file. With nothing left to read, skip to step 4.

## 3. Check the readers

Pick eight rounds across the chunks. For each, read the user's reply in `windows.json` and compare it with the rows. Done when you can state how many of the rows you checked you would have labelled differently; fix those rows in the results file.

## 4. Aggregate

```bash
python3 -I <skill dir>/scripts/aggregate.py --out <scratchpad>/grilling-audit --labels ~/.local/state/agents/grilling-audit/labels.jsonl --save
```

## 5. Report

Lead with the formats side by side, each number with its count:

- **not addressed**: questions the reply skipped. Lower is better.
- **discussed**: questions the user said something of substance about. Higher is better.
- **accepted among decided**: read it with the two above. A high share with little discussion is the rubber stamp; a low share can also mean worse recommendations.

Compare formats inside the same row of "other sessions where the user wrote within 30 min". Parallel sessions moved acceptance more than anything else in the baseline (62% with one other session or none, 92% with three or more), so a format that happened to run on quiet days looks better than it is.

Call a gap between formats real only when each side has about 300 decided questions; below that, give the counts and say it is too early. The report holds counts only, never transcript text: the two configs feed one table.

## What this does not measure

- **Decisions undone later.** Whether an accepted answer or a take was reversed during implementation is the cost that matters most, and nothing here sees it.
- **Thought.** A short "ok" after real thinking and a tired "ok" get the same label.
- **Reader error.** The baseline's readers flagged 39 of 440 labels as unsure, which moves the share of changed answers between 5% and 9%.
