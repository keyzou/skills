---
name: salesforce-qa
description: Salesforce QA in a browser. Use to check a feedback or bug report on screen (screenshots, video), to film a demo proving a flow works end to end, to play a recette scenario as an agent pass, to write its replay (a Playwright test), or to triage a red replay.
---

# Salesforce QA

Five jobs; read the file of the one you are doing:

- **Check**: verify what a feedback, a ticket or a bug report claims, on screen, with screenshots or video: [check.md](check.md).
- **Demo**: prove to the builder that a flow works by filming it live, from the user's action to its effect in every system it reaches: [demo.md](demo.md).

The other three act on a recette **scenario**, a numbered list of steps with expected results in the repo's recette files:

- **Pass**: play a scenario in the browser, as an agent, and report what the screen shows: [pass.md](pass.md).
- **Replay**: write the scenario's replay, a Playwright test that plays it unattended: [replay.md](replay.md).
- **Triage**: a replay went red; decide whether the app or the replay is wrong: [triage.md](triage.md).

A feature is finished when each scenario it touches has a green replay. The full recette runs the replays (`npx playwright test` in the replays folder) and triages the red ones.

## Écart

An **écart** is a step whose text and the screen disagree while the behaviour looks right. It names its cause: `scénario` (the step's text is stale or wrong: give the corrected text), `données` (the data the step assumes is missing), `outil` (the browser could not show it). The human settles each écart: the scenario text changes, or it becomes a KO. Strictness is the step's text: a section, column or label the step does not mention is no écart; a label the step quotes and the screen spells differently is an écart `scénario`.

## Project facts

The task names the org and the users; the repo's QA or recette README (its `AGENTS.md`/`CLAUDE.md` names it) gives the rest: the org aliases and what each is for, the users and what each plays, the data scripts, the scenario files, the replays folder and the command that stamps the org state. Read it first.

The tools live in a replays folder: the repo's own, or for a repo without one a copy of this skill's `template/` in a scratch folder (`npm install`, set `org` in `harness/project.ts`). `SF_ORG=<alias>` points either at another org.

## Sessions

- **The Salesforce browser is `./explore.sh`** (playwright-cli), for every job: it alone can take the `sf` login, and it screenshots (`screenshot`) and films (`video-start`). A preview pane or other browser tool the session offers opens at the Salesforce login screen.
- **Which org** is the task's or the README's choice, and the address bar confirms it. A sandbox takes writes: test data, a step's own edits, Login As. Production is read-only (look, screenshot, film), and only with the go the repo's rules ask for; Login As in production also needs that go. The replay harness refuses production outright: replays write.
- **Admin** is the `sf` CLI user. `./explore.sh -s=<session> login` opens a browser on a fresh admin session. The frontdoor URL behind it carries a one-time token: `login` fetches it and masks it in the output, so you never print it, never `goto` it yourself, and never read the page URL while the login redirect runs.
- **Other users** (a recette user, the user who sent a feedback, or one with the same profile) are reached with Login As from the admin session, in the same tab: `<origin>/servlet/servlet.su?oid=<Organization Id>&suorgadminid=<User Id>&retURL=%2Flightning%2Fpage%2Fhome&targetURL=%2Flightning%2Fpage%2Fhome` (both Ids by SOQL; the org needs "Administrators Can Log in as Any User"). The banner « Connecté en tant que <Name> » shows on record pages: check it before each step that user plays. Its link « Se déconnecter en tant que <Name> » returns to the admin. In a replay: `sf.loginAs(name)`, `sf.expectLoggedInAs(name)`, `sf.backToAdmin()`. Login As sometimes stays silently on the admin session or lands on a Classic « Privilèges insuffisants » page; `sf.loginAs` checks the banner on a record page and retries from a fresh admin session.
- One named browser session per agent, closed at the end (`./explore.sh -s=<session> close`).

## Reading Lightning

- Locate by role and accessible name. Playwright locators and playwright-cli snapshots pierce Lightning's shadow DOM. `./explore.sh generate-locator <ref>` turns a snapshot ref into the locator a replay uses.
- Headings and card titles may render in capitals: match case-insensitively.
- Related lists and lower cards load when scrolled into view. Scroll a section into view before reading it, and assert an absence only once a later section that is always present has loaded.
- Some texts have hidden duplicates (a formatted name, a record number): use the role link or heading.
- Grid column headers can measure zero height: read a column through its sort button (« Trier par : <colonne> »).
- Setup pages may open in a new tab: navigate the same tab to the Setup URL instead. Some Setup content (a field's detail page) renders in an iframe: `page.frameLocator('iframe[title]')`. Setup quick search filters on Enter.
- An absent action: open the header's actions menu first, then count `getByText('<action>', { exact: true })` (text matches whatever role the action would have).
- A save can refresh late: look again after 5 s, then 15 s, before calling something missing.
- A position check (one field below another, same column) polls the bounding boxes (`expect.poll`): the layout keeps moving after the first paint.
- A report chart on a record page shows a cached snapshot, stamped « Depuis : <heure> ». Refresh it with the button inside its own card (several cards have an « Actualiser » button), then read it only once that time is later than the save under test.
- Quote labels as the screen shows them (« Historique Compte personnel », « Adresse postale »), never from memory of standard Salesforce.

## Data

- Test data is created and deleted by script (anonymous Apex through `sf apex run`, or a replay's `beforeAll`/`afterAll`), named so it reads as test data (`RECETTE …`), and checked gone by SOQL at the end. Demo data is read, and changed only where a step says so.
- SOQL is a separate check: it prepares a step (find an Id) or confirms after the screen did. A step seen only through SOQL is not OK.
- Record the org stamp (the README's command) at the start of every job. Jobs that write the same records run one after another.

## playwright-cli

Run it through `./explore.sh` in the replays folder: same Chromium as the replays, headless, 1280×800, with `--config` placed where the CLI reads it. Its own guide is `node_modules/@playwright/cli/skills/playwright-cli/SKILL.md`; read it once per session. `snapshot` writes a `.yml` file that `find <text>` searches. `goto` takes a full URL (`<origin>/lightning/r/Account/<Id>/view`).
