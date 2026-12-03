import re,json,sys,os
D=sys.argv[1]+"/1-SOURCES/Text/Chinese Source Text/"
def clauses(s): return [c for c in re.split(r'[，；、？！：]',s) if c]
out=[]
for f in sorted(os.listdir(D)):
    if not f.startswith('zh-'): continue
    name=f[3:-3]; sec=''; prev=''
    for l in open(D+f,encoding='utf-8'):
        l=l.rstrip('\n')
        if l.startswith('#'): sec=re.sub(r'\s*\^\S+$','',l.lstrip('# ')); continue
        m=re.search(r'\s*\^(\S+)\s*$',l)
        if not m: continue
        pid=m.group(1); t=l[:m.start()].strip()
        for s in re.findall(r'[^。]+。',t):
            core=re.sub(r'[「」『』\s*]','',s)
            cl=clauses(core.rstrip('。'))
            n=len(cl)
            ok = n in (4,) and all(4<=len(c)<=8 for c in cl) and 16<=len(core)<=44
            if ok:
                out.append(dict(src=name,sec=sec,pid=pid,zh=core,lead=prev[-60:]))
        if t: prev=t
json.dump(out,open('zh_pool.json','w',encoding='utf-8'),ensure_ascii=False)
import collections
print(len(out),collections.Counter(o['src'] for o in out))
