# Example report

From a run on exile-forge's `swap-item` branch (78 files changed) just before it merged, 2026-11-22. Four of its thirteen rows, one per result that came up. No rule was breached in that run, so it has no `sent back` row.

## Still true

| Where | It said | The code says | Result |
| --- | --- | --- | --- |
| `GLOSSARY.md:186` | Advanced copy: "The only item text a player pastes into Exile Forge." | `packages/engine/src/candidate/read.ts:46-75` reads a candidate as an advanced copy (`Item Class:`) or as PoB item text (`Rarity:`). The glossary's own PoB item text entry (line 190) says so too. Decision 2026-11-16. | fixed |
| `docs/mvp.md:72` | Modules list: data, engine, PoB, web app. | `packages/parse` (`@exile-forge/parse`) is a workspace package the data, engine, pob and web packages all depend on, and it was not on the list. One line added. | fixed |
| `docs/mvp.md:72` | "the web app (React with Vite)" | `apps/web/package.json` has no React or Vite dependency. The app is a `Bun.serve` server (`apps/web/src/server.ts:29`) with plain `.ts` and `.html` files. Decision log 2026-11-07 still says "React + Vite", and no later decision replaces it. | ask: Did you drop React and Vite on purpose, or is the app behind the plan? Which should `mvp.md` and the 2026-11-07 log entry say? |
| `CODING_STANDARDS.md:62` | `bun run check` and `bun test` are green with the real pack built. | Dependencies are not installed and the real pack is not built. | unchecked: needs `bun install` and the pack |

- **Checked:** 11 files: `AGENTS.md`, `CLAUDE.md`, `GLOSSARY.md`, `docs/mvp.md`, `CODING_STANDARDS.md`, ADRs 0001 to 0005, the decision log. About 62 claims hold; 14 rules conform.
- **Proposed checks:** every workspace package under `packages/*` and `apps/*` appears in the `docs/mvp.md` Modules paragraph; no document names a framework that no `package.json` depends on; every path the documents cite exists.
- **Commit:** `aba3e6d` (`docs: still true`), 4 files.
