#!/usr/bin/env python3
"""Scan the Pali source texts for verse candidates. Usage: scan_pali.py <1-SOURCES dir> <out.json>
Finds short consecutive-line groups (verses) with their Sujato English, a speaker flag and a source ref."""
import re, sys, json, os, collections
SRC = sys.argv[1]; OUT = sys.argv[2]
TEXTS = {  # file stem -> (short, default speaker)
 'dhammapada': ('Dhp','yes'), 'udana': ('Ud','yes'), 'itivuttaka': ('Iti','yes'),
 'sutta-nipata': ('Snp','check'), 'digha-nikaya': ('DN','check'), 'majjhima-nikaya': ('MN','check'),
 'samyutta-nikaya': ('SN','check'), 'anguttara-nikaya': ('AN','check')}
TRANS = {'dhammapada':'en-dhammapada-sujato.md','udana':'en-udana-sujato.md','itivuttaka':'en-itivuttaka-sujato.md',
 'sutta-nipata':'en-sutta-nipata-sujato.md','digha-nikaya':'en-digha-nikaya-sujato.md','majjhima-nikaya':'en-majjhima-nikaya-sujato.md',
 'samyutta-nikaya':'en-samyutta-nikaya-sujato.md','anguttara-nikaya':'en-anguttara-nikaya-sujato.md'}
ID = re.compile(r'^(.*?)\s*\^([\w.\-]+)\s*$')
def load(path):
    segs=[]; head=None
    for ln in open(path, encoding='utf-8'):
        ln=ln.rstrip('\n')
        if not ln.strip() or ln.startswith('---'): continue
        m=ID.match(ln)
        if not m: continue
        t,i=m.group(1).strip(),m.group(2)
        if t.startswith('#'):
            segs.append(('H',re.sub(r'^#+\s*','',t),i)); continue
        segs.append(('S',t,i))
    return segs
def clean(t): return re.sub(r'<[^>]+>','',t).strip()
out=[]
for stem,(short,dflt) in TEXTS.items():
    pi=os.path.join(SRC,'Text','Pali Source Text','pi-%s.md'%stem)
    en=os.path.join(SRC,'Translations',TRANS[stem])
    if stem=='dhammapada':
        # verse-per-paragraph file with <br> lines; ids on headings only
        pass
    P=load(pi); E={i:t for k,t,i in load(en) if k=='S'}
    title=''; groups=collections.OrderedDict(); order=[]
    prev_intro={}; last_seg=None
    if stem=='dhammapada':
        for k,t,i in P:
            if k=='H': title=t; continue
            pl=[x.strip() for x in t.split('<br>')]; el=[x.strip() for x in E.get(i,'').split('<br>')]
            if not E.get(i) or len(pl)<2: continue
            out.append({'text':'Dhp','ref':'Dhp '+i,'title':title,'speaker':'yes','intro':'',
                        'pali':pl,'en':el,'ids':[i]})
        continue
    for k,t,i in P:
        if k=='H': title=t; last_seg=None; continue
        g=i.rsplit('-',1)[0]
        if g not in groups: groups[g]=[]; prev_intro[g]=last_seg; order.append(g); groups[g].append((title,))
        groups[g].append((t,i)); last_seg=(t,i)
    for g in order:
        items=groups[g]; title=items[0][0]; seg=items[1:]
        while seg and (seg[-1][1] not in E or len(seg[-1][0])<16): seg=seg[:-1]
        n=len(seg)
        if n<3 or n>8: continue
        lens=[len(t) for t,_ in seg]
        if max(lens)>95 or sum(lens)>420: continue
        if not all(t[-1:] in ',;.:—?!”’' or t.endswith('ti') for t,_ in seg): continue
        # verse lines usually end in , ; . and the last with . or ”ti
        if sum(1 for t,_ in seg if t[-1:] in ',;')<max(1,n//2-1): continue
        intro=prev_intro[g][0] if prev_intro[g] else ''
        sp=dflt
        if dflt=='check':
            il=intro.lower()
            nom=re.search(r'\b(bhagavā|sugato|satthā|buddho)\b',il)
            acc=re.search(r'bhagavantaṁ|bhagavato',il)
            if nom and re.search(r'gāth|udān|abhāsi|vatvā|avoca|āha|bhāsi',il) and not re.search(r'devatā|brahmā|sakko|māro|bhikkhu abhāsi|thero',il): sp='likely'
            elif acc or re.search(r'devatā|brahmā|māro|thero|upāsako|rājā',il): sp='no'
            else: sp='unclear'
            if sp=='no': continue
        if any('…pe…' in x or '…' in x for x,_ in seg): continue
        en_lines=[E.get(i,'') for _,i in seg]
        if any(re.search(r'Yes, sir|said this|replied|recitation|^What |\?$|\bThen\b.*\b(Buddha|Blessed One)\b', x) for x in en_lines): continue
        if sum(1 for x in en_lines if re.search(r'[.;,:—!”’]$', x))<len(en_lines)-1: continue
        if not all(en_lines): continue
        out.append({'text':short,'ref':g,'title':title,'speaker':sp,'intro':intro[:160],
                    'pali':[t for t,_ in seg],'en':en_lines,
                    'ids':[i for _,i in seg]})
json.dump(out,open(OUT,'w'),ensure_ascii=False)
c=collections.Counter((o['text'],o['speaker']) for o in out)
for k,v in sorted(c.items()): print(k,v)
print(len(out))
