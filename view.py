import asr,bounds,json,sys,numpy as np,ana
s=int(sys.argv[1]);k=sys.argv[2];pre=float(sys.argv[3]) if len(sys.argv)>3 else 5;post=float(sys.argv[4]) if len(sys.argv)>4 else 3
b=bounds.build(s);B=b['start'][k];t0=B-pre-1
a=asr.load(f'/tmp/src/{s:03d}.mp3',t0,pre+post+1+1)
W=asr.asr(a);q=json.load(open(f'q{s}.json'));i=int(k)
print('B=%.2f'%B,'ayah',i,'first:',q[i-1].split()[:3],'| prev last:',q[i-2].split()[-2:])
print(' '.join(f'{t0+x:.1f}:{ana.norm(t)}' for x,y,t in W))
n=800;fr=[20*np.log10(np.sqrt(np.mean(a[j:j+n]**2))+1e-6) for j in range(0,len(a)-n+1,n)]
for j in range(0,len(fr),20):print(f'{t0+j*0.05:.2f}:',' '.join(f'{x:.0f}' for x in fr[j:j+20]))
