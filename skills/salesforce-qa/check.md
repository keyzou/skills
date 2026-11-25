# Check: verify a feedback or a bug report

Someone reports what they saw (a client's feedback, a ticket, a message). You find out, on screen, whether the app does what they say, and bring back the evidence: who, where, which steps, what the screen showed.

## Steps

1. **Claims.** Split the report into claims, one testable statement each: as which user (or profile), on which record or page, doing what, they saw what, and expected what. A part you cannot turn into a claim goes to `needs info` with the question that would. A detail the report leaves out (which record, which option chosen): play the most likely case, write the guess into the steps, and list the question for the reporter under the table.
2. **Context.** Find the record (by name, SOQL), the user to play (the reporter, or a user with the same profile and permissions), and the version deployed (the org stamp, the README's command). Write data only in a sandbox, with test data you create and delete (`SKILL.md` › Data).
3. **Reproduce** each claim on screen in `./explore.sh` (`SKILL.md` › Sessions), as that user, following their steps. Film when the task asks or when the claim is about a sequence (`pass.md` › Filming, with a chapter per step of the claim). Screenshot the moment that settles the claim, named `<claim>-<short>.png`. A report that says it happens sometimes gets three attempts, each varying one guessed detail (another record, a new person instead of an existing one).
4. **Verdict** per claim:

| Verdict | When |
|---|---|
| confirmed | The screen shows what the report says. Give the smallest steps that reproduce it. |
| not reproduced | You followed the same steps, as the same kind of user, on the same kind of record, and the app behaves as expected. Say exactly what you did: a negative carries the same evidence as a positive. |
| different | Something is wrong, but not what the report says: describe what is. |
| needs info | You cannot reproduce without an answer (which record, which user, which device); ask it. |
| blocked | An access or a tool stopped you before the claim's steps; name it and quote its message. |

5. **Coverage.** For a confirmed claim, name the recette scenario that covers it (REC-ID), if one does. A covered claim with a green replay means the replay misses it: say which check it lacks.

## Report

One table: claim | as user | steps | observed (exact on-screen texts, record numbers) | verdict | evidence (screenshot, video, timestamp in the video). Then the data created and its cleanup, and the org stamp. Write the report in the reporter's language when it goes back to them.
