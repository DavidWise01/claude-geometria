# v0+58. Sealed in PREDICTIONS-v0+58.txt before the runs and before any fitted re-score. Every value is reported by
# both rulers (onset.both): 'fit' is the default; 'first_row' is the retired v49 ruler. Radii in 128^3 cells.
# Passes are the ones each run's own page used.
import sys, os, json
HERE=os.path.dirname(os.path.abspath(__file__)); EV=os.path.join(os.path.dirname(HERE),'evidence'); sys.path.insert(0,HERE)
import onset
RUNS={'c3':('h116-core3-128-gap-35',1135.65,2.0),'c4':('h105-blind-128-gap-35',1135.65,2.0),'c5':('h114-thick-128-gap-35',1135.65,2.0),'c6':('h116-core6-128-gap-35',1135.65,2.0),
      'c7':('h118-core7-128-gap-35',1135.65,2.0),'c8':('h120-core8-128-gap-35',1135.65,2.0),'c8f':('h122-core8-160-gap-43.75',1135.6,2.5),
      'r24':('h123-r24-128-gap-35',1135.6,2.0),'r24s':('h125-r24s-128-gap-42',1300.0,2.0),'r24sf':('h126-r24s-160-gap-52.5',2031.0,2.5),
      'n25':('h131-core4-128-gap-36-s25',1217.2,2.0),'n50':('h131-core4-128-gap-36-s50',1217.2,2.0)}
res={}
for k,(n,tc,L) in RUNS.items():
    if not os.path.exists(os.path.join(EV,n+'.json')): continue
    b=onset.both(n,tc,L); res[k]={'run':n,'fit':b['fit']['Rc_rear_128'],'first_row':b['first_row']['Rc_rear_128'],'fit_onset':b['fit']['onset'],'first_onset':b['first_row']['onset']}; print(k,res[k])
f=lambda k:res[k]['fit']
if 'n25' in res: res['X1']=abs(f('n25')-16.39)<=0.05
if 'n50' in res: res['X2']=abs(f('n50')-16.39)<=0.05
res['X3']=f('c8')<f('c7') and f('c8f')<f('c7')
res['X4']=abs(f('r24s')-19.603)<=0.2 and abs(f('r24sf')-19.603)<=0.2
res['X5']=all(f('c%d'%(i+1))-f('c%d'%i)>0 for i in range(3,7))
res['X6']=18.74<=f('r24')<=20.66
print({k:res[k] for k in ('X1','X2','X3','X4','X5','X6') if k in res})
json.dump(res,open(os.path.join(EV,'h131-v58.json'),'w'))
