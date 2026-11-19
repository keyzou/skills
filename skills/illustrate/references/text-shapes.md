# Text shapes

Monospace sketches that live in the reply as code blocks: cheap, copyable, and in the code's own vocabulary. Use real names from the codebase. Keep only the calls, files, props, states and boundaries the current question needs.

**Logic or an algorithm**: pseudocode.

```text
on(save)
  if content is unchanged
    return cached result
  write new content
  return fresh result
```

**Runtime control flow**: call tree.

```text
submitForm
  createSession
    persistPrompt
    launchAgent
  navigateToSession
```

**UI structure**: component tree, with the state and module boundaries that matter.

```tsx
<SessionPage> (apps/example/src/routes/session.tsx)
  useSessionEvents()
  <SessionToolbar>
    <RunSkillButton> (packages/ui)
```

**File responsibility, or a broad refactor**: shallow file tree.

```text
src/
├── commands/       # parses user actions
├── sessions/       # owns session state
└── transport/      # sends API requests
```

**What changes, when the surrounding shape already exists**: a `diff` of the shape. Match the diff to the topic (component tree, file tree, call tree, control flow).

```diff
 src/
 ├── commands/
+│   └── show-me.ts       # expands the slash command
 ├── sessions/
-└── transport.ts
+└── transport/
+    ├── client.ts
+    └── stream.ts
```

```diff
 submitForm
   createSession
     persistPrompt
+    expandSkillMention
     launchAgent
```

**The whole block**: when most of it is new, when cutting context would hide ownership or order, or when the user needs a copyable target.

```ts
function expandSkill(command: string): string {
  const skillName = command.slice(1)
  return `use the ${skillName} skill`
}
```

A sequence between more than 3 participants, or a state machine, outgrows text. Route it to the `diagram-design` skill.
