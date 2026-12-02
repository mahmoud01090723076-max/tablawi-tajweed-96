import asr,numpy as np,json,os,glob,sys
def db(x): return float(20*np.log10(np.sqrt(np.mean(x**2))+1e-6)) if len(x) else -120.0
def frames(a,n=1600): return [db(a[i:i+n]) for i in range(0,len(a)-n+1,n)]  # 0.1s
for s in range(40,57):
    out=f'prog/edge{s:03d}.json'
    if os.path.exists(out): continue
    E={}
    for f in sorted(glob.glob(f'/tmp/repo/{s:03d}*.mp3')):
        k=os.path.basename(f)[3:6]
        a=asr.load(f)
        fr=frames(a)
        E[k]={'dur':len(a)/16000,'head':fr[:30],'tail':fr[-30:]}
    json.dump(E,open(out,'w'));print(s,len(E),flush=True)
