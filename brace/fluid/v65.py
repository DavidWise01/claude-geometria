# v0+65. Sealed in PREDICTIONS-v0+65.txt (with drawer lookups) before the runs. Both rulers reported; fitted default.
import sys, os, json
HERE=os.path.dirname(os.path.abspath(__file__)); EV=os.path.join(os.path.dirname(HERE),'evidence'); sys.path.insert(0,HERE)
import onset
RUNS={'t137':('h137-r25-133-gap-43.75',1135.65,2.5),'t142':('h142-r25-133-gap-43.75-s25',1135.65,2.5),
      't26':('h143-r26-139-gap-45.5',1135.65,2.6),'w26':('h143-r26-167-gap-45.5',1135.65,2.6),
      'c4':('h144-core4-154-gap-38',1378.4,2.0),'c5':('h144-core5-154-gap-38',1378.4,2.0)}
res={}
for k,(n,tc,L) in RUNS.items():
    if not os.path.exists(os.path.join(EV,n+'.json')): continue
    b=onset.both(n,tc,L); res[k]={'run':n,'fit':b['fit']['Rc_rear_128'],'first_row':b['first_row']['Rc_rear_128'],'fit_onset':b['fit']['onset']}; print(k,res[k])
if 't142' in res: res['S1_move']=round(res['t142']['fit']-res['t137']['fit'],3); res['S1']=abs(res['S1_move'])<0.02
if 't26' in res and 'w26' in res: res['push26']=round(res['t26']['fit']-res['w26']['fit'],3); res['S2']=0.10<=res['push26']<=0.20; res['pushes']={'24':0.205,'25':0.101,'26':res['push26']}
if 'c4' in res and 'c5' in res: res['step19']=round(res['c5']['fit']-res['c4']['fit'],3); res['S3']=abs(res['step19']-0.528)<=0.03
print({k:res[k] for k in ('S1_move','S1','push26','S2','step19','S3') if k in res})
json.dump(res,open(os.path.join(EV,'h142-v65.json'),'w'))
