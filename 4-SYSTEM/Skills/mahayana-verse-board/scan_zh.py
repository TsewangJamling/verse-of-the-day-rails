#!/usr/bin/env python3
"""Mahayana scanner. Usage: python3 -I scan_zh.py <vault> [outdir]
Finds 4-clause sentences (4 to 8 characters per clause, 16 to 44 in total) in the Chinese source files and writes
zh_pool.json into outdir (default: current folder). Speaker (Buddha or not) is checked by hand from the lead-in.
Leaves out verses already in a Week note or in the Rejected folder, and verses held less than 60 days ago (On Hold/Held.md).
Nothing in the vault is changed."""
import re, json, sys, os, glob, datetime, collections
V = sys.argv[1]; O = sys.argv[2] if len(sys.argv) > 2 else '.'
D = V + "/1-SOURCES/Text/Chinese Source Text/"
# verses not to propose: Week notes, Rejected, and holds younger than 60 days
HELD_DAYS = 60
M = V + "/3-TRANSFORMATIONS/Mahayana/"
cjk = lambda s: re.sub(r'[^\u3400-\u9fff]', '', s)
blocked = ''
for f in glob.glob(M + 'Week *.md') + glob.glob(M + 'Rejected/*.md'):
    blocked += cjk(open(f, encoding='utf-8').read()) + '|'
for f in glob.glob(M + 'On Hold/*.md'):
    for blk in re.split(r'\n-{3,}\s*\n', open(f, encoding='utf-8').read()):
        m = re.search(r'^Held on (\d{4})-(\d{2})-(\d{2})\s*$', blk, re.M)
        if m and (datetime.date.today() - datetime.date(*map(int, m.groups()))).days >= HELD_DAYS: continue
        blocked += cjk(blk) + '|'
def clauses(s): return [c for c in re.split(r'[，；、？！：]', s) if c]
out = []
for f in sorted(os.listdir(D)):
    if not f.startswith('zh-'): continue
    name = f[3:-3]; sec = ''; prev = ''
    for l in open(D + f, encoding='utf-8'):
        l = l.rstrip('\n')
        if l.startswith('#'): sec = re.sub(r'\s*\^\S+$', '', l.lstrip('# ')); continue
        m = re.search(r'\s*\^(\S+)\s*$', l)
        if not m: continue
        pid = m.group(1); t = l[:m.start()].strip()
        for s in re.findall(r'[^。]+。', t):
            core = re.sub(r'[「」『』\s*]', '', s)
            cl = clauses(core.rstrip('。'))
            if cjk(core) in blocked: continue
            if len(cl) == 4 and all(4 <= len(c) <= 8 for c in cl) and 16 <= len(core) <= 44:
                out.append(dict(src=name, sec=sec, pid=pid, zh=core, lead=prev[-60:]))
        if t: prev = t
os.makedirs(O, exist_ok=True)
json.dump(out, open(O + '/zh_pool.json', 'w', encoding='utf-8'), ensure_ascii=False)
print(len(out), collections.Counter(o['src'] for o in out))
