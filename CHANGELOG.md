# Skill updates

## 2027-01-01

Five Emil Kowalski animation skills are gone: upstream merged them into `emil-design-eng` and `improve-animations`. Five other installed skills and eleven from Emil's repo changed since December 26.

### Animation skills merged

[Emil's 2.0](https://github.com/emilkowalski/skills/compare/82d613b...68bb9f8) folds the single-purpose animation skills into two. The old commands no longer exist:

| Before | Now |
|---|---|
| `/animate` | `/emil-design-eng` |
| `/review-animations` | `/improve-animations review` |
| `/find-animation-opportunities` | `/improve-animations find` |
| `/remove-animations` | `/improve-animations remove` |
| `/animation-performance` | `/improve-animations performance` |

`/improve-animations` also gains `interrupt`, which fixes motion that jumps or ignores clicks when interrupted halfway. The gesture recipes now let a flick back cancel a dismiss, and the Expo press recipe no longer crashes on Reanimated 4.

### Everyday workflow

- **[Implement](https://github.com/mattpocock/skills/commit/a4351dd)** now calls `tdd` before every behaviour change. Before, it did so "where possible, at pre-agreed seams".
- **[Improve codebase architecture](https://github.com/mattpocock/skills/commit/7abba51)** renders its Mermaid report at Mermaid's default strict security level.
- **[Find skills](https://github.com/vercel-labs/skills/commit/69d7363)** must show the available updates and get your confirmation before it updates a skill.

### Design

- **[Impeccable 4.13.21 → 4.13.22](https://github.com/pbakaus/impeccable/compare/skill-v4.13.21...skill-v4.13.22)** writes critiques in plain words, with every finding and its scores in the chat; finding IDs and severity codes move to the saved report. A design with an open P0 or P1 issue can no longer be rated Good. 4.13.23 is still a beta and was skipped.
- **[Diagram Design](https://github.com/cathrynlavery/diagram-design/compare/aadb033...d11bed3)** adds punch cards and context maps. Its importers and exporters reject crafted files, and PNG and PDF exports only load Google Fonts from the network.

### What stayed local

- All 25 Matt Pocock entries were checked against [558baad](https://github.com/mattpocock/skills/tree/558baad). Upstream left the customized skills (`grilling`, `implement-spec`, `to-spec`, `to-tickets`, `retro`) unchanged, so the local versions stay intact.
- The private diagram style guide stays outside Git. The `watch` sources match upstream 0.3.2 apart from the local CPU dependency pin.
- tstack, Taste, Interface Design and Vercel Agent Skills were already current. [Cursor Plugins](https://github.com/cursor/plugins/compare/3f7f415a...6806285b) advanced without changes to `reframe`.
- New upstream skills were not installed: `find-me-a-prompt` (Emil).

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
