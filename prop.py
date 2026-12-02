import json,ana,fix,bounds,sys,os
for s in map(int,sys.argv[1:]):
    b=bounds.build(s);o=ana.analyze(s);P={}
    for key,fl in o.items():
        if any(f.startswith(('HEAD1','TAILHASNEXT')) for f in fl) and key!='000/001':
            k1,k2=key.split('/');B=b['start'][k2]
            p,why=fix.late_fix(s,k1,k2,B)
            P[key]={'fl':fl,'B':B,'p':p,'why':why};print(s,key,fl,'B=%.2f'%B,p,why,flush=True)
    json.dump(P,open(f'prog/prop{s:03d}.json','w'))
