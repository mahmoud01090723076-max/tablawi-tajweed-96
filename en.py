import asr,numpy as np,sys
def prof(f,ss,t,step=0.25):
    a=asr.load(f,ss,t);n=int(16000*step)
    return [20*np.log10(np.sqrt(np.mean(a[i:i+n]**2))+1e-6) for i in range(0,len(a)-n+1,n)]
if __name__=='__main__':
    f,ss,t=sys.argv[1],float(sys.argv[2]),float(sys.argv[3])
    p=prof(f,ss,t);print(f,ss);print(' '.join(f'{x:.0f}' for x in p))
