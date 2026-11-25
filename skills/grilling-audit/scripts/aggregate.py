#!/usr/bin/env python3
"""Join the readers' labels with the rounds and print what happens to the questions.

usage: aggregate.py --out DIR [--labels FILE] [--save]

Reads DIR/windows.json (from extract.py), DIR/results*.json (the readers' rows) and the label
store FILE (one JSON row per line: id, q, outcome, discussed, unsure). --save appends the new
rows to FILE so the next run only reads new rounds. A round marked `gone` came from extract.py's
round store: its transcript is deleted, so a question of it with no label is counted as lost.
"""
import argparse, collections, glob, json, os, sys

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--out', required=True); ap.add_argument('--labels'); ap.add_argument('--save', action='store_true')
    a = ap.parse_args()
    W = json.load(open(os.path.join(a.out, 'windows.json')))
    store = {}
    if a.labels and os.path.exists(a.labels):
        for r in map(json.loads, open(a.labels)): store[(r['id'], int(r['q']))] = r
    fresh = {}
    for f in sorted(glob.glob(os.path.join(a.out, 'results*.json'))):
        for r in json.load(open(f)): fresh[(r['id'], int(r['q']))] = dict(id=r['id'], q=int(r['q']), outcome=r['outcome'], discussed=bool(r.get('discussed')), unsure=bool(r.get('unsure')))
    rows, missing, new, lost = [], [], [], 0
    for w in W:
        for q in w['questions']:
            k = (w['id'], q)
            if w['auto'] == 'accepted_all': lab = dict(outcome='accepted', discussed=False, unsure=False)
            elif w['auto'] == 'no_reply': lab = dict(outcome='no_reply', discussed=False, unsure=False)
            elif k in fresh: lab = fresh[k]; new.append(fresh[k])
            elif k in store: lab = store[k]
            elif w.get('gone'): lost += 1; continue
            else: missing.append(k); continue
            rows.append(dict(w=w, q=q, o=lab['outcome'], d=bool(lab.get('discussed')), u=bool(lab.get('unsure'))))
    if missing: print(f"WARNING: {len(missing)} questions have no label yet, e.g. {missing[:3]}: run the readers on the chunks")
    if lost: print(f"WARNING: {lost} questions left out: their transcript was deleted before a reader labelled them")
    if a.save and a.labels and new:
        os.makedirs(os.path.dirname(a.labels), exist_ok=True)
        with open(a.labels, 'a') as f:
            for r in new:
                if (r['id'], r['q']) not in store: f.write(json.dumps(r) + '\n')
        print(f"saved {len(new)} new labels to {a.labels}")

    def line(name, rs):
        ans = [r for r in rs if r['o'] != 'no_reply']; n = len(ans)
        if not n: return
        c = collections.Counter(r['o'] for r in ans); dec = c['accepted'] + c['changed']
        rounds = len({r['w']['id'] for r in ans}); days = len({r['w']['ts'][:10] for r in ans})
        print(f"{name:>14} | {rounds:3} rounds, {days:2} days | answered {n:3} | accepted {100 * c['accepted'] / n:3.0f}% | changed {100 * c['changed'] / n:3.0f}% | "
              f"left open {100 * c['questioned'] / n:3.0f}% | not addressed {100 * c['unaddressed'] / n:3.0f}% | discussed {100 * sum(r['d'] for r in ans) / n:3.0f}% | "
              f"accepted among decided {100 * c['accepted'] / max(dec, 1):3.0f}% ({c['accepted']}/{dec}) | unsure {sum(r['u'] for r in ans)}")
    def table(title, cuts):
        print(f'--- {title} ---')
        for name, f in cuts: line(name, [r for r in rows if f(r)])
    print(f"questions {len(rows)}, of which no reply {sum(r['o'] == 'no_reply' for r in rows)}")
    line('ALL', rows)
    table('by format', [(f, lambda r, f=f: r['w']['format'] == f) for f in ('grilling', 'crux')])
    for fmt in ('grilling', 'crux'):
        if not any(r['w']['format'] == fmt for r in rows): continue
        is_f = lambda r, fmt=fmt: r['w']['format'] == fmt
        table(f'{fmt}: other sessions where the user wrote within 30 min', [(n, lambda r, f=f: is_f(r) and f(r['w']['parallel'])) for n, f in
              [('0 or 1', lambda k: k <= 1), ('2', lambda k: k == 2), ('3 or more', lambda k: k >= 3)]])
        table(f'{fmt}: other interviews with a round within 60 min', [(n, lambda r, f=f: is_f(r) and f(r['w']['parallel_interviews'])) for n, f in
              [('0', lambda k: k == 0), ('1', lambda k: k == 1), ('2 or more', lambda k: k >= 2)]])
        table(f'{fmt}: questions in the round', [(n, lambda r, f=f: is_f(r) and f(len(r['w']['questions']))) for n, f in
              [('1', lambda k: k == 1), ('2-4', lambda k: 2 <= k <= 4), ('5-7', lambda k: 5 <= k <= 7), ('8+', lambda k: k >= 8)]])
        table(f'{fmt}: round rank in its session', [(n, lambda r, f=f: is_f(r) and f(r['w']['round'])) for n, f in
              [('1', lambda k: k == 1), ('2', lambda k: k == 2), ('3', lambda k: k == 3), ('4-6', lambda k: 4 <= k <= 6), ('7+', lambda k: k >= 7)]])

if __name__ == '__main__':
    sys.exit(main())
