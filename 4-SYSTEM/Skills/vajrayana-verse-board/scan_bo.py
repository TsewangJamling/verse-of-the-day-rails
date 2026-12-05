#!/usr/bin/env python3
"""Vajrayana scanner. Usage: python3 -I scan_bo.py <vault> [outdir]
Finds 4-line stanzas (7, 9 or 11 syllables per line) in the Degé Kangyur files, marks those the Buddha speaks
(lead-in says the Blessed One spoke or said these verses, with གསུངས or བཀའ་སྩལ), drops verses already used, and writes bo_pool.json (all) and
bo_buddha.json (Buddha-spoken, unused) into outdir (default: current folder). Nothing in the vault is changed."""
import re, json, os, sys, glob, collections
V = sys.argv[1]; O = sys.argv[2] if len(sys.argv) > 2 else '.'
D = V + "/1-SOURCES/Text/Tibetan Source Text/"
LET = lambda s: re.sub(r'[^ཀ-ྼ]', '', s)
def syl(s): return len([x for x in re.split(r'་', re.sub(r'[༄༅༈༑།\s]+', ' ', s).strip().replace(' ', '་')) if x])
BUD = LET('བཅོམ་ལྡན་འདས'); SAID = (LET('གསུངས'), LET('བཀའ་སྩལ'))   # the Blessed One ... spoke / said
# used verses: every Tibetan segment in used.md, the Vajrayana week files, the Rejected folder, and verses held less than 60 days ago
import datetime
HELD_DAYS = 60
used = set()
def add_used(text):
    for seg in re.split(r'[།\n|]', text):
        k = LET(seg)
        if len(k) >= 12: used.add(k)
for f in [V + '/3-TRANSFORMATIONS/used.md'] + glob.glob(V + '/3-TRANSFORMATIONS/Vajrayana/Week *.md') + glob.glob(V + '/3-TRANSFORMATIONS/Vajrayana/Rejected/*.md'):
    if os.path.exists(f): add_used(open(f, encoding='utf-8').read())
for f in glob.glob(V + '/3-TRANSFORMATIONS/Vajrayana/On Hold/*.md'):   # held verses come back after 60 days
    for blk in re.split(r'\n-{3,}\s*\n', open(f, encoding='utf-8').read()):
        m = re.search(r'^Held on (\d{4})-(\d{2})-(\d{2})\s*$', blk, re.M)
        if m and (datetime.date.today() - datetime.date(*map(int, m.groups()))).days >= HELD_DAYS: continue
        add_used(blk)
# Vajrayana scope (84000 numbering): Prajnaparamita 8-30, Avatamsaka 44, Ratnakuta 45-93, General Sutras 94-359.
# Left out: Vinaya (1-7), the late-translated Theravada sutras 31-43 (kept in the Theravada folder), Tantra, Dharani, Tengyur.
SCOPE = [(8, 30), (44, 44), (45, 93), (94, 359)]
pool = []
for f in sorted(os.listdir(D)):
    if not f.startswith('bo-toh'): continue
    tid = f[6:-3]
    n = int(re.match(r'\d+', tid).group()) if re.match(r'\d+', tid) else (326 if tid == 'udanavarga' else -1)
    if not any(a <= n <= b for a, b in SCOPE): continue   # outside the Vajrayana scope
    for l in open(D + f, encoding='utf-8'):
        m = re.search(r'\s*\^(\S+)\s*$', l)
        if l.startswith('#') or not m: continue
        pid = m.group(1); t = l[:m.start()].strip()
        segs = [s.strip() for s in t.split('།') if s.strip()]
        ns = [syl(s) for s in segs]; i = 0
        while i < len(segs) - 3:
            if ns[i] in (7, 9, 11) and ns[i] == ns[i+1] == ns[i+2] == ns[i+3]:
                j = i + 4
                while j < len(segs) and ns[j] == ns[i]: j += 1
                for k in range(i, j - 3, 4):
                    lead = ' '.join(segs[max(0, k - 6):k])[-300:]
                    bo = '། '.join(segs[k:k+4]) + '།།'
                    pool.append(dict(toh=tid, pid=pid, bo=bo, n=ns[i], first=(k == i), run=(j - i) // 4, lead=lead,
                                     buddha=(k == i and BUD in LET(lead[-200:]) and any(x in LET(lead)[-40:] for x in SAID)),
                                     used=any(LET(x) in used for x in segs[k:k+4])))
                i = j
            else: i += 1
os.makedirs(O, exist_ok=True)
json.dump(pool, open(O + '/bo_pool.json', 'w', encoding='utf-8'), ensure_ascii=False)
good = [p for p in pool if p['buddha'] and not p['used']]
json.dump(good, open(O + '/bo_buddha.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=0)
print(len(pool), 'stanzas;', len(good), 'Buddha-spoken and unused;', collections.Counter(p['toh'] for p in good).most_common(10))
