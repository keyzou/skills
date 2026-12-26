# Skill updates

## 2026-12-26

Six installed skills changed since the December 17 sync. No top-level skills were added or removed.

### Everyday workflow

- **[Wizard](https://github.com/mattpocock/skills/commit/349eb10)** asks again if you press Enter on a saved `.env` value it cannot decode. Previously that could erase the value. Enter still keeps readable values, including secrets.
- **[Domain modeling](https://github.com/mattpocock/skills/commit/9ea1c1c)** now qualifies ambiguous nouns within a single context. For example, use “Message Action” when “Action” could refer to two different things. Separate contexts can still use the short form.
- **[Find skills](https://github.com/vercel-labs/skills/compare/38ba4fc...d466dd7)** checks audit results and asks for confirmation of the skill and installation scope. It explains how to check for updates, update one skill, and spot when the CLI could overwrite local edits.

### Design

- **[Taste 2.5.1 → 2.6](https://github.com/Leonxlnx/taste-skill/compare/952435f6...033b4aa6)** adds a dashboard workflow and tools to choose a layout from the brief and check it at different screen sizes. Full sites default to at least eight sections unless you ask for fewer. Existing 2.5 kit builds with an active finish check keep the previous workflow.
- **[Diagram Design](https://github.com/cathrynlavery/diagram-design/compare/1b8ff2d...aadb033)** adds route strips on timelines and repeated labels on long swimlanes. Architecture diagrams now require evidence from the code. MCP exports stop when checks fail. Issue drafts stay offline unless you request a duplicate search or submission.
- **[Impeccable 4.13.19 → 4.13.21](https://github.com/pbakaus/impeccable/compare/skill-v4.13.19...skill-v4.13.21)** adds alignment and optical checks to critiques, covers Turkish and Azerbaijani text casing, and fixes Windows checksum verification when MSYS2 is on the path. The bundled launcher now selects engine 0.1.56.

### What stayed local

- All 25 Matt Pocock entries were checked against [688f28b](https://github.com/mattpocock/skills/tree/688f28b). Upstream left the customized skills unchanged, so the local versions of `grilling`, `implement-spec`, `to-spec`, `to-tickets`, `retro` and its `matt-retro` alias stay intact.
- The private diagram style guide stays outside Git. `watch` keeps its local CPU dependency pin. Impeccable keeps Windows line endings.
- [tstack](https://github.com/t3dotgg/tstack/tree/b4260d8), Emil, Interface Design and Vercel Agent Skills were already current. [Cursor Plugins](https://github.com/cursor/plugins/compare/21fd23b1...3f7f415a) advanced without changes to the linked `reframe` skill. The installed `show-me` and `cross-critique` copies still match upstream.
