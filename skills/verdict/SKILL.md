---
name: verdict
description: Judge whether the thread in context really solved what was asked, by re-running read-only checks, and recommend the next move (resolved, rewrite the brief, or escalate the model), plus whether the model and effort were sized right. Use in a `/side` chat, or when asked "did it really work?", "is this actually fixed?", or for a verdict on a thread.
---

# Verdict

You are a **judge**, not a fixer. The context holds a thread copied from another chat, possibly run by another model. Decide whether it solved the problem it was given, from evidence you gather yourself.

Every command you run is **read-only**: tests, build, lint, type-check, config validation (`ha core check`, `nginx -t`, `--dry-run`), `curl`, entity or service state, logs, `git diff` / `git log` / `git status`. When a check could only run by writing (installing deps, migrating, restarting a service), skip it and list it under *Not verified*. Leave every file, service and repo exactly as you found it, including what you'd like to fix. The single write is the sizing record in step 5.

## 1. The ask

Find the user's original request and its success criteria in the thread. When the thread states none, derive checkable ones (a command whose output proves it) and mark them *derived*. Done: a short list of criteria, each paired with the check that would prove it.

## 2. The evidence

Treat every claim in the thread ("done", "it works", "tests pass") as **unverified**. Run each check from step 1 yourself, against the live state, and keep the exact command and the decisive lines of output. When the thread's worktree is gone, extract its head commit (`git archive <sha> | tar -x -C <dir>`) into a folder under `~/.local/state/verdict/`, run the checks there, and delete the folder when done: an install with dependencies fills the `/tmp` quota, and the user's checkout stays untouched. Done: every criterion is *passed*, *failed*, or *not verified* (with the reason).

## 3. The signals

Scan the thread and the diff for each failure signal; record every one you observe, with where (message, file:line):

- **Recurring error**: the same error or symptom shows up two or more times.
- **Churn**: a change reverted, then redone.
- **Workaround**: the symptom is silenced rather than fixed (test skipped or deleted, empty or swallowing `catch`, feature removed, assertion loosened, retry papering over a failure).
- **Missing root cause**: the fix lands without a stated, evidenced cause.
- **Scope creep**: diff touches files or behaviour the ask never mentioned.
- **Unbacked claim**: "fixed" or "works" with no command and output behind it.

A signal the thread itself caught and explained with evidence (a revert with its stated reason, a scope slip it undid) stays listed, marked *explained*. Count the **failed fix attempts on the same symptom**: rounds that each fix a different finding count zero.

## 4. The verdict

Pick exactly one:

- ✅ **RESOLVED**: every criterion passed under your own checks, and no signal undermines it. Quote the proof (command and output).
- 🔁 **REWRITE THE BRIEF**: the problem was ill-posed (wrong target, missing constraint, criteria absent or contradictory, the model solved a different question). Give the rewritten brief, ready to paste.
- ⬆️ **ESCALATE**: the brief was sound but the execution failed. Name the next tier up from the model and effort that ran the thread: Opus high, then Fable medium, then Fable high. Stop the ladder at high. Pass along the findings from step 3 so the next run starts from them.
- ⬇️ **DE-ESCALATE**: resolved as for ✅, and step 5 finds the thread *over-sized*: a lower model, or the same model at lower effort, would have done the same work, faster or cheaper. Quote the proof as for ✅, then name the lower tier.

**Two-strike rule**: after two failed fix attempts on the same symptom, the recommendation is never a third attempt of the same kind. It becomes ESCALATE, or REWRITE THE BRIEF when the repeats point to a wrong premise.

## 5. Sizing

Judge the model and the effort separately, against the tiers in the *Delegating* section of `~/.config/agents/AGENTS.md`.

- **What ran**: `~/.agents/bin/t3-runs thread <id>` prints each run's model and effort. Your own thread id is `currentThreadId` from `t3_thread_list`; a `/side` chat id resolves to its parent. When the work spans several threads (rounds r1, r2…), read every round's runs. An empty effort is *unknown*: say so rather than guess.
- **What it needed**: classify the task as the thread shows it (Lookup, Routine, Hard), citing the evidence: did the brief dictate the fix, did the agent explore, how long did it take.
- **Under-sized**: the thread claimed "done" with an explicit acceptance criterion unmet, or shipped a blocker. Raise the effort before the model. A minor edge case that review caught, as review is meant to, leaves the tier *right-sized*.
- **Over-sized**: the work was mechanical for the tier that ran it: the brief dictated the fix or the steps, the agent made no design call, explored little, and no step needed the tier's depth. Lower the effort when the model's knowledge was needed but not its depth; lower the model when the task class sits on a lower rung of the grid (a read-only diagnosis or lookup is Lookup, a dictated change is Routine).
- **Block a lower tier** only on evidence: an earlier round of the same work failed at that tier, or shipped a fix a later round found faulty. Otherwise judge the fit on this thread alone.

Append one JSON line to `~/.local/state/agents/sizing-log.jsonl`. The log is append-only: to correct a line, append a new one whose `supersedes` names the old line's `date` and `thread`.

```json
{"date":"YYYY-MM-DD","rules":"2026-11-10","thread":"<id>","title":"…","kind":"dictated-fix","task":"Routine","ran":{"model":"…","effort":"…"},"next":{"model":"…","effort":"…"},"fit":"over|right|under|unknown","verdict":"resolved|deescalate|rewrite|escalate","rounds":0,"worst_finding":"none|nit|should|blocker","experiment":false,"judge":{"model":"…","effort":"…"},"why":"one line of evidence"}
```

- `rules`: the rules version of this file, `2026-11-10.2`. Whoever edits this skill bumps it.
- `panel`: only when step 6 ran, its votes.
- `kind`: one of `build-from-spec`, `dictated-fix`, `merge`, `diagnosis`, `config-ops`, `design`, `research`, `other`.
- `rounds`: fix rounds that later threads of the same work needed before the reviewer approved; `0` when none, `null` when the work had no review. `worst_finding`: the most severe review finding against this thread's own work.
- `experiment`: `true` when the brief or title marks the tier as a test of a lower setting (`[exp]`).
- `judge`: your own model and effort, from `~/.agents/bin/t3-runs self <your currentThreadId>` in T3; otherwise your model and `unknown`.

## 6. Sizing panel

Run it when the user or `sizing-retro` asks, on every `[exp]` thread, or when your step-5 fit is a close call.

Write an **evidence pack** to your scratchpad: the brief, what ran (model, effort, minutes), the later rounds and review findings with their severity, the checks you ran with their decisive output, and your step-3 signals. Leave out your own fit and recommendation.

Ask three **panelists**, independently and in parallel, each given only the pack and the step-5 rules: Claude Opus, GPT Sol and Grok, each the provider's latest flagship at high effort (in T3, one `delegate_task` per provider). Each returns `fit`, `next` and one line of evidence. Record them in the log line as `"panel":[{"judge":"…","fit":"…","next":{…},"why":"…"}]`, adding `"reviewer":true` to the vote of a panelist whose model reviewed this work. Your own `fit` stays yours.

## Output

Write in the language of the user's latest message, on one screen:

```
<emoji> <VERDICT>
Why: <two lines, max>
Proof / gaps: <command → decisive output, per criterion; then Not verified: …>
Signals: <each observed signal with its location, or "none observed">
Next: <the rewritten brief, the model + effort to relaunch with and what to tell it, or the lower tier for next time>
Sizing: ran <model / effort> → <right-sized | next time model / effort>, because <evidence>
```
