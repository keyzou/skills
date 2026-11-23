---
name: to-human-tickets
description: Collaboratively turn a plan, spec, or conversation into human-owned tickets, written for a junior or senior reader, and publish the approved tickets to the configured tracker.
disable-model-invocation: true
---

# To Human Tickets

Turn a plan, spec, or conversation into **narrative handoffs** for human implementers. Treat each ticket as a bounded product commitment: explain why it exists, sketch the intended direction, and preserve room for the judgment its reader should exercise.

The issue tracker and its conventions should already be configured.

## Readers

Every ticket has a **reader**: junior or senior. Implementers hand execution to their AI agents, so a ticket's value to its reader lies in the decisions it leaves them. The reader sets which decisions the ticket hands over; the core text stays equally concise for both.

- **Senior**: state the destination and constraints as outcomes. Spotting the decisions inside them is the senior's work, so the ticket leaves them unnamed.
- **Junior**: the ticket names each **handed-over decision** and lists what a good answer must weigh. It explains priorities (what matters most, less, and not at all) and adds short **refreshers** where a concept the problem relies on comes up. A junior ticket holds at least one handed-over decision with a genuine trade-off, ideally one that exercises planning or architecture; only the bug shape may hold none.

The author's own answer to a handed-over decision lives only in the author's head. Each **weigh line** names the two or three forces the answer must balance most (a scenario, a constraint, a cost), each traced to a requirement or decision the ticket cites, and leaves the mechanism for the junior to reach. A force that only one defensible answer satisfies is the answer: cut it, or move it to Settled when it traces to a decision already made. Juniors seek senior confirmation of their decisions on their own initiative, so the ticket ends at its outcomes.

## Shapes

Every ticket has a **shape**: full or bug. The **bug shape** is for a defect whose cause a source you opened already shows, and whose fix leaves the reader at most one handed-over decision. It has its own checkpoints, template and word limit in [`BUG-TICKET.md`](BUG-TICKET.md): read that file as soon as one ticket in the set qualifies. A defect whose cause is still unknown is diagnosed before it gets a ticket. The rest of this file describes the full shape.

## Ticket boundaries

Slice by coherent human work, not by architecture or agent context limits.

- Give each ticket one implementable product or engineering change that normally produces working code: a behavior, capability, migration, defect fix, or independently useful enabler.
- Include every technical layer that outcome requires; a ticket need not touch every layer.
- Size tickets for useful planning, implementation, and review boundaries.
- Resolve design choices while implementing the ticket that owns their consequences. Use a standalone spike only when uncertainty prevents that implementation ticket from being scoped responsibly.
- Make verification part of the ticket that introduces the behavior or architectural seam. Treat project-wide end-to-end validation as completion or QA work.
- Give test infrastructure its own ticket only when it is an independently wanted capability with concrete consumers beyond proving the current design.
- Preserve real blockers. Treat related work, preferred order, and release dependencies as distinct relationships rather than blockers.
- Fold a ticket whose only output is a rule or value that other tickets consume into the ticket that consumes it: a rule already confirmed becomes a Settled line there, and one still to be chosen becomes a decision for that ticket's reader.

## Interactive process

Complete each checkpoint with the user before advancing to the next one. Ask focused questions only when the answer would materially change the problem, scope, direction, or ticket boundary.

### 1. Reconstruct the journey

Read the conversation, any referenced spec, issue, design, or documentation, and the project's decision log (the path `~/.agents/bin/decisions-path` prints from the repo, when it exists) in full. Where the log and a spec disagree, the latest confirmed decision wins; bring a provisional entry or an unresolved conflict to the user. Explore the relevant codebase when its current behavior, vocabulary, or prior decisions affect the tickets.

Present a concise account of:

- the current situation;
- the problem or opportunity;
- the prior work and decisions that led here;
- the intended destination;
- known constraints;
- unresolved questions.

Ask the user to correct or complete the account, and ask who the tickets are for: junior or senior. That answer is the default reader for the whole set. Continue once the user agrees that the account captures the journey and the default reader is set.

### 2. Propose ticket boundaries

Present a numbered outline containing only:

- **Title**
- **Responsibility**: the one thing the ticket owns
- **Why separate**: why this is a useful implementation or review boundary
- **Relationships**: genuine blockers, related tickets, preferred sequence, or release dependencies
- **Reader**: the default reader, or the user's override for this ticket
- **Shape**: full or bug
- **Decisions handed over** (junior tickets): candidate decisions with a genuine trade-off, phrased as questions

Ask the user what to merge, split, reorder, add, or remove, and which decisions each junior ticket hands over; the user chooses them, because they are what the junior practises. Check each candidate against the spec and the decision log first: when one is already settled, say so and ask whether to reopen it, hand over only the part still open, or pick another. Continue once the user approves the ticket map.

### 3. Draft tickets one at a time

Draft each ticket with the template below, and review it with the user before moving to the next. Re-read the decision log before each ticket; a change that alters the ticket map goes back to step 2. Preserve the user's language and reasoning, but write for readers who were not present in the drafting conversation. Express conversational statements as durable project decisions; include attribution only when it helps the implementer understand a decision's authority or history.

- **Size first.** Read the evidence, write the prose with a placeholder for each visual, and count its **core** with `scripts/core_words.py <ticket.md>` before producing any visual (its docstring lists what the core leaves out, `--show` prints what it counted; never count by hand). Over 880 words, show the user the count and a proposed split before trimming; a handed-over decision moves with the work it shapes; after the split, the only cut is a second statement of a value that a Settled line or a linked document already holds, and a ticket still over 880 words goes to the user for a further split; a user who declines the split says what to cut. Recount once the visuals exist; the limit applies to that count.
- **Source every claim.** Every claim about today's system, an external system it reads, a decision, or what another ticket owns, in any section, refresher, caption, weigh line or diagram, rests on a source you opened: cite the lines that establish it, and claim only what those lines say; a consequence they do not state is a wrong claim unless the ticket shows how it follows from them. A log decision cited outside Settled points to its Settled line; a link to a source that a later decision supersedes in part names the part that still holds and points to the Settled line for the rest, and a log entry that a later entry amends is restated as amended.
- **Answer outside.** Before drafting a junior ticket, write your own answer to each handed-over decision outside the ticket; step 4 tests the ticket against it.

Treat each ticket's approval as provisional until the complete story is approved. Route later discoveries to the ticket that owns them, regardless of when they surface: amend an earlier draft, reshape an upcoming ticket, or revisit the ticket map, then re-review every affected ticket with the user.

Both readers get Context, Settled, To-do, and Resources from the same facts. Junior tickets add refreshers, What matters, Watch out, and Decisions you own.

#### Context

Explain the journey that created this ticket: what is happening, why it matters, what was previously tried or learned, and what should become possible. Refer to earlier tickets or decisions when they explain why this work exists, and name the tickets this one blocks or waits on.

Treat Context as freeform Markdown. Use paragraphs, lists, subheadings, or a mix—whichever makes the causal journey and decision-relevant facts easiest to understand. Give the implementer enough local context without copying the entire parent spec.

**Illustrate** Context and Watch out with the `illustrate` skill: list the points the reader must come away with (Context and Watch out each get their own list), route each through its table, taking the first matching row, then produce, look and remove as its steps 3 to 5 say, and delete the prose each visual replaces. These rules take precedence over its own:

- **Routing.** A point about what code, a log or a file says today becomes an excerpt that shows the claimed thing; logic spread over several files becomes one short excerpt per file, in reading order, never pseudocode. An excerpt is the real source lines: it keeps the lines that enclose its key line (an `if`, a loop, test or function header, a clamp) and the definition of each name whose value the prose uses, and marks each gap with `...`; a number you computed stays in the prose, with the lines it uses. A marker comment points at what the source shows, in the source's own names, never at a symbol you introduced. A claim that only supports a point and already cites its lines stays a sentence, and so does a claim that something is absent, citing the search that found nothing, unless a command's output shows the absence.
- **Evidence** shows today's system or an external system it reads: a cropped screenshot, a recording, a log or a code excerpt of the current state. Cite each excerpt at a commit permalink in its caption, with `path:line` heading the block, because a `path:line` on the default branch drifts within weeks, or by the command that produced it, on a script and data the reader can reach: in the repo, uploaded to the ticket as a file, or named with where to get them. The description shows the command, never the script. Caption each visual with one italic line saying what to look at, then its source links (sample rows that illustrate rather than report are labelled as such inside the sketch); a fact the caption would add goes in the prose, where it is counted and cited.
- **Sketches** (drawn diagrams of a timeline, a before/after state, a flow) are drawn with `scripts/ticket_diagram.py` (Linear dark skin, PNG, canvas at most 728 px wide; usage in its docstring): it refuses an overflowing text or a wider canvas, and each render gets a new `-vN` file name, so render into your scratch directory, show the user the newest file and publish only that PNG. Place arrows from the heights `box()` returns. A sketch of the settled outcome draws on the decisions that settle it. A sketch of today states the current system as fact: draw each arrow, shared lines included, only where the evidence shows that source reaching that target, and ask the user about any part the evidence does not settle.
- **Excerpt width.** Keep every line of an excerpt within 80 characters, prompt, markers and indentation included: rewrite an indentation tab as two spaces, show whitespace inside a value escaped (`\n`, `\t`) and say so in the caption, and cut a longer source line to the part that carries the point, or wrap it and say `(wrapped)` in the caption, never inside a command, so it reads in Linear's 728 px column without scrolling.
- **No answers.** A visual shows the problem, existing inputs and the settled outcome. The representation or mechanism a handed-over decision shapes stays out of every visual: a mock-up of it, or an excerpt that marks the line to change, gives the answer away.
- **Redact.** Tickets leave the machine: redact each capture as `illustrate`'s page.md says before it is uploaded; public data the reader needs to reproduce a point stays.

For a junior reader, place a refresher as a blockquote right after the paragraph, whole list, quote or block (before its caption) where its concept first comes up, in whichever section that is: the concept's name, then at most three sentences covering what it is, an example from this codebase when one exists, stating only what its citation says, and why this ticket needs it; traps belong under Watch out. Two concepts first used in one paragraph get their refreshers together right after it. Spell out an abbreviation at its first place in the core, headings, captions, diagram text and excerpt comments included, refreshers aside; terms every developer knows (JSON, XML) need none, and inside a quote the expansion goes in brackets. Refresh concepts the problem relies on; the mechanism behind a handed-over decision stays for the junior to find.

#### What matters (junior)

List the ticket's priorities under **Most**, **Less**, and **Not at all** (one or more entries each), each with its reason, so the junior knows where to spend effort and where good enough is fine. Every entry is a priority (Not at all names what to skip); traps go under Watch out.

#### Watch out (junior)

List the traps a junior would miss: the cases that make the obvious solution wrong. Write each as an explicit warning, marked ⚠️: the mistake, where in the code or the system it would happen, its consequence, and the behaviour to keep instead. Back it with the excerpt that shows its decisive observation, one excerpt per file when the observation spans files; the excerpt carries the observation, so the warning does not restate it. Readers take anything under What matters as work to do, so a trap placed there reads as a goal. A rule the user already decided is Settled, not a trap, and a trap inside the part a handed-over decision shapes is a weigh force there, not a warning. Omit the heading when the ticket has no trap.

#### Settled

List the decisions already made that this ticket's work would otherwise reopen or get wrong, each with its reason, so the implementer builds on them; link the spec for the rest. The decision log lives outside the repo and is written in its author's shorthand, so **restate** each log-only decision for the reader: the rule as it binds this ticket's work, in the ticket's own terms, with its date and its why. A restatement keeps every qualifier of the entry that bears on this ticket (a value, a tolerance, an exception, a named case) and says only what the entry says; what the entry says about other tickets, process or people stays in the log. A decision a document in the repo or on the tracker already holds is linked there instead, and a fact another ticket owns is cited through that ticket. A log entry marked provisional goes here only once the user confirms it. When What matters or To-do repeats a value a Settled line holds, replace the repeat there with a pointer to the Settled line. When the restatements push the core over the limit, the split goes to the user.

A handed-over decision the log settles in part keeps its settled part here, and its question narrows to what the settled decision leaves open (a narrowed question that no longer asks what the user chose is a new pick: bring it to the user); one the settled decision answers whole (judged by what the reader would still have to decide, not by the question's wording) is dropped, and the user picks another when none is left. Routine implementation choices stay implicit. Omit the heading when nothing is settled.

#### Decisions you own (junior)

Write a numbered list of the handed-over decisions, each as a question followed by its weigh line ("Weigh: …"), one short clause per force, separated by semicolons.

#### To-do

Write a rough, ordered checklist of the ideas the ticket should achieve. Use the checklist as an intent map, not a complete implementation recipe.

Trust the implementer: write each item at the highest level that preserves the intended outcome or technical direction and the project-specific reason it matters. Name an established primitive or deliberate non-default choice directly, then leave its conventional consequences and routine mechanics to the implementer.

State an exact version, interface, or other implementation detail only when that exact detail is itself a requirement. Otherwise express the destination and allow compatible choices that preserve it.

Match solution guidance to the certainty already present:

- When the outcome is clear but the solution is not, state the outcome and leave the approach to the implementer.
- When a direction is emerging, include promising concepts or seams as suggestions.
- When the direction is clear, include compact function behavior, interfaces, data shapes, or algorithm hints that preserve the decision.

In a junior ticket, every handed-over decision stays open whatever the certainty: write the items it touches as outcomes and point back to the decision ("under the rules you decide above").

Place testing after the implementation items. State the behavior or regression risk that needs protection, while leaving the test seam, test type, and detailed cases to be chosen from the implementation that emerged.

#### Resources

Include this section only when useful resources exist. Link previous tickets, designs, bug evidence, third-party documentation, ADRs, prototypes, dashboards, or customer reports. Annotate every link with why it is relevant. Omit the heading entirely when there is nothing useful to link.

<ticket-template>

# <Ticket title>

## Context

<The problem and the journey leading to this ticket.>

> **Refresher · <concept>.** <What it is, an example from this codebase, why this ticket needs it.>

## What matters

- **Most:** <priority and why>
- **Less:** <priority and why>
- **Not at all:** <priority and why>

## Watch out

- ⚠️ **<The mistake.>** <Where it would happen, what goes wrong, and the behaviour to keep instead.>

## Settled

- <Decision already made, with its reason>

## Decisions you own

1. <Decision, as a question>
   Weigh: <the forces a good answer balances>

## To-do

- [ ] <Intended behavior or implementation outcome>
- [ ] <Optional decision-level solution hint>
- [ ] After the implementation is in place, add coverage for <behavior or regression risk>

## Resources

- [<Resource>](<link>) — <why it helps>

</ticket-template>

Keep refreshers, What matters, Watch out, and Decisions you own for junior tickets. Remove optional solution-hint items, Watch out, Settled, and Resources when they do not apply.

### 4. Review the complete story

Re-read the decision log, since it may have moved while you drafted (a change that alters the ticket map goes back to step 2 with the user), then read the tickets in order and verify the checks below. Fix each check that fails before showing the set, and name to the user any you cannot fix.

Verify that:

- each ticket has one coherent responsibility;
- their Context sections form a comprehensible journey;
- responsibilities do not overlap accidentally;
- dependencies are genuine;
- solution hints stop short of a fully prescribed implementation;
- every Settled item traces to a decision the user or the team made, and a To-do item, weigh force, Watch out line or visual would be wrong without it (a priority that only names the topic does not count; cut the rest, the spec link covers them); a Settled line that assigns work to this ticket has its To-do item;
- every restated decision, read beside its log entry, keeps each qualifier that bears on this ticket and says only what the entry says;
- every junior ticket of the full shape hands over at least one decision, Settled holds only its closed part, and no section, visual, refresher or Resource states your answer; you can name one defensible answer other than yours that meets the question, every weigh force, every What matters line and every Watch out line together (reword or cut what only your answer meets);
- every claim about today's system, an external system, a decision or another ticket cites a source that states it or supports the derivation the ticket shows, diagram arrows included, and every link to a partly superseded source names the part that holds;
- each ticket's core, by `scripts/core_words.py`, is within its shape's limit (880 words for the full shape);
- relevant tickets place tests after implementation;
- What matters holds only priorities, and every trap sits under Watch out as an explicit warning;
- each visual replaces the prose it shows, and none reveals the answer to a handed-over decision;
- after any merge, rename, or change of scope, every ticket that links to a changed ticket was re-read, and its titles, links, What matters, and To-do still match;
- empty Watch out, Settled, and Resources sections are absent.

Show the reviewed set to the user and continue once they give final approval.

### 5. Publish

Re-read the decision log first: an entry newer than your step 4 read sends its ticket back to step 4. Publish only the approved tickets. Do not mark them `ready-for-agent`; they are intended for human ownership unless the user explicitly requests otherwise.

- **Local files:** write one file per ticket under `.scratch/<feature-slug>/issues/<NN>-<slug>.md`, numbered in the approved sequence.
- **A real tracker:** create one issue per ticket. Use native tracker metadata for genuine blockers. Explain historically important relationships in Context and link supporting material under Resources.
- **Linear:** use its native blocks.
  - Write each refresher as a collapsible section titled `Refresher · <concept>` (`+++ Refresher · <concept>` on its own line, the body, then `+++`), so the core reads as concisely as a senior ticket and the junior opens only what they need.
  - Embed each approved image, recording or helper script: `prepare_file_upload`, then PUT the file with `curl --data-binary` and the returned headers verbatim, within 60 seconds, one file at a time; insert the returned markdown where the replaced prose was.
  - Send every edit to one ticket in a single `save_issue` call (`patch` with several operations): each call returns the whole description.
  - After creating the first issue, read it back from Linear and confirm the collapsible sections, images and recordings rendered; correct the syntax before creating the rest. Linear stores a `+++` collapsible as a `>>>` block, so `>>>` in the read-back means it rendered.

Do not close or modify a parent issue unless the user explicitly asks.
