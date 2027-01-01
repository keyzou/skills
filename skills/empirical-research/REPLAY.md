# Replay

A **replay** runs one real past brief again in a sealed session. The **control** runs under a copy of today's rules, the **treatment** under the same copy plus the edit. Everything else is equal, so the edit is what explains a difference.

`scripts/replay --help` gives the options, and what a sealed run can and cannot see. It runs Claude Code only, without MCP servers or T3 tools, so a brief replays when one agent can do it with files, a shell and the network. The launcher tells both sides that they work alone, without reviewers or sub-agents. Work that delegates, gets reviewed, drives a browser, relies on a plugin or a hook kept outside `~/.agents`, or runs on Codex or Gemini needs a live trial.

The case is the unit of evidence: a second run of the same case adds almost none, so spend runs on more cases. A full comparison takes at least 12 runs, six cases once on each side. The approved total caps the whole replay: `--budget` times the runs still to start, plus what is spent, stays under it.

## Prepare

1. **Control rules.** In the idea's folder, `cp -a --reflink=auto ~/.agents control`.
2. **Cases.** Take at least six held-out briefs, from different pieces of work. With fewer, the best verdict left is *trial*. For each, build a starting folder at the commit the original thread started from, with no later history: `git init`, `git fetch <repo> <sha>`, `git checkout FETCH_HEAD`. Check that the brief itself carries neither the edit nor the answer, and that it leads into the situation the edit speaks to. When past briefs cannot be rebuilt, small cases built for the purpose will do, and the answer says so: they weaken the result.
3. **Scoring.** Prefer a script that reads the finished folder or the transcript and prints pass or fail. Try it on one output you know is good and one you know is bad before trusting it. When only judgement can score, a model of another family than the runs' scores each output alone, shuffled, without learning which rules produced it.

## Run

Give each run its own fresh copy of the case's starting folder, inside the idea's folder, and use the model and effort that do this work today. One budget and one time limit hold for every run on both sides, set before the first: about three times what the original threads took (`~/.agents/bin/t3-runs thread <id>` gives the minutes). At most four runs at a time.

1. The control on two cases. Read both transcripts to the end before starting more: the brief makes sense, the tools it needs were there, and the score is right. When one of them reached a limit, raise it and run both again.
2. The control on the other cases. When it meets the target in cases where the situation arose, stop: the edit is a no-op here. When the situation hardly ever arose, the cases are too easy: start again with others.
3. The treatment, once per case. Copy `control` to `treatment` and apply the edit there; `diff -r control treatment` shows the edit and nothing else.

A run that reaches its budget or time limit is a fail, recorded with its cost: an edit that makes work slower has to show. Throw a run out, before you look at its score, only when the launcher failed or a tool was missing, and run it again. Once the treatment has started, every case stays in, whatever happened in its control.

## Read

- Compare case by case: the treatment wins, ties or loses each one. An exact sign test over the wins and losses says whether chance explains them. Six wins and no loss clear it (p = 0.03); five and none, or seven and one, do not, and make a *trial* at best. A case the control passed cannot be won, so a control with fewer than six failures calls for more cases before the treatment.
- Check that the treatment runs really followed the edit, in their transcripts. A success without it is luck, and a failure without it says the wording is weak rather than the idea wrong.
- Report what the edit cost: tokens, minutes, and any case that passed in the control and failed in the treatment.
- Save the diff as `edit.diff`, then delete `control` and `treatment`: each is a full copy of the rules.
