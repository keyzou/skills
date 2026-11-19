"""Extract the messages a person typed to their agents from Claude Code transcripts, and chunk them for readers.

    python3 -I extract.py --out DIR [--root ~/.claude] [--since YYYY-MM-DD] [--chunk-kb 150] [--drop-file FILE]

Reads <root>/projects/*/*.jsonl (not subagent sidechains, not /tmp projects). Keeps user turns with text;
a skill or slash command becomes "[skill name] args"; an interrupt becomes "[INTERRUPTED]"; drops lines whose
opening is in automated-prefixes.txt, the one-offs listed in --drop-file (lines "<timestamp> <session>" as
printed below), and copies of one text sent to several sessions within the same minute.
Writes DIR/messages.md, DIR/chunk<N>.md and DIR/projects.tsv (project dir, working directory, messages), then
prints counts, the openings seen more than twice and every long one-off message, so the caller can spot prompts
an agent wrote that the prefix list still misses.
"""
import argparse, collections, datetime, glob, json, os, re

HERE = os.path.dirname(os.path.abspath(__file__))
ap = argparse.ArgumentParser()
ap.add_argument('--out', required=True)
ap.add_argument('--root', default='~/.claude')
ap.add_argument('--since', default=(datetime.date.today() - datetime.timedelta(days=30)).isoformat())
ap.add_argument('--chunk-kb', type=int, default=150)
ap.add_argument('--drop-file')
a = ap.parse_args()
root = os.path.expanduser(a.root)
prefixes = tuple(l.rstrip('\n') for l in open(os.path.join(HERE, '..', 'automated-prefixes.txt'))
                 if l.strip() and not l.startswith('#'))
drops = {tuple(l.split()[:2]) for l in open(a.drop_file) if l.strip()} if a.drop_file else set()
since_ts = datetime.datetime.fromisoformat(a.since).timestamp()

def text_of(content):
    if isinstance(content, str):
        return content
    return ' '.join(x.get('text', '') for x in content or [] if isinstance(x, dict) and x.get('type') == 'text')

def normalise(t):
    t = re.sub(r'<system-reminder>.*?</system-reminder>', '', t, flags=re.S)
    t = t.split('\n[Historical ', 1)[0].strip()  # T3 appends earlier turns after the typed text
    name = re.search(r'<command-name>(.*?)</command-name>', t)
    if name:
        args = re.search(r'<command-args>(.*?)</command-args>', t, re.S)
        kind = 'skill' if 'Base directory for this skill' in t else 'cmd'
        return f"[{kind} {name.group(1).strip()}] {args.group(1).strip() if args else ''}".strip()
    if t.startswith('[Request interrupted'):
        return '[INTERRUPTED]'
    if t.startswith(('<local-command', '<task-notification', '<system-reminder')):
        return ''
    return t

rows, dropped, seen, cwds = [], collections.Counter(), set(), {}
for f in glob.glob(os.path.join(root, 'projects', '*', '*.jsonl')):
    project = f.split('/')[-2]
    if project.startswith('-tmp-') or os.path.getmtime(f) < since_ts:
        continue
    for line in open(f, errors='ignore'):
        try:
            d = json.loads(line)
        except ValueError:
            continue
        if d.get('type') != 'user' or d.get('isMeta') or d.get('isSidechain') or d.get('timestamp', '') < a.since:
            continue
        t = normalise(text_of(d.get('message', {}).get('content')))
        if not t:
            continue
        if t.startswith(prefixes) or (d['timestamp'][:16], os.path.basename(f)[:8]) in drops:
            dropped['automated'] += 1
            continue
        key = (d['timestamp'][:16], t[:300])
        if key in seen and t != '[INTERRUPTED]':
            dropped['mirrored'] += 1
            continue
        seen.add(key)
        short = project.replace(os.path.expanduser('~').replace('/', '-') + '-', '')
        cwds.setdefault(short, d.get('cwd', ''))
        rows.append((d['timestamp'][:16], short,
                     os.path.basename(f)[:8], t[:1500]))

rows.sort()
os.makedirs(a.out, exist_ok=True)
blocks = [f"### {ts} [{p}] {s}\n{t}\n\n" for ts, p, s, t in rows]
open(os.path.join(a.out, 'messages.md'), 'w').write(''.join(blocks))
chunks, cur = [[]], 0
for b in blocks:
    if cur > a.chunk_kb * 1000:
        chunks.append([]); cur = 0
    chunks[-1].append(b); cur += len(b)
for i, c in enumerate(chunks):
    open(os.path.join(a.out, f'chunk{i}.md'), 'w').write(''.join(c))

counts = collections.Counter(r[1] for r in rows)
with open(os.path.join(a.out, 'projects.tsv'), 'w') as fh:
    for p, n in counts.most_common():
        fh.write(f"{p}\t{cwds.get(p, '')}\t{n}\n")

print(f"root {root}, since {a.since}: {len(rows)} messages kept, dropped {dict(dropped)}, "
      f"{sum(map(len, blocks)) // 1000} kB in {len(chunks)} chunks at {a.out}")
for i, c in enumerate(chunks):
    print(f"  chunk{i}.md: {len(c)} messages, {c[0][4:20] if c else '-'} .. {c[-1][4:20] if c else '-'}")
print("projects:", ', '.join(f"{p} {n}" for p, n in counts.most_common(12)))
print("most common openings (an agent-written one belongs in automated-prefixes.txt):")
for s, n in collections.Counter(r[3][:60] for r in rows).most_common(25):
    if n > 2:
        print(f"  {n:4d}  {s!r}")
openings = collections.Counter(r[3][:60] for r in rows)
long_once = [r for r in rows if len(r[3]) > 600 and openings[r[3][:60]] == 1]
print(f"long one-off messages ({len(long_once)}; each is the user's or an agent brief):")
for ts, p, sid, t in long_once:
    print(f"  {ts} {sid} {len(t):5d}  {t[:90]!r}")
