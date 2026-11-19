---
name: project-brief
description: Write a visual brief that explains a project to a junior or a senior developer: what it is, where it's at, its milestones, how it's built.
disable-model-invocation: true
argument-hint: "Who is the brief for: a junior or a senior?"
---

A **brief** is one visual page that gets a new **reader** up to speed on a project: what it is for, where it's at, where it's going, and how it's built. Each brief is written for one reader, a junior or a senior, and every section earns its place by what that reader does next.

Every fact on the page is **sourced**: tag it `doc`, `code` or `inferred`, and link code to one pinned commit.

## 1. Read the project

Fetch the remote and read the default branch's head (`origin/main`): a local checkout can be weeks behind. Pin that commit; every link and claim on the page refers to it. Snapshot it outside the repo (`git archive origin/main | tar -x -C <dir>`) so you can read and test it as it was.

Read the README and agent docs (`AGENTS.md`, `CLAUDE.md`), the docs folder, the decision records (ADRs), the roadmap or milestones, the last few weeks of merged and open PRs, the code's entry points and top-level structure, and the tests. When the project depends on a sibling repo, read the part of it this project touches.

Done when you can write each of these, with its source:

- the project's goal in one sentence, and the change of approach if one is under way;
- the milestones, each built, in progress or not started;
- the main modules and how they connect;
- the one to three flows that matter most, step by step through the code;
- every place the docs and the code disagree.

A status claim ("built", "works", "tested") rests on something you observed: a merged PR, or a test you ran on the snapshot. Otherwise write "not checked".

## 2. Ask

One message, at most three questions, each with your guess so the user can answer "go":

1. Who reads it, a junior or a senior, and what should they be able to do afterwards? For a junior, also: who they ask, where tickets live, how they get access. The repo can't tell you these.
2. Are these the milestones, and is this where the project is? Show your list.
3. A one-off, or kept up to date? What stays out (secrets, client names, figures)?

Done when the user has answered or said go.

## 3. Write

Open the reader's section list: [junior.md](junior.md) for the **tour**, [senior.md](senior.md) for the **map**. Both briefs open with the same three sections:

- **In one screen**: what the project does and for whom, the change of approach if one is under way, and status pills (built, in progress, not started).
- **Where it's at**: the milestones on a timeline, the current one marked, each with its exit criterion.
- **How it's built**: one architecture diagram of at most 9 boxes.

Make each diagram with the `diagram-design` skill. Use the project's own look: a saved profile in `~/.diagram-design/profiles/` (one per company or course), its CSS or design tokens, a `.diagram-design` marker, or its company's website. A personal project takes its own look, never a company's.

Writing rules:

- Define every term outside the reader's baseline at its first use. That includes labels the project or you coined: ticket ids, ADR numbers, "Seam 3".
- Keep it a 15-minute read, about 2,500 words. Cut by what the reader does next.
- Put each code link beside the claim it supports, written `[[path:line|label]]`; the check script expands it.

Write the page as `.html` in the scratchpad or `$TMPDIR`, outside the repo.

Done when every section on the reader's list is written, or dropped with the reason stated to the user.

## 4. Check

Write `terms.json`: `baseline`, the terms the reader already knows (from step 2), and `terms`, each piece of jargon on the page mapped to the regexes that count as a use of it. Mark each definition in the page with `<dfn>`. Then run:

```sh
python3 <this skill's folder>/scripts/check_brief.py page.src.html --repo <snapshot> --base <blob URL at the pinned commit> --terms terms.json --out page.html
```

It expands the links, fails on any whose file or line is missing at the commit, and lists each term used before its definition. Fix the page until it reports nothing.

Then the **coverage test**: give a fresh subagent only `page.html` and the rule to read nothing else, with five questions the reader should answer after reading (from step 2's "able to do"), plus one whose answer is absent from the page. Check every answer against the code. A wrong answer, or a right one the page doesn't support, is a fix to the page. A model can't feign a junior's ignorance, so this tests coverage and accuracy; the vocabulary check covers jargon.

Look at the rendered page once, light and dark, desktop and phone width: `<this skill's folder>/scripts/shoot.sh page.html <out dir>` writes it in slices short enough to read.

Done when the script is clean, every coverage answer is right and comes from the page, and the trap question gets "not on the page".

## 5. Publish

Publish `page.html` with the Artifact tool. It starts private: tell the user that readers need it shared with them. For a brief kept up to date, republish to the same URL when the default branch moves, with a short "since the last version" box at the top.
