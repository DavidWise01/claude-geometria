# v0+67. Sealed in PREDICTIONS-v0+67.txt (with drawer lookups) before the runs. Fitted ruler default; the no-cut ruler
# (Rc_w2, shape_w2) on every wide run that records it (N1).
import sys, os, json
HERE=os.path.dirname(os.path.abspath(__file__)); EV=os.path.join(os.path.dirname(HERE),'evidence'); sys.path.insert(0,HERE)
import onset, v66_rulers
RUNS={'k1':('h147-r25-160-gap-43.75-fresh',1135.65,2.5,25),'k2':('h147-r24s-154-gap-42-fresh',1300,2.0,24),
      'w245':('h145-r24.5-157-gap-42.875',1135.65,2.45,24.5),'w255':('h145-r25.5-163-gap-44.625',1135.65,2.55,25.5),
      'c4':('h148-core4-154-gap-37',1297,2.0,20),'c5':('h148-core5-154-gap-37',1297,2.0,20)}
res={}
for k,(n,tc,L,R) in RUNS.items():
    if not os.path.exists(os.path.join(EV,n+'.json')): continue
    res[k]={'run':n,'fit':v66_rulers.fit(n,tc,L,R,1.7,2.3,2.0)}
    try: res[k]['w2']=v66_rulers.fit(n,tc,L,R,1.7,2.3,2.0,key_r='Rc_w2',key_s='shape_w2')
    except Exception as e: res[k]['w2']=None
    print(k,res[k])
if 'k1' in res: res['K1']=abs(res['k1']['fit']-16.385)<=0.02
if 'k2' in res: res['K2']=abs(res['k2']['fit']-16.386)<=0.02
w=[res[k]['w2'] for k in ('w245','w255','k1','k2') if k in res and res[k].get('w2') is not None]
if len(w)==4: res['N1_spread']=round(max(w)-min(w),3); res['N1']=res['N1_spread']<=0.02
if 'c4' in res and 'c5' in res: res['step185']=round(res['c5']['fit']-res['c4']['fit'],3); res['F1']=abs(res['step185']-0.527)<=0.03
print({k:res[k] for k in ('K1','K2','N1_spread','N1','step185','F1') if k in res})
json.dump(res,open(os.path.join(EV,'h147-v67.json'),'w'))
