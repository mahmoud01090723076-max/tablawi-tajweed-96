import asr,loc,ana,numpy as np,json,sys,recut
SR=16000
def dips(a,t0,lo,hi,st=0.02):
    n=int(SR*st);out=[]
    i0=int((lo-t0)*SR);i1=int((hi-t0)*SR)
    for i in range(max(0,i0),min(len(a)-n,i1),n//2):
        out.append((20*np.log10(np.sqrt(np.mean(a[i:i+n]**2))+1e-6),t0+(i+n/2)/SR))
    return out
def region(s,B,pre=10,post=8):
    t0=max(0,B-pre);a=asr.load(f'/tmp/src/{s:03d}.mp3',t0,pre+post)
    W=[(t0+x,t0+y,ana.norm(t)) for x,y,t in asr.asr(a)];return t0,a,W
def propose(s,k2,B,verbose=True):
    q=json.load(open(f'q{s}.json'));i2=int(k2);T=[ana.norm(w) for w in q[i2-1].split()]
    t0,a,W=region(s,B)
    cands=[(x,y,w) for x,y,w in W if ana.sim(w,T[0])>=0.7 and B-8<=x<=B+4]
    if verbose: print('words',[(round(x,1),w) for x,y,w in W]);print('cands',cands)
    return t0,a,W,cands
