import loc,asr,glob,os,json,sys
def build(s):
    p=f'prog/bounds{s:03d}.json'
    if os.path.exists(p): return json.load(open(p))
    ks=sorted(os.path.basename(f)[3:6] for f in glob.glob(f'/tmp/repo/{s:03d}*.mp3'))
    D={k:asr.dur(f'/tmp/repo/{s:03d}{k}.mp3') for k in ks}
    # speech-bearing file for first locate
    st={};t=None;full=False
    first=loc.locate(s,ks[1])[0]-D[ks[0]]  # file 000 start assumed contiguous
    t=first
    for k in ks: st[k]=t;t+=D[k]
    bad=[]
    for k in [ks[1],ks[len(ks)//4],ks[len(ks)//2],ks[3*len(ks)//4],ks[-1]]:
        l=loc.locate(s,k,hint=st[k])
        if abs(l[0]-st[k])>0.05 or l[1]<0.9: bad.append((k,l[0]-st[k],l[1]))
    if bad:
        print(s,'NOT TILED',bad); 
        for k in ks:
            l=loc.locate(s,k,hint=st[k]);st[k]=l[0]
    json.dump({'start':st,'dur':D},open(p,'w'));print(s,'bounds ok',len(ks))
    return json.load(open(p))
if __name__=='__main__':
    for s in map(int,sys.argv[1:]): build(s)
