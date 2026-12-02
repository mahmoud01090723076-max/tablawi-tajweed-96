import asr,numpy as np,json,os,glob,sys,time
SR=16000
def trim_tail(a,keep=0.2):
    n=1600; i=len(a)
    while i>=n and np.sqrt(np.mean(a[i-n:i]**2))<1e-4: i-=n
    return a[:min(len(a),i+int(keep*SR))]
def trim_head(a,keep=0.2):
    n=1600; i=0
    while i+n<=len(a) and np.sqrt(np.mean(a[i:i+n]**2))<1e-4: i+=n
    return a[max(0,i-int(keep*SR)):]
def clip(s,k1,k2,W=5.0):
    f1=f'/tmp/repo/{s:03d}{k1}.mp3';f2=f'/tmp/repo/{s:03d}{k2}.mp3'
    d1=asr.dur(f1)
    a=trim_tail(asr.load(f1,max(0,d1-W-6),W+6))[-int(W*SR):]
    b=trim_head(asr.load(f2,0,W+6))[:int(W*SR)]
    return a,b
if __name__=='__main__':
    surahs=[int(x) for x in sys.argv[1:]] or range(40,57)
    for s in surahs:
        out=f'prog/asr{s:03d}.json'
        R=json.load(open(out)) if os.path.exists(out) else {}
        ks=sorted(os.path.basename(f)[3:6] for f in glob.glob(f'/tmp/repo/{s:03d}*.mp3'))
        for k1,k2 in zip(ks,ks[1:]):
            key=f'{k1}/{k2}'
            if key in R: continue
            a,b=clip(s,k1,k2)
            w=asr.asr(np.concatenate([a,b]))
            R[key]={'jt':len(a)/SR,'w':[(round(float(x),2),round(float(y),2),t) for x,y,t in w]}
            if len(R)%5==0: json.dump(R,open(out+'.tmp','w'),ensure_ascii=False);os.replace(out+'.tmp',out)
        json.dump(R,open(out+'.tmp','w'),ensure_ascii=False);os.replace(out+'.tmp',out)
        print(s,len(R),time.strftime('%H:%M:%S'),flush=True)
