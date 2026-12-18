---
name: implement-spec
description: "Build a spec and its tickets on one integration branch, with delegated implementers and cross-family review."
disable-model-invocation: true
---

You have a spec and the tickets that implement it, in the issue tracker the repo's `AGENTS.md` names. If it names none, tell the user to run `/setup-matt-pocock-skills`.

The goal is the whole spec built on one **integration branch**. Every ticket is reviewed and resolved the way the issue tracker closes work.

You are the **lead**: you plan, brief, adjudicate, merge and keep the notes. Implementer subagents write the code. Keep your context for judgement, and read code only as far as a brief or a merge needs.

The run outlives your context, so it keeps **notes**: read `~/.agents/docs/goal-notes.md` before step 1. The notes add a **Task graph** heading after Goal.

The tickets are not a list of steps. They are a **task graph** with blocking relationships, so there is always a **frontier**: the unbuilt tickets whose blockers are all merged.

Talk to subagents through **context pointers**: the spec, tickets, notes, exploration notes, commits. A brief names what to read, and never restates it. Delegate all hands-on work, including debugging, to subagents, each started with a fresh context window.

## Steps

### 1. Bearings

On invocation, on every wake (an implementer finishing, a PR event), after every compaction and after every host restart:

1. Read the notes. If none exist, create them, with the Goal taken from the invocation.
2. Reconcile against live state each In flight line whose wake fired, plus everything a wake doesn't cover: the integration branch, a merge you may have left half done, the PR. A task still running keeps its line until its completion notice; after a host restart, check it too (item 3).
3. After a host restart (T3 Code's server restarting mid-run): background shells are gone, while delegates keep running and may have dropped a step. Read `task_status` for each delegate an In flight line names. Leave a working one alone. Steer one that ended or went idle short of its final report back to its brief (`t3_thread_send`, mode auto) and write the handle it returns into its line. Rerun each background shell an In flight line names.
4. Send each finished implementer to step 4.

Done when every line you reconciled carries a state you observed this turn, and every delegate or shell a restart stopped is running again.

### 2. Plan

On the first invocation:

1. Read the spec and tickets. Write the task graph and frontier into the notes, with each blocking edge and where it came from.
2. Take out of the frontier every ticket already being built elsewhere. Look for an open PR or branch that names it, and for a sibling goal's In flight line. Record each one as an edge on that work, and ask the user whether to merge that work into the integration branch or wait for it to reach the default branch.
3. (optional) Run an **exploration subagent** for the codebase files or external docs the tickets need. It saves markdown notes outside the repo, and their path goes into your notes so implementers can read them.
4. In your own checkout (the lead's worktree, not the user's main clone), create the integration branch from the default branch tip, run the repo's worktree setup, and run the full suite to get a green baseline. Implementer worktrees start from your checkout's commit, so keep it on the integration branch tip while they run.
5. Settle each choice a ticket leaves to its implementer that would change another ticket's shape: ask the user, or take it, per `AGENTS.md` › Questions and decisions.
6. Look for environment improvements. Each becomes an **environment ticket**: kept in the notes rather than the tracker, on the frontier with no blockers, and built, reviewed and merged like any ticket. Candidates:
   - what the spec reveals: a check, a coding standard, a setup step every worktree repeats, a log or test database the implementers will need;
   - every lesson seen in two goals' notes (a copy marked carried is not a sighting).

   A lesson that comes back while its environment ticket is queued rides on that ticket.

### 3. Dispatch

For each frontier ticket not already in flight, run a fresh implementer subagent in the background, in its own worktree on its own branch, sized per `AGENTS.md` › Delegating. Write its In flight line before it starts, and add the handle once you have it.

The brief points at the spec, the ticket, the notes and the exploration notes. It carries the ticket's acceptance rows, from the spec's table and the ticket's own; these rows are the one thing a brief copies in. It asks the implementer to:

- confirm its worktree starts from the integration branch tip, reset onto it if not, and run the repo's worktree setup;
- build the ticket with the `tdd` skill, committing after each row that passes;
- merge the integration branch tip into its branch and run the full suite;
- stop with `needs-decision`, before review, when a row is a guess or a choice the spec leaves open would change its shape;
- run *Review* as `AGENTS.md` › Delegating says, Gemini fallback included. The brief names one thing in place of `sol-loop`'s own rules: the base is the integration branch SHA it merged;
- stop short of pushing. The final message's first line is `done | blocked | needs-decision`, followed by the branch, the head SHA, the integration SHA it merged, a status per acceptance row, any change the spec or ticket text needs, the follow-up list, and the review's ledger.

### 4. Adjudicate

On each finished implementer:

1. Check its report against git: the head SHA exists, and it contains the integration SHA it names. From here on, use the SHA rather than the branch name, which the harness may rename.
2. Record its decisions, and make the changes it reports to the spec or ticket text in the tracker. A finding class that should change how the next ticket runs is a **lesson** (see the notes doc). A nit is not.
3. Settle a `needs-decision` first: ask the user, or take it, per `AGENTS.md` › Questions and decisions.
4. Send the following to a **fix implementer**: the settled decision, a lesson's **second sighting** (its promotion lands on the same branch, before merge), or an overruled finding you rule against the builder. The fix implementer runs `git switch -c <branch>-r<N> <head SHA>`, fixes, and runs *Review* from the integration SHA when the ticket stopped before its review, or one review round on `<head SHA>..HEAD` otherwise; a doc-only fix needs no round.
5. Rows checked on a page or in an app go to a Drive task (`AGENTS.md` › Delegating), once the review has ended. Its brief starts with `git switch --detach <head SHA>` and the repo's worktree setup.
6. When the ticket is `done`, its review has ended, every row passes, and no promotion is pending: go to step 5.

### 5. Merge

1. Merge the head SHA into the integration branch with `--no-ff`. Do it yourself when the merge is clean, and hand it to a merger subagent when it conflicts.
2. Run the repo's worktree setup, then the full suite on the merged tip, with no other suite running.
3. Push the integration branch. After the first merge, if the issue tracker closes work through PRs (check the repo's `AGENTS.md`, or how earlier specs shipped) or the user asked for one, open a draft PR marked as closing the spec and tickets.
4. Drop the ticket's In flight line. Once a promotion has merged, delete its lesson's copies from every notes file.
5. The first merged ticket that makes a screen or a page work is the **first showing**: put its URL or a capture in your turn-end message, for the user to show whoever will use it.
6. If the frontier changed, go back to step 3.

### 6. Turn end

Each In flight line names a live wake. A line nothing will wake is **blind**: arm a wake for it, finish it, or hand it to the user. Done when nothing is blind. Then end the turn and let the completion notice wake you.

Your message to the user is short: what changed, and any decision they owe.

### 7. Finish

Once every ticket is merged:

1. Run the `code-review` skill on the integration branch, with the *Judge* ruling its findings, and fix every `fix-now` one in a single fresh implementer that ends with one review round.
2. Fact-check the documents: one implementer reads `~/.agents/skills/still-true/SKILL.md` and runs it on the integration branch. Its commit lands on the branch and its table goes in the PR description. Each `sent back` row becomes a fix that ends with one review round; each `ask` row goes to the user in your message.
3. Run the acceptance step the repo's `AGENTS.md` names, if it names one (for example: write or update the replay of each recette scenario the spec touches), on the integration tip, as a Drive task. Its result goes in the PR description; a red result is adjudicated like a ticket.
4. If a draft PR exists, rewrite its body (keeping the closing references, the fact-check table and the acceptance result, and adding the follow-up lists of the tickets and of the code review), comment the code review's reports on it and mark it ready for review. Otherwise, resolve each ticket the way the issue tracker closes work, and report the integration branch.
5. Walk the Lessons, as the notes doc's last section says.
6. Remove each implementer worktree whose branch is merged and whose status is clean. List the others for the user.

Done when every ticket is resolved, no In flight line remains, and every remaining lesson carries its reason.
