import json,sys,ana
from ana import norm,sim
def run(s):
    q=json.load(open(f'q{s}.json'));R=json.load(open(f'prog/asr{s:03d}.json'));E=json.load(open(f'prog/edge{s:03d}.json'))
    res={}
    for key,v in R.items():
        k1,k2=key.split('/');i2=int(k2)
        if i2<1 or i2>len(q) or k1=='000': continue
        jt=v['jt'];W=[(x,y,norm(t)) for x,y,t in v['w'] if norm(t)]
        T=[norm(w) for w in q[i2-1].split()];P=[norm(w) for w in q[i2-2].split()]
        loud=E[k1]['tail'][-1]>-40 or E[k2]['head'][0]>-40
        tail=[w for w in W if w[0]<jt-0.3];head=[w for w in W if w[0]>=jt-0.1]
        fl=[]
        if tail and sim(tail[-1][2],T[0])>=0.8 and len(T[0])>=3: fl.append('TAIL_HAS_T0:'+tail[-1][2])
        if head:
            h=head[0][2]
            if len(T)>1 and sim(h,T[1])>=0.8 and sim(h,T[0])<0.6 and len(T[1])>=3: fl.append('HEAD_IS_T1:'+h)
            if loud and len(P[-1])>=3 and sim(h,P[-1])>=0.8: fl.append('HEAD_IS_PLAST:'+h)
        if loud and not fl: pass
        res[key]={'loud':loud,'fl':fl}
    return res
if __name__=='__main__':
    for s in map(int,sys.argv[1:]):
        r=run(s);f={k:v for k,v in r.items() if v['fl']}
        print(s,len(r),'loud',sum(v['loud'] for v in r.values()),'flagged',len(f))
        for k,v in f.items():print(' ',k,v['loud'],v['fl'])
