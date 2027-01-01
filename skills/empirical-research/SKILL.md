---
name: empirical-research
description: Take an idea about how your agents should work, check it against the rules and skills already in force, test it, and get an adopt, trial, drop or open verdict with the numbers.
disable-model-invocation: true
argument-hint: "The idea: a sentence, a link, a skill someone shared"
---

# Empirical research

An idea arrives as a **hypothesis** and leaves with a **verdict** resting on an experiment. The ideas in reach are those that change how agents work: a line in `AGENTS.md`, a skill, a hook, a brief, a model choice. A product idea goes to `crux` or `prototype`; say so and stop.

Each idea gets a folder, `~/.local/state/agents/empirical-research/<date>-<slug>/`. Its `notes.md` holds each step's result as you reach it, so that the pass mark is on disk before the first result. Split a message that carries several ideas, and take them one at a time. Client names and content stay out of the folder, the answer and the decision log.

## 1. Hypothesis

Read the idea at its source: the post, the repo, the skill's own files. Write it as one falsifiable sentence: *on <kind of task>, <change> moves <number> from <today's value, or unknown> to <target>*. Under it, name the file the change would edit and draft the **edit** itself, as short as it can be.

An idea that fits two hypotheses is two ideas. When the source claims a result, note how it was measured; that result is a lead, and yours to reproduce.

Done when someone who disagrees could name the observation that would prove the sentence wrong.

## 2. Collision

Search for what already speaks to the hypothesis: `~/.agents/AGENTS.md` and `AGENTS.local.md`, the skills, `docs/`, `hooks/`, the decision log of `~/.agents` and its archive (`~/.agents/bin/decisions-path ~/.agents`, `~/.agents/bin/decisions-path --archive ~/.agents`), and the `notes.md` of earlier ideas. An idea about one repo also meets that repo's rules and decision log. Search by the problem as well as by the idea's own words, since the same rule often goes by another name. Quote each hit that bears on the hypothesis with its `file:line`, then pick one:

- **covered**: a rule already asks for this. In step 3, count how often the rule was broken since it came into force. Followed: the verdict is *drop*, citing the rule. Broken: the hypothesis becomes a change that gets it followed, a check before a stronger sentence. Whether a followed rule earns its cost is a separate hypothesis: offer it in one line.
- **contradicts**: a rule or a settled decision asks for the opposite. The user hears which one, and its recorded reason, before any replay.
- **extends**: it sharpens a rule in force, or gives its job to someone else. The edit changes that rule in place, or goes in `AGENTS.md` when the rule lives in an upstream skill.
- **new**: nothing speaks to it.

Done when every source above was searched and each bearing hit is quoted.

## 3. Incidence

Count the harm the hypothesis names, in its own unit (defects landed, review rounds wasted, minutes waited, questions asked): how many times, out of how many chances, over which dates. For defects, count those that reached the user or a default branch apart from those the work caught by itself. Start from the source that gives the denominator: `git log` of the default branches for what lands in code; the logs and audits in `~/.local/state/agents/` for reviews, sizing and corrections; `~/.agents/bin/t3-runs since <date>` for runs and models; the T3 database `~/.t3/userdata/statev2.sqlite`, opened read-only, for briefs, reports and parent threads; `~/.claude/projects` for the rest. Before opening any match, set aside a random half of them, at least six when there are enough, as the **held-out cases** of step 4. Open a sample of the other half and report how many were false, since a text search counts mentions along with occurrences.

When the harm is absent, word it "not found by <method>, within <limits>", with the event that would reopen the idea. The verdict is *drop* when the search covered enough chances to rule out a rate worth fixing, and *open* when it did not.

Done when the count has its denominator, its dates and its false-match rate, and the held-out cases are listed unread.

## 4. Experiment

Write the **pass mark** in `notes.md` first: the cases, the metric, the **guard** (the number the edit could make worse: defects let through, minutes, tokens), and the values of both that mean adopt, that mean drop, and what lies between. Once the first result is in, the pass mark stands. When you had already seen results on these cases, write that the mark is not blind; the best verdict left is then *trial*.

Three rules make the result mean something:

- **Held-out cases.** Test on the cases step 3 set aside. The incident that inspired the idea, any case read while drafting the edit, and a measurement someone made to argue for it can illustrate it and never test it.
- **The control must fail.** Measure today's rules first. Where the control already meets the target, the edit is a no-op, and the verdict is *drop* before any run with the edit.
- **The situation must arise.** Choose cases whose brief leads into the moment the edit speaks to, before seeing any result. "No debug print left" says nothing about the edit in a run that never added one.

Take the first rung that can settle the hypothesis:

1. **Count**: history already holds both conditions, such as before and after a past change. Name what else changed between them.
2. **Dry audit**: apply the edit to past work whose outcome is known (specs, reviews, briefs). Include work that went well: a rule that flags everything finds every failure too. A "known outcome" is often another model's label, so settle the cases that decide the verdict in the code or the original thread.
3. **Replay**: the same brief with and without the edit, in fresh sealed runs. Read [REPLAY.md](REPLAY.md) first. State the number of runs and the most they can cost, and wait for the user's go. Ideas about which model does a job skip this rung: replays run Claude Code only.
4. **Live trial**: the effect only shows over weeks of real work. Write the provisional rule, the share of work it covers, the metric, the pass mark and the end date, with `[exp]` in the titles.

For a count or an audit, give each rate its 95% interval; recompute a number you inherit from its raw files. When a cheaper version of the idea exists, put it through the same cases.

Done when every case has its result in `notes.md`, including the runs that failed or were thrown out, with the reason.

## 5. Verdict

- **adopt**: the pass mark is met on held-out cases.
- **trial**: the result leans the right way without meeting the mark, and a live trial would settle it.
- **drop**: covered, never occurs, a no-op, or the edit made no difference or made things worse.
- **open**: the result leans neither way, or the experiment could not run. Name the measurement that would settle it.

Answer on one screen: the verdict and the decisive numbers with their sample size; the strongest counter-example; the main bias; and for *adopt* or *trial*, the exact edit as a diff. Link the folder.

Apply the edit once the user approves it, loading `writing-for-agents` first. Whatever the verdict, add one line to the decision log of `~/.agents` with the folder's path, so that the idea's next appearance stops at step 2.
