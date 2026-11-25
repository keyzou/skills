#!/usr/bin/env python3
"""Find every interview round in the session transcripts and what the user replied.

usage: extract.py --out DIR [--root DIR]... [--since YYYY-MM-DD] [--labels FILE] [--rounds FILE] [--chunks N]

A round is an assistant message holding `❓ **Q<n>` questions. Its format is `crux` when every question
has a line starting with ⚠️ (the crux skill), else `grilling`. Writes to DIR:
  windows.json   every round: id, format, question numbers, what followed until the next round,
                 `auto` (accepted_all | no_reply | None) and how many other sessions were live
  chunk<N>.md    the rounds a reader must label: not auto, and not already in --labels
Round ids are `R<timestamp digits>`, stable across runs.

Claude Code deletes a transcript about 30 days after its last message, so a round only found in the
transcripts leaves the audit a month later. --rounds FILE is the round store: every run writes each
round's counts there (no transcript text) and reads back the rounds whose transcript is gone.
"""
import argparse, bisect, glob, hashlib, json, os, re, sys
from datetime import datetime

QRE = re.compile(r'❓ \*\*Q(\d+)')
BLANKET = re.compile(r"(recomm?[ae]nd|oui (à|a|pour) tout|yes to all|all good|tout (me )?va|ok pour (tout|les)|agreed|"
                     r"looks good|^\W*(go|ok|okay|oui|yes|yeah|yep|parfait|lgtm|ça me va|sounds good|ok, publie)\W*$)", re.I)

def epoch(s):
    try: return datetime.fromisoformat(s.replace('Z', '+00:00')).timestamp()
    except (ValueError, AttributeError): return None

def texts(msg):
    c = msg.get('content')
    if isinstance(c, str): return c
    out = []
    for b in c or []:
        if not isinstance(b, dict): continue
        if b.get('type') == 'text': out.append(b.get('text', ''))
        elif b.get('type') == 'tool_use' and 'send_to_user' in b.get('name', ''): out.append(str(b.get('input', {}).get('message', '')))
    return '\n'.join(out)

def typed(d):
    """The text of a message the user typed, or None for tool results, harness and agent messages."""
    if d.get('type') != 'user' or d.get('isMeta') or d.get('isSidechain'): return None
    c = d.get('message', {}).get('content')
    if isinstance(c, list) and any(isinstance(b, dict) and b.get('type') == 'tool_result' for b in c): return None
    t = re.sub(r'<system-reminder>.*?</system-reminder>', '', texts(d.get('message', {})), flags=re.S)
    t = re.sub(r'<assistant_citations>.*?</assistant_citations>', '[citation of an earlier assistant message]', t, flags=re.S)
    t = re.sub(r'<t3_context.*?</t3_context>', '[attached context]', t, flags=re.S).strip()
    if (not t or t.startswith('<') or t.startswith('Caveat:') or 'This session is being continued' in t[:200]
            or '<question title>' in t or t.startswith('You are in a side chat') or t.startswith('Delegated task')
            or '[SYSTEM NOTIFICATION' in t[:60]): return None
    return t

def trunc(t, n):
    w = t.split()
    return t if len(w) <= n else ' '.join(w[:n]) + ' […]'

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--out', required=True); ap.add_argument('--root', action='append')
    ap.add_argument('--since', default=''); ap.add_argument('--labels'); ap.add_argument('--rounds'); ap.add_argument('--chunks', type=int, default=4)
    a = ap.parse_args()
    roots = a.root or [os.path.expanduser('~/.claude'), os.path.expanduser('~/.claude-jbp')]
    files = sorted(f for r in roots for f in glob.glob(os.path.join(r, 'projects', '**', '*.jsonl'), recursive=True) if '/subagents/' not in f)
    known = set()
    if a.labels and os.path.exists(a.labels):
        known = {(r['id'], int(r['q'])) for r in map(json.loads, open(a.labels)) if r}
    seen, rounds, followups = set(), [], []
    for f in files:
        try: raw = open(f, errors='ignore').read()
        except OSError: continue
        events, n_typed = [], 0
        for l in raw.splitlines():
            if '"type":"user"' not in l and '"type":"assistant"' not in l: continue
            try: d = json.loads(l)
            except ValueError: continue
            if d.get('isSidechain'): continue
            if d.get('type') == 'assistant':
                t = texts(d.get('message', {}))
                if t.strip(): events.append(('a', t, d.get('timestamp')))
            else:
                t = typed(d)
                if t:
                    n_typed += 1
                    events.append(('u', t, d.get('timestamp')))
                    if n_typed > 1 and epoch(d.get('timestamp')): followups.append((epoch(d.get('timestamp')), f))  # a human is conversing here
        idxs = []
        for i, (k, t, ts) in enumerate(events):
            if k != 'a' or not QRE.search(t) or '<question title>' in t or not ts or ts[:10] < a.since: continue
            h = hashlib.md5(t.encode()).hexdigest()
            if h in seen: continue          # resumed sessions copy their history
            seen.add(h); idxs.append(i)
        for n, i in enumerate(idxs, 1):
            end = idxs[n] if n < len(idxs) else min(len(events), i + 8)
            window = events[i + 1:end]
            users = [e for e in window if e[0] == 'u']
            text, ts = events[i][1], events[i][2]
            auto = None
            if not users: auto = 'no_reply'
            elif len(users) == 1 and len(users[0][1].split()) <= 12 and BLANKET.search(users[0][1]): auto = 'accepted_all'
            rounds.append(dict(id='R' + re.sub(r'\D', '', ts)[:14], file=f, jbp='claude-jbp' in f, round=n, ts=ts,
                               format='crux' if len(re.findall(r'^\s*⚠️', text, re.M)) >= len(set(QRE.findall(text))) else 'grilling',
                               questions=sorted({int(x) for x in QRE.findall(text)}), auto=auto, round_text=text,
                               window=[dict(who='USER' if e[0] == 'u' else 'AGENT', text=trunc(e[1], 500 if e[0] == 'u' else 180)) for e in window]))
    followups.sort(); T = [x[0] for x in followups]
    for r in rounds:
        t = epoch(r['ts'])
        lo, hi = bisect.bisect_left(T, t - 1800), bisect.bisect_right(T, t + 1800)
        r['parallel'] = len({followups[i][1] for i in range(lo, hi)} - {r['file']})
        r['parallel_interviews'] = len({o['file'] for o in rounds if o['file'] != r['file'] and abs(epoch(o['ts']) - t) <= 3600})
    gone = []
    if a.rounds:
        stored = {r['id']: r for r in map(json.loads, open(a.rounds)) if r} if os.path.exists(a.rounds) else {}
        for r in rounds:
            for k in ('parallel', 'parallel_interviews'):   # neighbouring transcripts can go first: keep the highest count seen
                r[k] = max(r[k], stored.get(r['id'], {}).get(k, 0))
            stored[r['id']] = {k: r[k] for k in ('id', 'ts', 'jbp', 'round', 'format', 'questions', 'auto', 'parallel', 'parallel_interviews')}
        live = {r['id'] for r in rounds}
        gone = [dict(r, gone=True) for i, r in sorted(stored.items()) if i not in live and r['ts'][:10] >= a.since]
        os.makedirs(os.path.dirname(os.path.abspath(a.rounds)), exist_ok=True)
        with open(a.rounds + '.tmp', 'w') as f:
            for i in sorted(stored): f.write(json.dumps(stored[i]) + '\n')
        os.replace(a.rounds + '.tmp', a.rounds)
    os.makedirs(a.out, exist_ok=True)
    json.dump(rounds + gone, open(os.path.join(a.out, 'windows.json'), 'w'), ensure_ascii=False)
    todo = [r for r in rounds if r['auto'] is None and not all((r['id'], q) in known for q in r['questions'])]
    for old in glob.glob(os.path.join(a.out, 'chunk*.md')): os.remove(old)
    chunks, sizes = [[] for _ in range(a.chunks)], [0] * a.chunks
    for r in todo:
        s = (f"\n\n######## ROUND id={r['id']} | question numbers: {r['questions']}\n\n--- AGENT ROUND ---\n{trunc(r['round_text'], 1300)}\n\n"
             "--- WHAT FOLLOWED (until the agent's next round of questions) ---\n" + ''.join(f"\n[{e['who']}] {e['text']}\n" for e in r['window']))
        k = sizes.index(min(sizes)); chunks[k].append(s); sizes[k] += len(s.split())
    written = 0
    for c in chunks:
        if c: written += 1; open(os.path.join(a.out, f'chunk{written}.md'), 'w').write(''.join(c))
    q = lambda rs: sum(len(r['questions']) for r in rs)
    print(f"rounds {len(rounds)} ({q(rounds)} questions) | formats: " + ', '.join(f"{f} {sum(r['format'] == f for r in rounds)}" for f in ('grilling', 'crux')))
    print(f"labelled by script: accepted_all {sum(r['auto'] == 'accepted_all' for r in rounds)} rounds, no_reply {sum(r['auto'] == 'no_reply' for r in rounds)} rounds")
    if a.rounds: print(f"from the round store, transcript gone: {len(gone)} rounds ({q(gone)} questions)")
    print(f"already labelled: {sum(1 for r in rounds if r['auto'] is None and r not in todo)} rounds | to read: {len(todo)} rounds ({q(todo)} questions) in {written} chunks, words {[s for s in sizes if s]}")

if __name__ == '__main__':
    sys.exit(main())
