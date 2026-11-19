"""Check a brief: expand its code links, verify them against a snapshot, and find jargon used before it is defined.

Usage:
  check_brief.py page.src.html --repo SNAPSHOT --base BLOB_URL --terms terms.json --out page.html [--prs PULL_URL]

Links in the source:
  [[path:line|label]]  a file at the pinned commit; line and label optional
  [[#123]]             a pull request (needs --prs, e.g. https://github.com/org/repo/pull/)

terms.json:
  {"baseline": ["sqlite", "transaction"], "terms": {"intent": ["\\bintents?\\b"], "event sourcing": ["event sourcing"]}}
  A term counts as defined at its first <dfn> whose text matches one of its patterns.

Exits 1 on a broken link or a vocabulary finding.
"""
import argparse
import html
import json
import os
import re
import sys


def expand_links(s, repo, base, prs, problems):
    def link(m):
        target, label = m.group(1).strip(), m.group(2)
        if target.startswith("#"):
            if not prs:
                problems.append(f"link {target}: no --prs given")
                return html.escape(target)
            return f'<a class="loc" href="{prs}{target[1:]}">{html.escape(target)}</a>'
        path, _, line = target.partition(":")
        full = os.path.join(repo, path)
        if not os.path.isfile(full):
            problems.append(f"link {target}: no such file at the commit")
        elif line:
            with open(full, encoding="utf-8", errors="replace") as f:
                count = sum(1 for _ in f)
            if not line.isdigit() or int(line) > count:
                problems.append(f"link {target}: the file has {count} lines")
        href = base.rstrip("/") + "/" + path + (f"#L{line}" if line else "")
        text = label or (os.path.basename(path) + (f":{line}" if line else ""))
        return f'<a class="loc" href="{href}">{html.escape(text)}</a>'

    out = re.sub(r"\[\[([^\]|]+)(?:\|([^\]]+))?\]\]", link, s)
    if "[[" in out:
        problems.append("an unexpanded [[ remains")
    return out


def reading_text(s):
    """The text a reader meets, in order, with each <dfn> kept as a marker."""
    for tag in ("style", "script", "title"):
        s = re.sub(rf"<{tag}[^>]*>.*?</{tag}>", " ", s, flags=re.S | re.I)
    s = re.sub(r"<desc[^>]*>.*?</desc>", " ", s, flags=re.S)
    s = re.sub(r"<dfn[^>]*>(.*?)</dfn>",
               lambda m: f" \x00DFN:{re.sub(r'<[^>]+>', '', m.group(1)).strip().lower()}\x00 {m.group(1)} ", s, flags=re.S)
    s = re.sub(r"<[^>]+>", " ", s)
    return html.unescape(s)


def vocabulary(page, baseline, terms):
    text = reading_text(page)
    markers = [(m.start(), m.group(1)) for m in re.finditer(r"\x00DFN:([^\x00]+)\x00", text)]
    findings = []
    for term, patterns in terms.items():
        if term.lower() in baseline:
            continue
        uses = [m.start() for p in patterns for m in re.finditer(p, text, flags=re.I)]
        uses = [u for u in uses if not any(start < u < start + len(t) + 7 for start, t in markers)]
        if not uses:
            continue
        dfns = [start for start, t in markers if any(re.fullmatch(p, t, flags=re.I) for p in patterns)]
        first = min(uses)
        context = " ".join(text[max(0, first - 50):first + 40].replace("\x00", " ").split())
        if not dfns:
            findings.append(f"never defined: {term!r}, first use: …{context}…")
        elif first < min(dfns):
            findings.append(f"used before its definition: {term!r}, first use: …{context}…")
    return findings


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("src")
    ap.add_argument("--repo", required=True, help="the snapshot of the pinned commit")
    ap.add_argument("--base", required=True, help="blob URL at the pinned commit")
    ap.add_argument("--terms", required=True, help="terms.json")
    ap.add_argument("--out", required=True)
    ap.add_argument("--prs", default="", help="pull request URL prefix")
    a = ap.parse_args()

    with open(a.src, encoding="utf-8") as f:
        src = f.read()
    with open(a.terms, encoding="utf-8") as f:
        spec = json.load(f)
    problems = []
    page = expand_links(src, a.repo, a.base, a.prs, problems)
    with open(a.out, "w", encoding="utf-8") as f:
        f.write(page)

    findings = vocabulary(page, {b.lower() for b in spec.get("baseline", [])}, spec.get("terms", {}))
    words = len(reading_text(page).replace("\x00", " ").split())
    print(f"{a.out}: {words} words")
    for p in problems:
        print("LINK", p)
    for v in findings:
        print("TERM", v)
    print(f"{len(problems)} link problem(s), {len(findings)} vocabulary finding(s)")
    sys.exit(1 if problems or findings else 0)


main()
