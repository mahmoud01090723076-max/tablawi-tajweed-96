import asr,recut,bounds,json,sys,ana,numpy as np
SR=16000
def apply(s,k1,k2,T,verify=True):
    b=bounds.build(s);ks=sorted(b['start'])
    A=b['start'][k1];i=ks.index(k2);E=b['start'][ks[i+1]] if i+1<len(ks) else b['start'][k2]+b['dur'][k2]
    assert A<T<E,(A,T,E)
    recut.enc(s,[(A,T)],f'out/{s:03d}{k1}.mp3');recut.enc(s,[(T,E)],f'out/{s:03d}{k2}.mp3')
    q=json.load(open(f'q{s}.json'))
    for k,(a0,a1) in ((k1,(A,T)),(k2,(T,E))):
        pass
    res={}
    if verify:
        h=asr.asr(asr.load(f'out/{s:03d}{k2}.mp3',0,9));t=asr.asr(asr.load(f'out/{s:03d}{k1}.mp3',max(0,T-A-9),9))
        res=('HEAD '+' '.join(ana.norm(w) for _,_,w in h[:4]),'TAIL '+' '.join(ana.norm(w) for _,_,w in t[-3:]))
        print(s,k1,k2,'T=%.2f'%T,'want head:',q[int(k2)-1].split()[:3],'tail:',q[int(k1)-1].split()[-2:]);print('  ',res)
    b['start'][k2]=T;b['dur'][k1]=T-A;b['dur'][k2]=E-T
    json.dump(b,open(f'prog/bounds{s:03d}.json','w'))
if __name__=='__main__':
    apply(int(sys.argv[1]),sys.argv[2],sys.argv[3],float(sys.argv[4]))
