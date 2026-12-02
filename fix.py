import asr,loc,ana,refine,recut,bounds,json,os,numpy as np,sys
SR=16000
def plateau(a,t0,lo,hi):
    n=int(SR*0.05);fr=[];
    for i in range(int((lo-t0)*SR),int((hi-t0)*SR)-n,n//2):
        fr.append((t0+(i+n/2)/SR,20*np.log10(np.sqrt(np.mean(a[i:i+n]**2))+1e-6)))
    if not fr:return None
    # 0.2s smoothing
    e=np.array([x[1] for x in fr]);sm=np.convolve(e,np.ones(5)/5,'same')
    j=int(np.argmin(sm));m=sm[j];l=r=j
    while l>0 and sm[l-1]<m+4:l-=1
    while r<len(sm)-1 and sm[r+1]<m+4:r+=1
    return (fr[l][0]+fr[r][0])/2,float(m),fr[r][0]-fr[l][0]
def first_ok(s,path,want,n=9):
    a=asr.load(path);h=[ana.norm(t) for _,_,t in asr.asr(a[:int(n*SR)])]
    # skip leading hallucinations: take first token with len>=2
    return h[:3],(max(ana.sim(h[0],want),0) if h else 0)
def late_fix(s,k1,k2,B,verbose=True):
    """next ayah's first word sits before B (in tail of k1): propose earlier cut"""
    t0,a,W,c=refine.propose(s,k2,B,verbose=False)
    if not c: return None,'no-cand'
    x=c[-1][0] if False else min(c,key=lambda z:abs(z[0]-B))[0]
    if x>B-0.15: return None,'onset-not-before-B'
    p=plateau(a,t0,x-1.5,x+0.05)
    if p is None:return None,'no-plateau'
    return p,'ok'
