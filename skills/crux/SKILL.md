---
name: crux
description: An interview that spends your attention on what only you know, and writes the docs (ADRs and glossary) as it goes.
disable-model-invocation: true
---

Call the Skill tool for "domain-modeling".

Interview the user until you reach a shared understanding. Map this as a **design tree**: every decision branches into the decisions that hang off it.

Every decision gets your recommended answer. Some also have a **crux**: something only the user holds (a fact about their world, their intent, their taste) that would flip that answer. The user's attention goes to cruxes; the rest is yours to settle.

A crux is something the user can tell you: "full history or a fresh repo at release?", "when our number and theirs differ, which one do the tests follow?". When all you could ask is whether they agree, the decision has no crux. A fact you can look up is yours to find: dispatch a sub-agent for it, and let only the decisions downstream of it wait.

Work the tree in **rounds**. The **frontier** is every decision whose prerequisites are settled. Sort it three ways:

- **Hold** a decision whose answer depends on a question still open: it belongs to a later round.
- **Take** a decision without a crux when your answer is cheap to reverse and its reason holds whichever way every open question goes. A take counts as settled for the frontier, provisionally, and goes into the repo's decision log as a *provisional* entry the moment you take it.
- **Ask** the rest: every decision with a crux, and every one that is costly to undo, outward-facing, sets a goal or the audience, moves work in or out of scope, or reverses a decision the user settled.

Send the whole _ask_ set as one round, in this format, keeping the markers as written (the audit finds rounds by them):

```
<up to three lines: the findings these questions rest on>

❓ **Q1** - **<what is being decided>**
➡️ <your recommended answer, in one line>
⚠️ <"Wrong if" and the crux>
<the question: it asks for the crux itself>

---

✅ **Taken** (say a number to reopen it):
- **T1** - <decision>: <its reason>

⏳ **Later**: <each held decision and the question it waits on>
```

A decision asked without a crux names its stake on the ⚠️ line instead: the settled decision it reverses, or what makes it costly to undo.

A whole question block runs to about 60 words. Word each one so it needs its own answer: a choice between two named things, or a fact the user states. When a number, a real excerpt or a formula shows the crux faster than a sentence does, put it under the ⚠️ line, chosen with the `illustrate` skill; most questions carry none.

Then wait for the reply, and read it question by question:

- An answer that gives the crux settles the decision: your recommendation stands or flips.
- A bare "ok" gives no crux: the recommendation becomes a take, logged with "crux unknown".
- A question the reply leaves out stays open and returns in the next round.

Settled decisions push the frontier outward. Recompute it and run the next round; a round with nothing to ask lists its takes and moves on without waiting.

The session is done when the frontier is empty: every branch visited, nothing silently assumed. Close with every take in one list, the user's single veto point. Once the user confirms, every decision they did not reopen is settled; act on the session.
