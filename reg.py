import asr,loc,numpy as np,sys,json
s=int(sys.argv[1]);t0=float(sys.argv[2]);t1=float(sys.argv[3])
q=json.load(open(f'q{s}.json'))
a=asr.load(f'/tmp/src/{s:03d}.mp3',t0,t1-t0)
w=asr.asr(a)
print(' '.join(f'{t0+x:.1f}-{t0+y:.1f}:{t}' for x,y,t in w))
# energy dips: 0.1s frames
n=1600;fr=[20*np.log10(np.sqrt(np.mean(a[i:i+n]**2))+1e-6) for i in range(0,len(a)-n+1,n)]
print('dB/0.1s from',t0);print(' '.join(f'{x:.0f}' for x in fr))
