# Label each question of an interview transcript

The file `{CHUNK}` holds rounds of an interview: an agent asks a user numbered questions (`❓ **Q<n>**`), each with a recommended answer (`➡️`), then the user replies. The goal is to measure how often the user takes the recommended answer, so every question gets one label. The text is in English and French.

Each round starts with `######## ROUND id=R<digits> | question numbers: [...]`, then the agent's round, then what followed until the agent's next round (`[USER]` and `[AGENT]` messages, long ones cut with `[…]`).

For every question number listed in every round header, write one row with:

- `id`: the round id, e.g. `R20261112180813`
- `q`: the question number
- `outcome`: the state of that question at the end of what followed, one of:
  - `accepted`: the recommended answer stands. A blanket phrase ("your recommendations are fine", "tout me va", "le reste me va", "ok") covers every question the user did not address individually. So does an answer to the question that leaves the recommendation in place.
  - `changed`: the user picked another option, amended the recommendation, added a constraint that altered the decision, rejected the question's premise, or gave a fact that flips the recommendation.
  - `questioned`: the user asked what it means or pushed back, and what followed ends before they settle it.
  - `unaddressed`: the user replied to the round, said nothing that covers this question, and gave no blanket acceptance.
  - `no_reply`: nothing in what followed is the user answering this round (other-agent relays, harness text, an unrelated request).
- `discussed`: `true` when the user said something of substance about this specific question (a fact, an argument, a clarifying question, a reason), whatever the outcome; `false` when it was only covered by a blanket phrase or a bare yes.
- `evidence`: the user's words that decide the label, quoted, 15 words at most; empty string for `unaddressed` and `no_reply`.

When a user message is ambiguous between two labels, pick the one its literal words support and set `"unsure": true` on the row.

Write the rows as a JSON array to `{OUT}`. You are done when the array holds exactly one row for each question number of each round header in the file. Check that count with a short script before you finish, and reply with: rows written, rounds covered, and the ids of any rows marked unsure. Do the reading yourself; start no sub-agents.
