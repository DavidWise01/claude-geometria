# v0+51. Sealed in PREDICTIONS-v0+51.txt before the runs. Onset by v49.onset (unchanged).
import sys, os, json
HERE=os.path.dirname(os.path.abspath(__file__)); EV=os.path.join(os.path.dirname(HERE),'evidence'); sys.path.insert(0,HERE)
import v49
res={}
for key,name,ref in (('core3','h116-core3-128-gap-35',1135.6),('core6','h116-core6-128-gap-35',1135.6),('g25','h116-onset-128-gap-50',2631.0)):
    if os.path.exists(os.path.join(EV,name+'.json')):
        o=v49.onset(name,ref); res[key]={'run':name,'ref_pass':ref,**(o or {'onset':None,'Rc_rear':None})}; print(key,res[key])
band=lambda k,lo,hi:k in res and res[k].get('Rc_rear') is not None and lo<=res[k]['Rc_rear']<=hi
if 'core3' in res: res['P1']=band('core3',15.07,16.07)
if 'core6' in res: res['P2']=band('core6',17.40,18.40)
if 'g25' in res:
    t=res['g25'].get('onset'); res['P3']={'onset':t,'forecast':1224.6,'err_pct':None if t is None else round((t-1224.6)/1224.6*100,2),'lit':t is not None and 1175.6<=t<=1273.6}
print({k:res[k] for k in ('P1','P2','P3') if k in res})
json.dump(res,open(os.path.join(EV,'h116-v51.json'),'w'))
