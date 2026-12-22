# v0+59. Sealed in PREDICTIONS-v0+59.txt before the runs. Both rulers reported (onset.both); fitted is the default.
# L = 2 for every run here, so all radii are in the same lattice cells as the 128^3 runs (the 107 box has the same cell).
import sys, os, json
HERE=os.path.dirname(os.path.abspath(__file__)); EV=os.path.join(os.path.dirname(HERE),'evidence'); sys.path.insert(0,HERE)
import onset
RUNS={'box107':('h132-r20-107-gap-35',1135.65),'c7m':('h133-core7-128-gap-35-s25',1135.65),'c8m':('h133-core8-128-gap-35-s25',1135.65)}
res={}
for k,(n,tc) in RUNS.items():
    if not os.path.exists(os.path.join(EV,n+'.json')): continue
    b=onset.both(n,tc,2.0); res[k]={'run':n,'fit':b['fit']['Rc_rear_128'],'first_row':b['first_row']['Rc_rear_128'],'fit_onset':b['fit']['onset']}; print(k,res[k])
if 'box107' in res: res['Y1']=abs(res['box107']['fit']-16.587)<=0.12
if 'c7m' in res and 'c8m' in res:
    res['Y2']=res['c8m']['fit']<res['c7m']['fit']; res['Y2b']=abs(res['c7m']['fit']-17.932)<=0.03 and abs(res['c8m']['fit']-17.883)<=0.03
print({k:res[k] for k in ('Y1','Y2','Y2b') if k in res})
json.dump(res,open(os.path.join(EV,'h132-v59.json'),'w'))
