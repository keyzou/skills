# Agent skills

Skills and working rules for Claude Code, Codex and Pi, kept in one folder, `~/.agents`, and linked into each agent.

- `skills/`: one folder per skill. Skills from other repos are symlinks into `repos/`.
- `repos/`: those upstream repos, as git submodules pinned at the commit in use.
- `AGENTS.md`: shared working rules for the agents (how to ask, delegate, review, prove). Optional, see step 4.
- `bin/sync-skills`: links every skill into each agent's folder and keeps the links current.
- `githooks/`: reruns `sync-skills` after every pull, commit and checkout.

## Install

The scripts expect the repo at `~/.agents`.

1. Clone it with its submodules:

   ```sh
   git clone --recursive git@github.com:keyzou/skills.git ~/.agents
   ```

2. Turn on the hooks, once per clone:

   ```sh
   git -C ~/.agents config core.hooksPath githooks
   ```

3. Link the skills. See what it would do first, then run it:

   ```sh
   ~/.agents/bin/sync-skills --dry-run
   ~/.agents/bin/sync-skills
   ```

   - **Claude Code** gets a symlink per skill in `~/.claude/skills/`. A real folder you already have with the same name is kept.
   - **Codex and Pi** read `~/.agents/skills` themselves, so they need no links; `sync-skills` removes duplicates from `~/.codex/skills` and `~/.pi/agent/skills`.

4. Optional: use the shared working rules.

   - **Claude Code**: if you have no `~/.claude/CLAUDE.md`, link it with `ln -s ~/.agents/AGENTS.md ~/.claude/CLAUDE.md`; if you have one, add the line `@~/.agents/AGENTS.md` to it.
   - **Codex** has no imports, so `sync-skills` writes `~/.codex/AGENTS.md` from `AGENTS.md`. If you already have your own `~/.codex/AGENTS.md`, it is left alone; delete it and rerun `sync-skills` to switch.

5. Check that everything is in place: `~/.agents/bin/sync-skills --check --quiet` prints nothing and exits 0.

## Personal rules

Put rules that are yours only (your machine, your shell, your projects) in `~/.agents/AGENTS.local.md`. Git ignores it. Claude Code loads it through the last line of `AGENTS.md`, and skips it when the file does not exist. Codex gets it on the next `sync-skills` run: rerun it after each edit, since git does not see this file.

## Update

```sh
git -C ~/.agents pull --recurse-submodules
```

The hooks relink skills that were added or removed. To move an upstream source to its latest commit, run `git -C ~/.agents submodule update --remote repos/<name>` and commit the result.

## Add a skill

Create `skills/<name>/SKILL.md` and commit it; the post-commit hook links it. For a skill from another repo, add that repo under `repos/` with `git submodule add <url> repos/<name>`, then link it with `ln -s ../repos/<name>/skills/<skill> skills/<skill>`.

## Decision log (optional)

Some skills read a per-repo decision log. `bin/decisions-path` prints its path (in `~/.local/state/agents/decisions/`; `--archive` prints the path of its archive, which keeps replaced entries and is never loaded), and `hooks/decisions-context.sh` puts the log into context when a Claude Code session starts. Over 16 KB, the hook asks the agent to offer the `decisions` skill, which compacts the log after you approve its changes on a review page. It needs `jq`. To turn it on, add this to `~/.claude/settings.json`:

```json
{
  "hooks": {
    "SessionStart": [
      { "hooks": [{ "type": "command", "command": "bash ~/.agents/hooks/decisions-context.sh", "timeout": 10 }] }
    ]
  }
}
```

## Skills and tools with extra requirements

| What | Needs |
|---|---|
| `illustrate` | Node, Playwright (installed with mise as `npm:playwright`), `/usr/bin/chromium`, ffmpeg |
| `watch` | yt-dlp, ffmpeg; a `GEMINI_API_KEY` for its Gemini engine |
| `2password` | the 1Password CLI, `op` |
| `omarchy`, `diagnose-crash` | an Omarchy machine; elsewhere they are skipped |
| `bin/serve` | systemd user units and Tailscale |
| `bin/heavy` | Linux with systemd user units |
| `bin/t3-runs` | T3 Code |
