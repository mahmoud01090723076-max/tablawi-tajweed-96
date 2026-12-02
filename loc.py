import numpy as np,subprocess,os,asr
from scipy.signal import fftconvolve
R=4000
def dec(f,ss=None,t=None,sr=R):
    c=['ffmpeg','-v','error']
    if ss is not None:c+=['-ss',f'{ss:.3f}']
    if t is not None:c+=['-t',f'{t:.3f}']
    c+=['-i',f,'-ac','1','-ar',str(sr),'-f','f32le','-']
    return np.frombuffer(subprocess.check_output(c),dtype=np.float32)
_S={}
def src(s):
    if s not in _S:
        p=f'/tmp/work/src{s:03d}.npy'
        if not os.path.exists(p): np.save(p,dec(f'/tmp/src/{s:03d}.mp3'))
        _S[s]=np.load(p)
    return _S[s]
def locate(s,k,hint=None,W=3.0,off_list=None):
    """return (source start time of file, score). tries several windows inside file"""
    f=f'/tmp/repo/{s:03d}{k}.mp3';a=dec(f);S=src(s)
    best=None
    # pick loudest windows
    n=int(W*R);cands=[]
    for i in range(0,max(1,len(a)-n),R):
        w=a[i:i+n]; cands.append((float(np.sqrt(np.mean(w**2))),i))
    cands.sort(reverse=True)
    for e,i in cands[:2]:
        w=a[i:i+n]; w=w-w.mean(); n=len(w)
        lo,hi=(0,len(S)) if hint is None else (max(0,int((hint-60)*R)),min(len(S),int((hint+60)*R)+n))
        seg=S[lo:hi]
        num=fftconvolve(seg,w[::-1],mode='valid')
        cs=np.concatenate([[0],np.cumsum(seg.astype(np.float64)**2)])
        den=np.sqrt((cs[n:]-cs[:-n])[:len(num)]*np.sum(w**2))+1e-1
        nc=num/den;j=int(np.argmax(nc));sc=float(nc[j])
        t=(lo+j-i)/R
        if best is None or sc>best[1]:best=(t,sc)
    return best
if __name__=='__main__':
    import sys
    s=int(sys.argv[1])
    for k in sys.argv[2:]:
        print(s,k,locate(s,k),asr.dur(f'/tmp/repo/{s:03d}{k}.mp3'))
