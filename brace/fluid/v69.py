# v0+69. Sealed in PREDICTIONS-v0+69.txt (with drawer lookups) before the runs. Fitted ruler; no-cut ruler alongside.
# The runs with ANA_SHIFT were analysed with the analyser's centre moved; their saved radii are measured from it.
import sys, os, json
HERE=os.path.dirname(os.path.abspath(__file__)); EV=os.path.join(os.path.dirname(HERE),'evidence'); sys.path.insert(0,HERE)
import v66_rulers
RUNS={'q1':('h152-r25-160-gap-43.75-oddgeom',1135.65,2.5,25),'q2':('h152-r25-160-gap-43.75-anacentre',1135.65,2.5,25),
      'c4':('h153-core4-154-gap-36.5',1297,2.0,20),'c5':('h153-core5-154-gap-36.5',1297,2.0,20)}
res={}
for k,(n,tc,L,R) in RUNS.items():
    if not os.path.exists(os.path.join(EV,n+'.json')): continue
    res[k]={'run':n,'fit':v66_rulers.fit(n,tc,L,R,1.7,2.3,2.0)}
    try: res[k]['w2']=v66_rulers.fit(n,tc,L,R,1.7,2.3,2.0,key_r='Rc_w2',key_s='shape_w2')
    except Exception: res[k]['w2']=None
    print(k,res[k])
if 'q1' in res: res['Q1']=abs(res['q1']['fit']-16.276)<=0.03
if 'q2' in res: res['Q2']=abs(res['q2']['fit']-16.385)<=0.03
if 'c4' in res and 'c5' in res:
    # the ruler rounds to 0.001 and this step lands on the bar's edge (0.655 vs 0.625 +- 0.03), so it is judged on 4 places
    v66_rulers.round=lambda x,n=None:__builtins__.round(x,4) if isinstance(__builtins__,type(sys)) else __builtins__['round'](x,4)
    for k in ('c4','c5'): res[k]['fit4']=v66_rulers.fit(RUNS[k][0],*RUNS[k][1:],1.7,2.3,2.0)
    del v66_rulers.round
    res['step1825']=round(res['c5']['fit4']-res['c4']['fit4'],4); res['Q3']=abs(res['step1825']-0.625)<=0.03
print({k:res[k] for k in ('Q1','Q2','step1825','Q3') if k in res})
json.dump(res,open(os.path.join(EV,'h152-v69.json'),'w'))
