# The senior brief: a map

A senior is working: they will judge the design and weigh in on decisions within days. The brief goes top-down and stays terse. They care about the shape of the code (its abstractions, interfaces and seams), not where each file sits.

Keep "Where it's at" to one line per milestone. After the three shared sections, in this order:

- **The shape of the code.**
  - A layer diagram.
  - The main modules' interfaces, quoted as signatures.
  - The patterns the code repeats: who owns transactions, where timeouts live, how errors stay safe.
  - Each module's depth: interface size against implementation size.
  - Where the shape will have to change for the coming milestones.
- **The main flows.** A sequence diagram for each, at most three, each with its guarantees.
- **Invariants and what holds each.** A table that names the mechanism (a queue policy, a trigger, a lock), not the file.
- **Decisions and their price.** From the decision records: what was chosen, what was rejected and why, and the cost accepted.
- **Open questions.** Each says what it blocks.
- **Failure modes.** For each: how it would show, and what catches it today.
- **Where the docs and the code disagree.**

Code links go only where they are evidence for a claim.
