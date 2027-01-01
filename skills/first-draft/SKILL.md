---
name: first-draft
description: "Experimental mode for one feature: build a first draft the user tries, iterate on their remarks, then review and merge, and run the heavy proof after the merge."
disable-model-invocation: true
argument-hint: "The feature: a request, a spec or its tickets"
---

An experimental order for building one feature. The user tries a **first draft** before anything is proven at length, their agreement on it is the go for the merge, and the **heavy proof** runs after the merge, in the background.

Why: on one project, 28 of 72 reworks after acceptance came from information that arrived once someone saw the feature, against 13 from build defects (2026-12-06). The user's time goes to trying the feature; everything else runs without them.

- The **first draft** is the feature working end to end on its **main path**, on the user's real data or a copy, where they can try it.
- The **fast proof** is the tests that exercise the code you changed below the screen (unit tests, API tests, on Salesforce the Apex tests of the changed packages), plus the repo's commit checks.
- The **heavy proof** is every proof that drives a screen, every suite wider than the code you changed, and every step the repo's docs name acceptance, recette, non-regression or end of block.

This mode replaces `AGENTS.md` › Route for this feature, and it moves two things: when the heavy proof is written and run, and what waits for the user. Where the repo's docs put a heavy proof before the merge or in the PR, it comes at step 6 instead. A check a tool runs by itself (the tests inside a deploy script, CI on the PR) stays where it is. Every other rule of the repo stands, its tracker, its branches, its delivery scripts and its gates before production among them.

The run keeps **notes**: read `~/.agents/docs/goal-notes.md` before step 1. The notes add four headings after Goal: **Try list**, **Left out**, **Agreed** and **Times**. Times holds one dated line per event, written from `date -Is` when it happens: `invoked` (now), each `showing`, `agreed`, `merged`, each heavy proof's result (`green`, or `red` with its triage), `heavy_proof_done`.

## 1. Frame

From the argument and the repo, write the notes, then send the user one message with:

- the **try list**: the main path as three to five actions the user will perform;
- the **left out** list: what the draft will not handle yet (error paths, permissions, unusual inputs, existing data to carry over, texts);
- each *ask* (`AGENTS.md` › Questions and decisions) with your recommendation.

Go on to step 2 in the same turn and build each *ask* on your recommendation: the showing puts it in front of the user. Three kinds of *ask* wait for their answer instead: a fact or an access the draft cannot be built without, an irreversible or outward-facing action, and a choice that changes who the feature is for, its goal or its kind.

## 2. Draft

Build the try list on one branch from the default branch tip, with its ticket where the repo wants one per change, yourself or with implementers sized as *Build* (`AGENTS.md` › Delegating). Each rule the draft implements gets its fast proof. Review and the heavy proof come later.

Serve the draft where the user will try it, the way `AGENTS.md` › Proof and the repo's docs say. Then play the try list once on what is served, yourself or through a *Drive* task, as a pass that writes no test.

Done when every action of the try list worked on the served draft in that pass.

## 3. Showing

Your message opens with where to try the draft (the URL, or the org and how to log in) and the commit served, then the try list, the left out list and the *asks* you built on your recommendation. The place stays reserved for this run until the merge: a sandbox taken from a pool stays taken, and while the user tries a showing it holds that showing's commit.

End the turn. This is the mode's planned stop.

## 4. Rounds

An answer that carries a remark opens a round; an answer without one is the **agreement**. In a round, each remark becomes one of:

- a row under Agreed (what they did → what they expect);
- an item moved out of Left out;
- when it widens the feature, a new action of the try list or a **follow-up** ticket in the repo's tracker, your choice, named in the showing.

Change the draft, run the fast proof, play the changed actions once, and show again with only what changed.

The agreement settles the *asks* the showings listed, and it is the user's go for the merge of step 5, whatever the size of the change.

## 5. Finish and merge

From the agreement to the merge, stop only for an *ask* or for a showing: when finishing or the review changes an Agreed row or an action of the try list, go back to step 3 with that change alone.

1. Settle every Left out item: build it when the feature cannot be used without it, and file the others as follow-up tickets, each with its reason.
2. Give every action of the try list, every Agreed row and every item you built its fast proof, and write the test's name beside it. One that only a screen shows is marked `screen` instead: play it once when no pass has played it, and that pass stands for it until step 6.
3. Run *Review* (`AGENTS.md` › Delegating).
4. Write the change up where `AGENTS.md` › Route lands a *direct* change: the commit message, or the PR body when it lands through one. It carries the Agreed table, what you built after the agreement, the follow-up list, and one line saying the heavy proof runs after the merge.
5. Land it that way once the review has ended and the fast proof is green: this is the **merge** in the rest of this skill. One that deploys to production waits for its own go (`AGENTS.md` › Route). Then free the place the draft was served on.

Done when the change is on the default branch and the notes name every Left out item as built or as a ticket.

## 6. Heavy proof

On the merge commit, start in the background every heavy proof that applies to the change: the repo's wide suites, the acceptance step its docs name, and one short screen test, written now, for each screen a `screen` mark touches. Each is a task sized per `AGENTS.md` › Delegating, in its own worktree, with its In flight line and its wake in the notes. A task that writes or repairs a test lands it as a *direct* change whose proof is the fast proof and that test.

Tell the user in one line that the feature is merged and the heavy proof is running, then end the turn: each completion wakes you.

Triage each red result, and write it in Times:

- a fault of the test or of the environment is repaired, and the proof reruns;
- a defect of the feature becomes a follow-up ticket with the failing output. A fix agent takes it as a *direct* route whose proof is the fast proof and the proof that went red; a fix that is a *block* or needs an *ask* stays a ticket for the user.

A change of this step that `AGENTS.md` › Route keeps for the user (a PR's size, a deploy to production) waits for their go.

Done when every heavy proof has run, every fix agent has finished, and every red is repaired, fixed and merged, or a ticket or a waiting change the report hands to the user.

## 7. Report

One message: the merged commit or PR, each follow-up ticket with its state, each change waiting for the user's go, and what they have left to decide.

Then append one JSON line to `~/.local/state/agents/first-draft/runs.jsonl`, so the experiment can be compared with the usual route:

- `repo`, `feature`, `branch`, `pr` (the merged commit's SHA when there was no PR);
- from Times: `invoked`, `first_showing`, `agreed`, `merged`, `heavy_proof_done`;
- counted from the notes: `showings`, `agreed_rows`, `left_out_built`, `follow_ups` (every ticket filed in steps 4 to 6), `heavy_reds`, `heavy_defects` (the reds that were defects of the feature).
