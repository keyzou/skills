# Excerpts: code, logs, terminal output

An excerpt replaces a paraphrase. The reader sees what the code or the system actually says, and can check it.

## Code

- Quote the real lines, headed by `path:line` so the reader can click through. Keep only the lines that carry the point, and mark cuts with `// …`.
- Show what changed with a `diff` block of the real change, not a rewritten version of it.
- Mark the key line with a trailing comment in the code's own syntax (`# ← the guard skips this case`). One marker per excerpt.

```ts
// src/sessions/store.ts:42
export function save(session: Session) {
  if (session.id === cached?.id) return cached   // ← returns stale data when fields changed
  // …
}
```

## Logs and terminal output

- Paste the real lines, copied from the command you ran, with the command on the first line as `$ cmd`.
- Trim to the lines that matter, and keep one line of context on each side. Replace a cut with `…`.
- Mark the key line with `◀` at the end of the line.
- Keep units and timestamps exactly as printed. They are the evidence.

```text
$ sensors | grep -E 'Tctl|fan'
Tctl:         +88.0°C   ◀
fan1:        3979 RPM
fan2:        3780 RPM
```

Several readings of the same metric over time make a trend. Chart them ([charts.md](charts.md)) instead of pasting the readings one after another.
