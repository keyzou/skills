---
name: decisions
description: Compact a repo's decision log so it holds only what is in force, moving superseded, spent and spec-recorded entries to its archive after the user approves them on a review page. Use when the session-start log says it is over budget, or when asked to clean up, compact or prune decisions.
---

# Decisions

The decision log is injected into every session of its repo, so each line costs on every start, resume and compaction. A compacted log reads as the **current rules of the repo**: every entry is *in force*, none contradicts another, and whatever a spec already says is a pointer to that spec. The archive keeps every original entry **verbatim**, so compaction moves text and never loses it.

- Log: `~/.agents/bin/decisions-path` run inside the repo.
- Archive: `~/.agents/bin/decisions-path --archive`. Never injected; searched when history matters.
- Budget: `BUDGET` in `~/.agents/hooks/decisions-context.sh`.

## Terms

- **Entry**: a line starting `- `, with the indented lines under it. Two entries glued on one line count as two.
- **Clause**: one decision inside an entry. Each clause is *superseded* (a later entry, or a later spec, replaces it), *spent* (a one-time action already carried out that constrains nothing ahead: a branch merged, a bug fixed, a run stopped), *stated* (a spec says it), or *in force* and unstated.
- **Spec**: the document the repo treats as the source for one feature or rule: a spec file together with its feature README, an ADR, `GLOSSARY.md`, a tracker issue with its sub-issues. Read it as it stands on the default branch after a fetch (`git show origin/<default>:<path>`, `gh issue view`), never from a stale checkout. A document only on an unmerged branch, or in a tracker you have no tool for, is no spec.
- **States**: a quote from the spec says the decision and its scope. The reason, who decided, and identifiers that exist in code on the default branch need not be in the spec.
- **Provisional**: marked provisional in any language or bracket style ("provisoire", `[provisional]`, "*Provisional (agent)*").

## 1. Sort every entry

Read the whole log, judge each entry clause by clause, then give it the **first** action that fits, with its evidence.

| Action | When | Evidence |
|---|---|---|
| **archive** | Every clause is superseded or spent. A spec newer than the entry that says otherwise supersedes it. | The superseding entry or spec (date + quote), or what shows it is spent (commit, merged PR, closed issue). |
| **point** | Every clause left in force is stated. | The spec and section, with a quote for each stated clause. |
| **ask** | Provisional, with a clause in force and unstated. The user settles (kept), drops (archived) or leaves it. | Its age in days. |
| **rewrite** | Some clauses go (superseded, spent, stated) and the rest stays; or several entries together state one current rule. The result keeps only the clauses in force and unstated, with every qualifier ("for the MVP", "for now", a named exception); stated clauses join their spec's pointer. | Each source and the clauses it keeps or loses. |
| **to-spec** | The entry, or what a rewrite leaves of it, is in force, unstated, newer than the spec that covers its subject. The decision goes into that spec, then joins its pointer. Where local rules forbid adding to the repo's docs, the entry is **keep**, flagged *spec is stale*. | The spec, the section it goes in, and the line it contradicts if any. |
| **keep** | Everything else, including any entry whose status you cannot establish. | — |

Pointers are **grouped**: one line per spec, covering every entry it absorbs, such as `- 2026-11-05..2026-11-13 — D03: 21 decisions (Q1–Q21, COL-39..65), see chantiers/D03-cycle/spec.md`. Name the section when the spec is long; leave out line numbers, which go stale.

A rewritten entry or pointer is dated by its newest source and written in that source's language when its sources mix languages.

On a log past about 150 entries, gather the spec evidence with Sonnet sub-agents (medium effort), split by spec when entries name their spec, otherwise by log range with each agent searching every spec. Each returns, per entry, the clauses it found and a **contiguous** quote with its location. Grep a sample of their quotes yourself before trusting the rest.

Done: every entry has one action, and the counts per action add up to the entry count.

## 2. Review page

Build one page the user signs off on: an HTML artifact when the Artifact tool exists, otherwise a page served with `~/.agents/bin/serve --static`. In this order:

1. Entry count and size before and after, against the budget.
2. **Flagged**, item by item: every *spec is stale*; every spec, doc or code on the default branch found contradicting a log entry; every entry you were unsure about.
3. **Rewrites**, item by item: sources → result, with the clauses dropped and why.
4. **To-spec**, item by item, with tracker issue edits as their own list: they write outside the repo.
5. **Pointers**, one item per spec: the pointer line, the entries it absorbs (collapsed), and their quotes.
6. **Archive**, grouped by superseded and spent; **Ask**, item by item.
7. **Keep**, one collapsed list, so the user can spot an entry that should go.

The user answers in chat by section and number ("all, except flagged 3 and pointer D02"). Done: the user has answered for every section.

## 3. Apply

1. Re-read the log. Copy it to `~/.local/state/agents/decisions/.backup/<log name>.<YYYY-MM-DD-HHMM>`. Entries added since sorting stay as they are.
2. Append to the archive a heading `## Archived <date> by compaction`, then each original line that leaves or changes in the log, verbatim with its indented lines and once even when it holds two entries, each followed by an indented `  - Reason: <action>, <evidence>` per entry.
3. Rewrite the log ordered by each line's newest source date: kept and settled entries verbatim, rewritten entries and pointers, entries added since sorting at the end, the log's heading lines at the top.
4. Write *to-spec* decisions into their specs and leave those edits uncommitted; edit tracker issues only as the user approved them.

## 4. Check

Run, with the backup path:

```bash
grep -vxF -f <(cat "$(~/.agents/bin/decisions-path)" "$(~/.agents/bin/decisions-path --archive)") <backup> | grep -v '^\(#.*\)\?$'
```

Done when all three hold:
- The command prints nothing: every original line is verbatim in the log or the archive.
- Every pointer's target exists on the default branch, or the issue exists.
- `wc -c` on the log is under the budget. When it is still over with every remaining entry in force, report the size and the three largest entries: the budget, or what the repo logs, is then the user's call.
