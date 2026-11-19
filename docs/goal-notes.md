# Goal notes

A goal that outlives one context (delegated builds, overnight runs, anything that must survive a compaction or a restart) keeps its tribal knowledge on disk, in `~/.local/state/chief-of-staff/<repo>-<goal>/notes.md`. The folder keeps its old name because `retro` and `matt-retro` read it. Every goal on a repo shares its `<repo>` prefix.

Read the notes at the start, on every wake and after every compaction. Update them on every state change, before you report it.

## Headings

- **Goal**: the goal in the user's words, and what done looks like.
- **In flight**: a first line `Lead: <the step you are on>`, then one line per piece of running work: what it is, its handle (task id, thread id, branch, PR url), and its **wake**, meaning what will tell you it changed.
- **Decisions**: operational choices, one line each, with the reason. A decision the user settles also goes to the repo's decision log.
- **Lessons**: anything learned once that should change how the next task runs.

## Lessons

A lesson is a waypoint. Its destination is the environment, chosen by kind:

- **Mechanical** (a fixed pattern, a banned API, a reserved name, a file location): a check, meaning a lint rule, a test, or a pre-commit script.
- **Judgement call** (consistency, design, a platform behaviour a reviewer must reason about): a rule in the code area's `CODING_STANDARDS.md`.
- **Tooling or process**: the script, project script or `AGENTS.md` it concerns.
- **About a skill or shared doc** (a brief that always needs a line, a tool's quirk): an edit to that skill or doc, proposed to the user, since they are shared.

When a lesson fits both a check and prose, build the check.

The **code area** is the folder whose `AGENTS.md`/`CLAUDE.md` governs the code (a subfolder can have its own). Its `CODING_STANDARDS.md` sits beside that file. When the file is missing, the first promotion creates it.

Before recording a lesson, search the code area's environment and the **sibling notes** (every other notes file for this repo: a `<repo>-*` folder, or notes citing the repo's path) for it:

- Already in the environment: drop it, with its copies in the sibling notes.
- Seen before, in this goal or another: it is a **second sighting**. Promote it now, as its own task or inside the current fix round. Once the promotion has landed, delete every copy from the notes, including the sibling notes.

When the goal is done, walk Lessons: promote each one, delete it, or keep it with a one-line reason the environment cannot hold it (a quota, a step only the user can take). Done when every remaining lesson carries that reason.
