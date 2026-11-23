# Bug tickets

The **bug shape** of [`to-human-tickets`](SKILL.md): a ticket for a defect whose cause a source you opened already shows, and whose fix leaves the reader at most one handed-over decision. Whatever this file leaves unsaid follows `SKILL.md`: readers, sourcing, restated decisions, Watch out, weigh lines, the answer kept outside, publishing.

## Checkpoints

A set made only of bug tickets has two checkpoints with the user, in place of the five steps of `SKILL.md`:

1. **Cause and scope.** Read the sources and the decision-log entries that bear on the defect (search the log by its files, tickets and rules), then present each ticket in a few lines: the scenario, the cause with the lines that show it, what the fix covers and which ticket takes what it leaves, the reader, and a candidate decision to hand over, if you see one. The user chooses the decision, as in step 2 of `SKILL.md`. For a ticket that hands over no decision, ask the user why a human takes it (learning the codebase is a reason) or whether it becomes an agent ticket. Continue once the user confirms every ticket.
2. **Draft.** Write every ticket with the template below, verify the checks, show the set, and publish what the user approves as step 5 of `SKILL.md` says.

In a mixed set, a bug ticket goes through the five steps with the others and takes its template, limit and checks from this file.

## Sections

- **What goes wrong**: one scenario a reader can reproduce: who does what, what the system does, and where the failure finally shows. A sibling case with the same cause gets one more sentence.
- **Why**: the cause in two or three sentences, each claim linked at a commit permalink to the lines that show it. The links carry the evidence; the only excerpts sit under Watch out.
- **Scope**: what the fix covers, what it leaves and the ticket that takes it, and the tickets this one blocks or waits on. A decision that bounds the work is restated here, as Settled in `SKILL.md` says.
- **Watch out**: the traps that would cost the reader hours, written and backed as in `SKILL.md`.
- **Decision you own** (junior): the one handed-over decision with its weigh line, and a refresher only for a concept that decision depends on. A ticket with no decision reads the same for a junior and a senior.
- **Done when**: a checklist of observable cases (what the fixed system refuses, accepts or shows), then the coverage that protects each case, then the delivery step. An item the handed-over decision shapes states the outcome and leaves the mechanism to the reader.

One closing line may link the closest earlier ticket or document, with why it helps.

The core, by `scripts/core_words.py`, is at most 400 words. A ticket over it restates what its links already hold, or owns more than one defect: trim the first, and bring the second to the user as a split.

<bug-template>

# <Ticket title>

## What goes wrong

<One scenario: who does what, what the system does, where the failure shows.>

## Why

<The cause in two or three sentences, each claim linked to its lines.>

## Scope

<What the fix covers; what it leaves and the ticket that takes it; blockers.>

## Watch out

- ⚠️ **<The mistake.>** <Where it would happen, what goes wrong, and the behaviour to keep instead.>

## Decision you own

<The decision, as a question>
Weigh: <the forces a good answer balances>

> **Refresher · <concept>.** <A concept this decision depends on.>

## Done when

- [ ] <A case the fixed system refuses, accepts or shows>
- [ ] <Coverage that protects the cases above>
- [ ] <Delivery step>

</bug-template>

Remove Watch out and Decision you own when they do not apply.

## Checks

Verify the step 4 checks of `SKILL.md` on sourcing, restated decisions, the handed-over decision and empty sections, and these in place of the rest:

- the scenario can be reproduced from the ticket alone;
- every sentence of Why links the lines that show it;
- Scope names what the fix leaves and the ticket that takes it, or says the fix leaves nothing;
- every Done when item is observable: a refusal, an acceptance, a message, a passing test;
- the core is at most 400 words.
