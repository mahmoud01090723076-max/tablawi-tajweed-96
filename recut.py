import subprocess,asr,loc,numpy as np,json,os
def enc(s,segs,out):
    src=f'/tmp/src/{s:03d}.mp3'
    fc=''.join(f'[0:a]atrim=start={a:.4f}:end={b:.4f},asetpts=PTS-STARTPTS[s{i}];' for i,(a,b) in enumerate(segs))
    fc+=''.join(f'[s{i}]' for i in range(len(segs)))+f'concat=n={len(segs)}:v=0:a=1[o]'
    subprocess.run(['ffmpeg','-v','error','-y','-i',src,'-filter_complex',fc,'-map','[o]','-ac','1','-ar','44100','-c:a','libmp3lame','-b:a','96k',out],check=True)
def silruns(s,t0,t1,min_len=2.0):
    a=asr.load(f'/tmp/src/{s:03d}.mp3',t0,t1-t0);n=160;runs=[];i=None
    z=[np.abs(a[j:j+n]).max()<1e-4 for j in range(0,len(a)-n+1,n)]
    for j,v in enumerate(z+[False]):
        if v and i is None:i=j
        if not v and i is not None:
            if (j-i)*0.01>=min_len:runs.append((t0+i*0.01,t0+j*0.01))
            i=None
    return runs
