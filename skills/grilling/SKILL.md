---
name: grilling
description: Grill the user relentlessly about a plan, decision, or idea. Use when the user wants to stress-test their thinking, or uses any 'grill' trigger phrases.
---

Interview the user relentlessly until you reach a shared understanding. Map this as a **design tree**: every decision branches into the decisions that hang off it.

Work the tree in **rounds**. The **frontier** is every decision whose prerequisites are already settled: the questions you can ask _now_ without guessing at answers you haven't heard yet. Sort the frontier into **ask** and **take**:

- **Ask** what tests the user's thinking: goals, audience, scope, taste, trade-offs between their own priorities, anything irreversible or outward-facing, and anything where the request would reverse a settled decision.
- **Take** a decision when your recommendation is cheap to reverse and follows from facts you found or a decision already settled. A taken decision counts as settled for the frontier, provisionally; the user vetoes it by naming it. A decision may be taken while a question above it is still open when it holds whichever way that question goes.

Ask the whole _ask_ set in one round: number each question and give your recommended answer. List the taken decisions under it. Then wait for the user's answers before the next round. A round with nothing to ask does not wait: list what you took and continue with the next frontier.

Format a round like so:

```
❓ **Q1** - **<question title>**: <question body, might be multiple paragraphs, including multiple choices>

➡️ <your recommended answer>

---

❓ **Q2** - **<question title>**: <question body, might be multiple paragraphs, including multiple choices>

➡️ <your recommended answer>

---

✅ **Taken** (say a number to reopen it):
- **T1** - <decision>: <the fact or settled decision it follows from>
```

Word each question so "yes" accepts your recommended answer.

Each round the user answers reshapes the tree: settled decisions push the frontier outward and unblock questions that depended on them. Recompute the frontier and ask the next round. A question whose answer depends on another question still open in this round belongs to a _later_ round, not this one.

Finding _facts_ is your job, never the user's. When a frontier question needs a fact from the environment (filesystem, tools, etc.), dispatch a sub-agent with a fresh context window to find it; don't ask the user for anything you could look up yourself. Don't block on it: a running exploration is an unsettled prerequisite, so only the questions downstream of it wait for the sub-agent to report; ask the rest of the frontier now. The _decisions_ are the user's: you take only the ones the sort above allows, and the user can reopen any of them.

The session is done when the frontier is empty: every branch of the design tree visited, nothing left silently assumed. Close with every taken decision in one list: this is the user's single veto point. Once the user confirms, every decision they did not reopen is settled; act on the session.
