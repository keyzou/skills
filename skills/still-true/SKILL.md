---
name: still-true
description: Fact-check a repo's documents against the code before a branch merges, fix the stale ones on the branch, and report code that breaches a written rule.
disable-model-invocation: true
argument-hint: "The base to compare with (default: the remote default branch)"
---

A **fact-check** of the repo's documents against the code, run once on a branch about to merge. The code is the source of truth. The **written set** is what a newcomer, human or agent, reads as fact before the code, and a **claim** is a sentence in it that the code can prove or disprove.

A claim that holds is counted. Every other claim ends with one **result**:

- `fixed`: the claim was **stale** and you rewrote it on the branch;
- `ask`: stale, and the true sentence depends on intent the code cannot show (the plan changed, or the code is behind the plan);
- `sent back`: the claim is a rule and the changed code **breaches** it. You edit documents only; the code goes back to its author;
- `unchecked`: you could not check it, with the reason.

## 1. Pin

Fetch the remote. The **base** is the argument, or the merge-base of `HEAD` and the remote default branch. The **diff** is `base..HEAD`; list it with `git diff --name-status`.

List the written set, each file with the date of its last commit:

- **Entry files**: `README.md`, `AGENTS.md` and `CLAUDE.md` at the repo root and at the root of each package or app the diff touches.
- **System descriptions**: every file an entry file sends a newcomer to for how the system is built (architecture, module list, current-state page, glossary, a spec named as the one to read first), and the diagram sources committed in the repo.
- **Rules**: `CODING_STANDARDS.md`, the accepted decision records (ADRs), and the repo's decision log when the file `~/.agents/bin/decisions-path` prints exists.

Every other dated document (specs, research, plans, meeting notes, and their indexes) is history: it stays as written, outside the set.

Done when every file of the set is listed with its date.

## 2. Fact-check the descriptions

**Diff first.** For each behaviour, format, option and part the diff adds, changes or removes, search the entry files and system descriptions for the sentences about it, by its name in the code and by its glossary term, and check them.

Then read every entry file and system description in full and check each claim of these kinds against the branch's head:

- an absolute ("only", "never", "always", "every", "none"): look for the counter-example;
- a path, file, module or package: it exists and does what the sentence says;
- a command or script: it exists, and it runs when running it only reads;
- a count, size or duration the tree reproduces: recount it. A measurement cited from a dated document is that document's claim;
- a status ("built", "planned", "not yet", "today", "currently", "no X yet"): compare it with the tree and with what the entry points wire;
- a technology, dependency or data store: the manifest and the imports agree;
- a pointer ("start with", "see"): the target exists and is itself current;
- a list of the system's parts, in prose or in a diagram: every part named exists and is wired, and every top-level directory, package and entry point (binary, server, CLI command, scheduled job) is on it.
- a history marker ("since 25/11", "decision of X on 25/11", "now", "no longer", "formerly", "added in v2") in a sentence about how things are: the document states the present, and git, the decision log and the ADRs hold the history. Keep a date only when the reader needs it to use the fact: a deadline, or the date a measurement was taken. A dated result, an ADR and a decision-log entry are dated by nature and stay as written.

A claim that was stale before this branch counts the same as one the diff made stale.

Each verdict rests on **evidence**: a file and line you opened, or a command you ran.

Done when every sentence the diff bears on, and every claim of these kinds in every entry file and system description, has a verdict and its evidence.

## 3. Fact-check the rules

For each ADR, standards rule, numeric budget and decision-log entry that governs code the diff changes, give a verdict on the changed code: it conforms, or it breaches the rule, with the file and line. When the spec or ticket replaces the rule on purpose, the rule is the stale side.

Done when every such rule has a verdict and its evidence.

## 4. Fix the stale claims

Edit the documents on the branch, in one commit named `docs: still true`:

- a stale claim becomes the true sentence, about as long as the one it replaces;
- a stale claim about a choice (a technology, a structure, a format) is rewritten once you have found the decision that changed it (ADR, decision log, spec, commit message), which you cite in the report. With no such decision, or when the decision log still asserts the stale claim, it is `ask`: the log is the user's to change;
- a count that one command reproduces is a **cache**: replace it with the command, or cut it;
- a part that is planned is marked "planned";
- an ADR keeps its text. When a later decision recorded in the repo replaces part of it, its status line says so (superseded by, amended by); otherwise it is `ask`;
- a part missing from a list gets one line on that list.
- a history marker is cut: the sentence says what is true now, with no "since", no date and no name of who decided; the decision it came from is cited in the report, not in the document.

Done when every stale claim is `fixed` or `ask`.

## 5. Report

Put one table in the PR description under `## Still true`, or in your final reply when there is no PR. It holds the `fixed`, `ask`, `sent back` and `unchecked` rows; [example.md](example.md) is a real one.

| Where | It said | The code says | Result |
| --- | --- | --- | --- |

`Where` is `file:line`; the middle columns quote the claim and name the evidence; an `ask` row ends with the question. Under the table, three lines:

- the files of the written set you checked, with the number of claims that hold and of rules that conform;
- **proposed checks**: each row a script could keep true, with the check in a few words, as a list for the user;
- the commit of the fixes.
