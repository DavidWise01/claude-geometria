# v0+68. Sealed in PREDICTIONS-v0+68.txt (with drawer lookups) before the runs. Fitted ruler; no-cut ruler alongside.
import sys, os, json
HERE=os.path.dirname(os.path.abspath(__file__)); EV=os.path.join(os.path.dirname(HERE),'evidence'); sys.path.insert(0,HERE)
import v66_rulers
RUNS={'nyq':('h149-r25-160-gap-43.75-nyq0',1135.65,2.5,25),'e158':('h150-r24.5-158-gap-42.875',1135.65,2.45,24.5),'o161':('h150-r25-161-gap-43.75',1135.65,2.5,25),
      'c4':('h151-core4-154-gap-37-s25',1297,2.0,20),'c5':('h151-core5-154-gap-37-s25',1297,2.0,20)}
res={}
for k,(n,tc,L,R) in RUNS.items():
    if not os.path.exists(os.path.join(EV,n+'.json')): continue
    res[k]={'run':n,'fit':v66_rulers.fit(n,tc,L,R,1.7,2.3,2.0)}
    try: res[k]['w2']=v66_rulers.fit(n,tc,L,R,1.7,2.3,2.0,key_r='Rc_w2',key_s='shape_w2')
    except Exception: res[k]['w2']=None
    print(k,res[k])
if 'e158' in res: res['P1a']=abs(res['e158']['fit']-16.385)<=0.03
if 'o161' in res: res['P1b']=abs(res['o161']['fit']-16.276)<=0.03
if 'nyq' in res: res['P2']=abs(res['nyq']['fit']-16.276)<=0.03
if 'c4' in res and 'c5' in res: res['step185s']=round(res['c5']['fit']-res['c4']['fit'],3); res['P3']=abs(res['step185s']-0.612)<=0.03
print({k:res[k] for k in ('P1a','P1b','P2','step185s','P3') if k in res})
json.dump(res,open(os.path.join(EV,'h149-v68.json'),'w'))
