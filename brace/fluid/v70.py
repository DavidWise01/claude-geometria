# v0+70. Sealed in PREDICTIONS-v0+70.txt (with drawer lookups) before the runs. Fitted ruler on four places; no-cut ruler alongside.
import sys, os, json
HERE=os.path.dirname(os.path.abspath(__file__)); EV=os.path.join(os.path.dirname(HERE),'evidence'); sys.path.insert(0,HERE)
import v66_rulers
RUNS={'r1':('h154-r25-160-gap-43.75-ringonly',1135.65,2.5,25),'r2':('h154-r25-161-gap-43.75-anacentre',1135.65,2.5,25),
      'e':('h147-r25-160-gap-43.75-fresh',1135.65,2.5,25),'ea':('h152-r25-160-gap-43.75-anacentre',1135.65,2.5,25),'eb':('h152-r25-160-gap-43.75-oddgeom',1135.65,2.5,25),
      'o':('h150-r25-161-gap-43.75',1135.65,2.5,25)}
res={}
for k,(n,tc,L,R) in RUNS.items():
    if not os.path.exists(os.path.join(EV,n+'.json')): continue
    res[k]={'run':n,'fit':v66_rulers.fit(n,tc,L,R,1.7,2.3,2.0,places=4),'w2':v66_rulers.fit(n,tc,L,R,1.7,2.3,2.0,key_r='Rc_w2',key_s='shape_w2',places=4)}
    print(k,res[k])
if 'r1' in res:
    res['R1']=abs(res['r1']['fit']-16.344)<=0.02
    for r in ('fit','w2'): res['add_'+r]=round((res['e'][r]-res['ea'][r])+(res['e'][r]-res['r1'][r])-(res['e'][r]-res['eb'][r]),4)   # 0 if the halves add
if 'r2' in res: res['R2']=abs(res['r2']['fit']-16.315)<=0.02; res['odd_climb']=round(res['r2']['fit']-res['o']['fit'],4); res['even_drop']=round(res['e']['fit']-res['ea']['fit'],4)
print({k:res[k] for k in ('R1','add_fit','add_w2','R2','odd_climb','even_drop') if k in res})
json.dump(res,open(os.path.join(EV,'h154-v70.json'),'w'))
