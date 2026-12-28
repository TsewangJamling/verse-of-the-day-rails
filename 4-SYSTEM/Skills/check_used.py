#!/usr/bin/env python3
"""Used-verse check for all three traditions.
Usage:  python3 -I check_used.py <vault>            report only
        python3 -I check_used.py <vault> --update   also write every verse dated in a Week note into 3-TRANSFORMATIONS/<Tradition>/Used Index <Tradition>.md (one file per tradition)
What it does:
 1. reads every Week note of Theravada, Mahayana, Vajrayana and lists each dated verse (week, day, date, reference, theme, opening);
 2. checks that the index holds all of them (with --update it rewrites the index);
 3. checks every block in each tradition's Candidates.md against the index, the Week notes and 3-TRANSFORMATIONS/used.md
    and prints ALREADY USED for any match (compared by the opening of the source text, never by theme).
The opening is: Pali = first 24 letters of the first line (diacritics and case ignored); Chinese = first 10 characters;
Tibetan = first 20 Tibetan letters. Exit code 1 if anything is wrong."""
import re, sys, glob, os, unicodedata
V = sys.argv[1]; UPD = '--update' in sys.argv
T = V + '/3-TRANSFORMATIONS/'
def pali(s):
    s = unicodedata.normalize('NFD', s.lower()); s = ''.join(c for c in s if not unicodedata.combining(c))
    return re.sub(r'[^a-z]', '', s)
cjk = lambda s: re.sub(r'[^㐀-鿿]', '', s)
tib = lambda s: re.sub(r'[^ཀ-ྼ]', '', s)
def opening(trad, body):
    if trad == 'Theravada':
        m = re.search(r'\*\*Pali\*\*\n(.+)\n', body); return pali(m.group(1))[:24] if m else None
    if trad == 'Mahayana':
        m = re.search(r'\*\*Chinese \(source\)\*\*\n(.+)\n', body); return cjk(m.group(1))[:10] if m else None
    L = body.split('\n')
    for i, l in enumerate(L):
        if l.startswith('**Tibetan title'):
            for x in L[i+1:]:
                if x.startswith('>') or not x.strip(): continue
                return tib(x)[:20]
    return None
def readable(trad, body):
    if trad == 'Theravada': m = re.search(r'\*\*Pali\*\*\n(.+)\n', body); return m.group(1).strip().rstrip(',;.') if m else ''
    if trad == 'Mahayana': m = re.search(r'\*\*Chinese \(source\)\*\*\n(.+)\n', body); return cjk(m.group(1))[:10] + '…' if m else ''
    k = opening(trad, body) or ''
    for l in body.split('\n'):
        if tib(l)[:20] == k and k: return re.sub(r'[།\s]+$', '', l)
    return k
entries = {}
for trad in ('Theravada', 'Mahayana', 'Vajrayana'):
    rows = []
    for f in sorted(glob.glob(T + trad + '/Week ????-?? *.md')):
        wk = os.path.basename(f)[:-3]; t = open(f, encoding='utf-8').read()
        for m in re.finditer(r'^## Day (\d+) · ([^\n]+)\n(.*?)(?=^## Day |\Z)', t, re.M | re.S):
            head = m.group(2); body = m.group(3); parts = head.split(' · ')
            d = re.search(r'Published on (\S+)', body)
            if trad == 'Theravada': ref, theme = parts[0], parts[-1]
            else: ref, theme = ' · '.join(parts[1:-1]), parts[-1]
            rows.append(dict(week=wk, day=m.group(1), date=d.group(1) if d else '', ref=ref, theme=theme,
                             key=opening(trad, body), show=readable(trad, body)))
    entries[trad] = rows
bad = 0
HEAD = ['---', 'name: used-index-%s', 'description: Every %s verse dated in a Week note, with an opening indicator. Written by check_used.py --update; check candidates against it before proposing or counting approvals', '---', '',
        '# Used index: %s', '', 'Kept by `4-SYSTEM/Skills/check_used.py --update` after every Week note is built. The opening is only an indicator (Pali: first line; Chinese: first 10 characters; Tibetan: first line). Verses before 4 Dec 2026 are in `3-TRANSFORMATIONS/used.md`.', '',
        '| Week | Day | Date | Reference | Theme | Opening |', '| --- | --- | --- | --- | --- | --- |']
n = lambda s: re.sub(r'\s', '', s)
for trad, rows in entries.items():
    out = [h.replace('%s', trad) for h in HEAD]
    seen = {}
    for r in rows:
        out.append('| %s | %s | %s | %s | %s | %s |' % (r['week'], r['day'], r['date'], r['ref'], r['theme'], r['show']))
        if r['key'] in seen: print('DUPLICATE in Week notes (%s): %s and %s' % (trad, seen[r['key']], r['week'] + ' day ' + r['day'])); bad = 1
        seen[r['key']] = r['week'] + ' day ' + r['day']
    text = '\n'.join(out) + '\n'
    p = '%s%s/Used Index %s.md' % (T, trad, trad)
    old = open(p, encoding='utf-8').read() if os.path.exists(p) else ''
    if UPD: open(p, 'w', encoding='utf-8').write(text); print('index written:', trad, len(rows))
    elif n(text) != n(old): print('INDEX OUT OF DATE (%s): run with --update' % trad); bad = 1
used_md = open(T + 'used.md', encoding='utf-8').read() if os.path.exists(T + 'used.md') else ''
U = dict(Theravada=pali(used_md), Mahayana=cjk(used_md), Vajrayana=tib(used_md))
for trad in entries:
    keys = {r['key']: r['week'] + ' day ' + r['day'] for r in entries[trad]}
    p = T + trad + '/Candidates.md'
    if not os.path.exists(p): continue
    for b in re.split(r'\n(?=## )', open(p, encoding='utf-8').read())[1:]:
        k = opening(trad, b); h = b.split('\n')[0][:70]
        if not k: print('NO OPENING FOUND:', trad, h); bad = 1; continue
        if k in keys: print('ALREADY USED (%s): %s  -> %s' % (trad, h, keys[k])); bad = 1
        elif k in U[trad]: print('ALREADY USED (%s): %s  -> used.md' % (trad, h)); bad = 1
# ---- BOARD HEALTH (21 Dec 2026): candidate floor and variety, per tradition ----
FLOOR, MAXSRC = 8, {'Theravada': 2, 'Mahayana': 2, 'Vajrayana': 1}
APPR = re.compile(r'^>\s*(approved?|\u2714)\b', re.I | re.M)
OFF = re.compile(r'^>\s*(on hold|hold|rejected)\b', re.I | re.M)
def source_of(trad, ref):
    ref = ref.strip()
    if trad == 'Theravada': return re.sub(r'\s[\d.:]+$', '', ref)
    if trad == 'Vajrayana':
        m = re.match(r'(Toh \d+)', ref); return m.group(1) if m else ref
    return ref
def buildable(items, n=7):
    """items: list of (source, theme). Can n days be filled with distinct themes and no source on consecutive days?"""
    def go(day, used, prev, themes):
        if day == n: return True
        for i, (s, th) in enumerate(items):
            if i in used or th in themes or s == prev: continue
            if go(day + 1, used | {i}, s, themes | {th}): return True
        return False
    return len(items) >= n and go(0, frozenset(), None, frozenset())
for trad in ('Theravada', 'Mahayana', 'Vajrayana'):
    p = T + trad + '/Candidates.md'
    if not os.path.exists(p): continue
    appr, und = [], []
    for b in re.split(r'\n(?=## )', open(p, encoding='utf-8').read())[1:]:
        if OFF.search(b): continue
        parts = re.sub(r'^## (Candidate|Approved) \u00b7 ', '## ', b.split('\n')[0])[3:].split(' \u00b7 ')
        ref, theme = parts[0], parts[-1].strip()
        (appr if (APPR.search(b) or b.startswith('## Approved')) else und).append((source_of(trad, ref), theme))
    msgs = []
    if len(und) < FLOOR: msgs.append('BELOW FLOOR: %d undecided, need at least %d (aim 10), top up now' % (len(und), FLOOR))
    from collections import Counter
    dt = [k for k, v in Counter(th for _, th in und).items() if v > 1]
    if dt: msgs.append('same theme twice among undecided: ' + ', '.join(dt))
    ds = [k for k, v in Counter(s for s, _ in und).items() if v > MAXSRC[trad]]
    if ds: msgs.append('too many from one source (max %d): %s' % (MAXSRC[trad], ', '.join(ds)))
    if und and len(set(s for s, _ in und)) < 5: msgs.append('fewer than 5 different sources among undecided')
    if len(appr) >= 7:
        ok = buildable(appr)
        if not ok: msgs.append('approved verses cannot fill a week (distinct themes, no source on consecutive days): add varied candidates')
    print('BOARD HEALTH %s: approved %d, undecided %d, %d themes, %d sources%s' % (trad, len(appr), len(und), len(set(th for _, th in und)), len(set(s for s, _ in und)), ('  <-- ' + '; '.join(msgs)) if msgs else '  ok'))
    if msgs: bad = 1
print('checked; problems found' if bad else 'checked; no problems')
sys.exit(bad)
