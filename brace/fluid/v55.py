# v0+55. Sealed in PREDICTIONS-v0+55.txt before the runs. Onset by v49.onset (unchanged). Radii in 128^3 cells.
import sys, os, json
HERE=os.path.dirname(os.path.abspath(__file__)); EV=os.path.join(os.path.dirname(HERE),'evidence'); sys.path.insert(0,HERE)
import v49
res={}
for key,name,ref in (('c4','h124-core4-128-gap-37',1297.0),('c5','h124-core5-128-gap-37',1297.0),('T3','h125-r24s-128-gap-42',1300.0)):
    if not os.path.exists(os.path.join(EV,name+'.json')): continue
    o=v49.onset(name,ref,L=2.0); res[key]={'run':name,**(o or {})}; print(key,res[key])
if 'c4' in res and 'c5' in res and res['c4'].get('Rc_rear') and res['c5'].get('Rc_rear'):
    st=round(res['c5']['Rc_rear']-res['c4']['Rc_rear'],3); res['T1']={'step':st,'sealed_over':0.574,'lit':st>0.574}; print('T1',res['T1'])
if res.get('T3',{}).get('Rc_rear'): r=res['T3']['Rc_rear']; res['T3']['band']=[19.2,20.2]; res['T3']['lit']=19.2<=r<=20.2; print('T3 lit',res['T3']['lit'])
json.dump(res,open(os.path.join(EV,'h124-v55.json'),'w'))
