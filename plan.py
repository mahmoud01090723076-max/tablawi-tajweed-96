import asr,ana,json,numpy as np
SR=16000
def smooth(a,t0,lo,hi):
    n=int(SR*0.05);fr=[]
    for i in range(max(0,int((lo-t0)*SR)),min(len(a)-n,int((hi-t0)*SR)),n//2):
        fr.append((t0+(i+n/2)/SR,20*np.log10(np.sqrt(np.mean(a[i:i+n]**2))+1e-6)))
    return fr
def plat(fr,floor=None):
    e=np.array([x[1] for x in fr]);sm=np.convolve(e,np.ones(3)/3,'same');sm[0]=sm[1];sm[-1]=sm[-2]
    fl=floor if floor is not None else np.percentile(sm,5)
    thr=fl+6;best=None;i=0
    while i<len(sm):
        if sm[i]<thr:
            j=i
            while j+1<len(sm) and sm[j+1]<thr:j+=1
            w=fr[j][0]-fr[i][0]
            if best is None or w>best[0]:best=(w,i,j)
            i=j+1
        else:i+=1
    if best is None:
        j=int(np.argmin(sm));return fr[j][0],float(sm[j]),fr[j][0],fr[j][0]
    w,i,j=best;return (fr[i][0]+fr[j][0])/2,float(np.mean(sm[i:j+1])),fr[i][0],fr[j][0]
def plan(s,k2,B,pre=10,post=9):
    q=json.load(open(f'q{s}.json'));i2=int(k2)
    T=[ana.norm(w) for w in q[i2-1].split()];P=[ana.norm(w) for w in q[i2-2].split()] if i2>=2 else []
    t0=max(0,B-pre);a=asr.load(f'/tmp/src/{s:03d}.mp3',t0,pre+post)
    W=[(t0+x,t0+y,ana.norm(t)) for x,y,t in asr.asr(a)];W=[w for w in W if w[2]]
    near=lambda w:B-6<=w[0]<=B+4
    t0c=[w for w in W if near(w) and ana.sim(w[2],T[0])>=0.7]
    plc=[w for w in W if P and near(w) and ana.sim(w[2],P[-1])>=0.7 and len(P[-1])>=3]
    info={'B':B,'T0':[round(w[0],2) for w in t0c],'PL':[(round(w[0],2),round(w[1],2)) for w in plc],'words':[(round(w[0],1),w[2]) for w in W if B-3<=w[0]<=B+3]}
    if plc and t0c:
        p=plc[-1];x=[w for w in t0c if w[0]>p[0]]
        if not x: return None,'order',info
        x=x[0][0]; lo=p[0]+0.3;hi=x+0.1
    elif t0c:
        x=min(t0c,key=lambda w:abs(w[0]-B))[0];lo=x-1.5;hi=x+0.1
    else: return None,'nocand',info
    FLOOR=np.percentile([x[1] for x in smooth(a,t0,t0,t0+pre+post)],5)
    fr=smooth(a,t0,lo,hi)
    if len(fr)<4: return None,'short',info
    c,m,l,r=plat(fr,FLOOR);info.update(cut=round(c,2),depth=round(m,1),pl=(round(l,2),round(r,2)))
    inside=l-0.05<=B<=r+0.05
    return (None if inside else c),('ok-in-plateau' if inside else 'move'),info
