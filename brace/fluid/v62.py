# v0+62. Sealed in PREDICTIONS-v0+62.txt (with drawer lookups) before the runs. Both rulers reported; fitted default.
import sys, os, json
HERE=os.path.dirname(os.path.abspath(__file__)); EV=os.path.join(os.path.dirname(HERE),'evidence'); sys.path.insert(0,HERE)
import onset
RUNS={'c4w':('h136-core4-154-gap-36',1217.2,2.0),'c5w':('h136-core5-154-gap-36',1217.2,2.0),'t25':('h137-r25-133-gap-43.75',1135.65,2.5)}
res={}
for k,(n,tc,L) in RUNS.items():
    if not os.path.exists(os.path.join(EV,n+'.json')): continue
    b=onset.both(n,tc,L); res[k]={'run':n,'fit':b['fit']['Rc_rear_128'],'first_row':b['first_row']['Rc_rear_128'],'fit_onset':b['fit']['onset']}; print(k,res[k])
if 'c4w' in res: res['V1']=abs(res['c4w']['fit']-16.392)<=0.05
if 'c5w' in res: res['V1b']=abs(res['c5w']['fit']-17.083)<=0.05
if 't25' in res: res['V2']=res['t25']['fit']>=16.535
print({k:res[k] for k in ('V1','V1b','V2') if k in res})
json.dump(res,open(os.path.join(EV,'h136-v62.json'),'w'))
