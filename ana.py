import json,re,sys,difflib
def norm(t):
    t=re.sub(r'[\u0610-\u061A\u064B-\u065F\u0670\u06D6-\u06ED\u0640]','',t)
    t=re.sub('[إأآٱ]','ا',t).replace('ى','ي').replace('ة','ه').replace('ؤ','و').replace('ئ','ي')
    return re.sub(r'[^\u0621-\u064A]','',t)
def sim(a,b): return difflib.SequenceMatcher(None,a,b).ratio()
def analyze(s):
    q=json.load(open(f'q{s}.json')); R=json.load(open(f'prog/asr{s:03d}.json'))
    out={}
    for key,v in R.items():
        k1,k2=key.split('/');i2=int(k2)  # ayah number of k2 ; text index i2-1
        jt=v['jt'];W=[(x,y,norm(t)) for x,y,t in v['w'] if norm(t)]
        if i2<1 or i2>len(q): continue
        T=[norm(w) for w in q[i2-1].split()]; P=[norm(w) for w in q[i2-2].split()] if i2>=2 else []
        after=[w for w in W if w[0]>=jt-0.25]; before=[w for w in W if w[0]<jt-0.25]
        fl=[]
        st=[w for w in W if w[0]<jt-0.25 and w[1]>jt+0.3]
        if st: fl.append('STRADDLE:'+st[0][2])
        if after:
            f=after[0][2]
            s0=sim(f,T[0]); s1=sim(f,T[1]) if len(T)>1 else 0
            if s0<0.5: fl.append(f'HEAD1 {s0:.2f}/{s1:.2f} got={f} want={T[0]}')
        # tail contains next ayah's first word(s)
        if before and T:
            lw=[w[2] for w in before[-2:]]
            if any(sim(x,T[0])>=0.8 and len(T[0])>=3 for x in lw[-1:]) : fl.append('TAILHASNEXT '+lw[-1])
        out[key]=fl
    return out
if __name__=='__main__':
    for s in map(int,sys.argv[1:]):
        o=analyze(s);fl={k:v for k,v in o.items() if v}
        print(s,len(o),'flagged',len(fl))
        for k,v in fl.items(): print(' ',k,v)
