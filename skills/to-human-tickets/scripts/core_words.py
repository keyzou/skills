#!/usr/bin/env python3
"""Count the core words of a ticket written with the to-human-tickets template.

Usage: python3 core_words.py <ticket.md> [--show]

The core is what a ticket's word limit applies to. This script is its definition;
`--show` prints the text it counted, one paragraph per line, so you can see
what each rule removed.

Left out:
- refreshers: a blockquote paragraph whose first line starts with
  `> **Refresher`, and a `+++ Refresher ...` collapsible up to its closing `+++`;
- fenced code blocks, and a line holding only an inline-code `path:line`
  (or a link to one) directly above a fence;
- captions: a paragraph wrapped whole in `_..._` or `*...*`;
- images with their alt text, headings, HTML comments, bare URLs;
- bullet, number and checkbox markers;
- link labels that name a location: a label holding a file path, a
  `name:line`, an issue or pull request number (`#12`), a commit hash, or
  starting with row, line, section, story, issue, PR, commit or ADR.
  Any other link label is prose and counts.

Counted: every other whitespace-separated token that contains a letter or a
digit, inline code and Settled lines included. `⚠️`, `[…]`, `—` and stray
punctuation are not words.
"""
import re
import sys

LOCATION = re.compile(
    r"""(
        [\w./-]+\.[A-Za-z]{1,5}(:\d+(-\d+)?)?\b   # a file, maybe with lines
      | \w+:\d+                                   # name:line
      | \#\d+                                     # issue or pull request
      | \b[0-9a-f]{7,40}\b                        # commit hash
      | ^\W*(rows?|lines?|section|story|stories|issue|PR|pull\ request|commit|ADR)\b
    )""",
    re.X | re.I,
)
WORD = re.compile(r"[^\W_]", re.U)


def strip_blocks(text):
    lines = text.splitlines()
    out, i, n = [], 0, len(lines)
    while i < n:
        line = lines[i]
        stripped = line.strip()
        if stripped.startswith("```") or stripped.startswith("~~~"):
            fence = stripped[:3]
            # drop a path:line line right above the fence
            while out and not out[-1].strip():
                out.pop()
            if out and re.fullmatch(r"\[?`[^`]+`\]?(\([^)]*\))?", out[-1].strip()):
                out.pop()
            i += 1
            while i < n and not lines[i].strip().startswith(fence):
                i += 1
            i += 1
            out.append("")
            continue
        if stripped.startswith("+++") and "refresher" in stripped.lower():
            i += 1
            while i < n and lines[i].strip() != "+++":
                i += 1
            i += 1
            continue
        if stripped.startswith(">") and re.match(r">\s*\*\*Refresher", stripped):
            while i < n and lines[i].strip().startswith(">"):
                i += 1
            continue
        out.append(line)
        i += 1
    return "\n".join(out)


def link_label(match):
    label = match.group(1)
    return " " if LOCATION.search(label) else " " + label + " "


def clean_paragraph(par):
    par = re.sub(r"<!--.*?-->", " ", par, flags=re.S)
    lines = []
    for line in par.splitlines():
        if line.lstrip().startswith("#"):
            continue
        line = re.sub(r"^\s*(>\s*)*", "", line)
        line = re.sub(r"^\s*([-*+]|\d+[.)])\s+(\[[ xX]\]\s+)?", "", line)
        lines.append(line)
    par = "\n".join(lines).strip()
    if re.fullmatch(r"_[^\n]*_|\*[^*\n][^\n]*\*", par, flags=re.S):
        return ""  # caption
    par = re.sub(r"!\[[^\]]*\]\([^)]*\)", " ", par)
    par = re.sub(r"\[([^\]]+)\]\([^)]*\)", link_label, par)
    par = re.sub(r"https?://\S+", " ", par)
    return par


def core(text):
    text = strip_blocks(text)
    pars = re.split(r"\n\s*\n", text)
    return [p for p in (clean_paragraph(p) for p in pars) if p.strip()]


def count(pars):
    return sum(1 for p in pars for tok in p.split() if WORD.search(tok))


def main():
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    pars = core(open(sys.argv[1], encoding="utf-8").read())
    if "--show" in sys.argv:
        for p in pars:
            print(" ".join(p.split()))
            print()
    print(count(pars))


if __name__ == "__main__":
    main()
