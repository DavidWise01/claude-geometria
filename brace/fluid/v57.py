# v0+57. Sealed in PREDICTIONS-v0+57.txt: V1-V3 (first-row ruler, v49) before the runs; W1-W2 (fitted ruler, v57_fit)
# appended before any run output was read. Radii in 128^3 cells.
import sys, os, json
HERE=os.path.dirname(os.path.abspath(__file__)); EV=os.path.join(os.path.dirname(HERE),'evidence'); sys.path.insert(0,HERE)
import v49, v57_fit
C4={18:16.435,18.5:16.457,19:16.54}
RUNS=[('g18','h129-core5-128-gap-36-shift',1217.2,18),('g19','h129-core5-128-gap-38-shift',1378.4,19),
      ('s12','h130-core5-128-gap-37-s12',1297,18.5),('s25','h130-core5-128-gap-37-s25',1297,18.5),('s50','h130-core5-128-gap-37-s50',1297,18.5),
      ('s0','h124-core5-128-gap-37',1297,18.5),('s37','h127-core5-128-gap-37-shift',1297,18.5),('g18_0','h122-core5-128-gap-36',1217.2,18),('g19_0','h120-core5-128-gap-38',1378.4,19)]
res={}
for key,n,tc,g in RUNS:
    if not os.path.exists(os.path.join(EV,n+'.json')): continue
    o=v49.onset(n,tc); f=v57_fit.fitonset(n,tc)
    res[key]={'run':n,'gap':g,'first_row':o,'step':round(o['Rc_rear']-C4[g],3),'fit':f}; print(key,res[key])
hi=lambda k:res[k]['step']>0.574
if 'g18' in res: res['V1']=hi('g18')
if 'g19' in res: res['V2']=not hi('g19')
if all(k in res for k in ('s12','s25','s50')):
    seq=[hi(k) for k in ('s0','s12','s25','s37','s50')]; res['V3']={'branches':seq,'lit':sum(seq[i]!=seq[i+1] for i in range(4))==1 and not seq[0] and seq[-1]}
    res['W1']=all(16.93<=res[k]['fit']['Rc_rear_128']<=17.09 for k in ('s12','s25','s50'))
if 'g18' in res and 'g19' in res:
    res['W2']=abs(res['g18']['fit']['Rc_rear_128']-17.083)<0.1 and abs(res['g19']['fit']['Rc_rear_128']-17.108)<0.1
print({k:res[k] for k in ('V1','V2','V3','W1','W2') if k in res})
json.dump(res,open(os.path.join(EV,'h129-v57.json'),'w'))
