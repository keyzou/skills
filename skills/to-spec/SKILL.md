---
name: to-spec
description: "Turn the current conversation into a spec and publish it to the project issue tracker: no interview, just synthesis of what you've already discussed."
disable-model-invocation: true
---

This skill takes the current conversation context and codebase understanding and produces a spec. Do NOT interview the user; just synthesize what you already know.

The issue tracker and triage label vocabulary should have been provided to you. If not, tell the user to run `/setup-matt-pocock-skills`.

## Process

1. Explore the repo to understand the current state of the codebase, if you haven't already. Use the project's domain glossary vocabulary throughout the spec, and respect any ADRs in the area you're touching.

2. Sketch out the seams at which you're going to test the feature. Existing seams should be preferred to new ones. Use the highest seam possible. If new seams are needed, propose them at the highest point you can. The fewer seams across the codebase, the better - the ideal number is one.

Name the seams in your message and go on to step 3 in the same turn. A seam that would be costly to move once tests rest on it is an *ask* (`AGENTS.md` › Questions and decisions).

3. Write the spec using the template below. Done: every rule that recognises or emits a format has its sample in the acceptance table or its line in Open Questions. Then publish it to the project issue tracker. Apply the `ready-for-agent` triage label - no need for additional triage.

<spec-template>

## Problem Statement

The problem that the user is facing, from the user's perspective.

## Solution

The solution to the problem, from the user's perspective.

## User Stories

A LONG, numbered list of user stories. Each user story should be in the format of:

1. As an <actor>, I want a <feature>, so that <benefit>

<user-story-example>
1. As a mobile bank customer, I want to see balance on my accounts, so that I can make better informed decisions about my spending
</user-story-example>

This list of user stories should be extremely extensive and cover all aspects of the feature.

## Implementation Decisions

A list of implementation decisions that were made. This can include:

- The modules that will be built/modified
- The interfaces of those modules that will be modified
- Technical clarifications from the developer
- Architectural decisions
- Schema changes
- API contracts
- Specific interactions

Describe modules and interfaces in prose: file paths and code go stale quickly. Two things go in literally:

- A prototype snippet that encodes a decision more precisely than prose can (state machine, reducer, schema, type shape), trimmed to the decision-rich parts and noted as coming from a prototype.
- A **sample** for every rule that recognises or emits a format (pasted text, a file line, a payload): one literal input or output with its source (a datamined file, a captured real input, an external issue), or the name of a test-data item that contains it. A rule with no sourced sample goes to Open Questions.

When several rules can apply to the same input, state which one wins.

## Testing Decisions

A list of testing decisions that were made. Include:

- A description of what makes a good test (only test external behavior, not implementation details)
- Which modules will be tested
- Prior art for the tests (i.e. similar types of tests in the codebase)
- An **acceptance table**: one row per behaviour the spec promises, as sample input → expected result → test name. Every sample from Implementation Decisions appears in a row. The build brief and the review check against this table.

## Open Questions

Each format or behaviour the spec states without a sourced sample, or settled by a guess: what is unknown, and what would settle it (a capture, a datamine lookup, a question to the user). Write "None" when there is none.

## Out of Scope

A description of the things that are out of scope for this spec.

## Further Notes

Any further notes about the feature.

</spec-template>
