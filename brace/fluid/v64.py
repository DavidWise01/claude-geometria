# v0+64. Sealed in PREDICTIONS-v0+64.txt (with drawer lookups) before the runs. Both rulers reported; fitted default.
import sys, os, json
HERE=os.path.dirname(os.path.abspath(__file__)); EV=os.path.join(os.path.dirname(HERE),'evidence'); sys.path.insert(0,HERE)
import onset
RUNS={'w109':('h109-blind-160-gap-43.75',1135.65,2.5),'w140':('h140-blind-160-gap-43.75-s25',1135.65,2.5),'c5x':('h141-core5-180-gap-36',1217.2,2.0)}
res={}
for k,(n,tc,L) in RUNS.items():
    if not os.path.exists(os.path.join(EV,n+'.json')): continue
    b=onset.both(n,tc,L); res[k]={'run':n,'fit':b['fit']['Rc_rear_128'],'first_row':b['first_row']['Rc_rear_128'],'fit_onset':b['fit']['onset']}; print(k,res[k])
T25=16.488   # h137, the tight 133 box at 5 cells (v0+62)
if 'w140' in res:
    res['T1']=abs(res['w140']['fit']-res['w109']['fit'])<0.02; res['wide_move']=round(res['w140']['fit']-res['w109']['fit'],3)
    res['push5_against_h109']=round(T25-res['w109']['fit'],3); res['push5_against_h140']=round(T25-res['w140']['fit'],3)
if 'c5x' in res:
    res['step9']=round(res['c5x']['fit']-16.271,3); res['T2']=abs(res['step9']-0.702)<=0.03; res['steps']=[0.691,0.702,res['step9']]
print({k:res[k] for k in ('T1','wide_move','push5_against_h109','push5_against_h140','step9','T2') if k in res})
json.dump(res,open(os.path.join(EV,'h140-v64.json'),'w'))
