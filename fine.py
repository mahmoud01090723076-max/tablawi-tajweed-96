import asr,numpy as np,sys
s=int(sys.argv[1]);t0=float(sys.argv[2]);t1=float(sys.argv[3]);st=float(sys.argv[4]) if len(sys.argv)>4 else 0.05
a=asr.load(f'/tmp/src/{s:03d}.mp3',t0,t1-t0);n=int(16000*st)
fr=[20*np.log10(np.sqrt(np.mean(a[i:i+n]**2))+1e-6) for i in range(0,len(a)-n+1,n)]
for j in range(0,len(fr),10): print(f'{t0+j*st:.2f}:',' '.join(f'{x:.0f}' for x in fr[j:j+10]))
