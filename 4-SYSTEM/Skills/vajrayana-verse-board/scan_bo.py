import re,json,os,sys
D=sys.argv[1]+"/1-SOURCES/Text/Tibetan Source Text/"
def syl(s): return len([x for x in re.split(r'་',re.sub(r'[༄༅༈༑།\s]+',' ',s).strip().replace(' ','་')) if x])
out=[]
for f in sorted(os.listdir(D)):
    if not f.startswith('bo-toh'): continue
    tid=f[6:-3]; sec=''
    for l in open(D+f,encoding='utf-8'):
        if l.startswith('#'): sec=l.strip('# \n'); continue
        m=re.search(r'\s*\^(\S+)\s*$',l)
        if not m: continue
        pid=m.group(1); t=l[:m.start()].strip()
        segs=[s.strip() for s in re.split(r'།',t)]
        segs=[s for s in segs if s]
        ns=[syl(s) for s in segs]
        i=0
        while i<len(segs)-3:
            if ns[i] in (7,9,11) and ns[i]==ns[i+1]==ns[i+2]==ns[i+3]:
                j=i+4
                while j<len(segs) and ns[j]==ns[i]: j+=1
                q=j-i
                if q%4==0 or True:
                    for k in range(i,j-3,4):
                        out.append(dict(toh=tid,pid=pid,bo='། '.join(segs[k:k+4])+'།།',n=ns[i],ctx=' '.join(segs[max(0,k-2):k])[-80:]))
                i=j
            else: i+=1
json.dump(out,open('bo_pool.json','w'),ensure_ascii=False)
import collections
print(len(out),collections.Counter(o['toh'] for o in out).most_common(8))
