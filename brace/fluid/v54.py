# v0+54. Sealed in PREDICTIONS-v0+54.txt before the runs. Onset by v49.onset (unchanged). Radii in 128^3 cells.
import sys, os, json
HERE=os.path.dirname(os.path.abspath(__file__)); EV=os.path.join(os.path.dirname(HERE),'evidence'); sys.path.insert(0,HERE)
import v49
res={}
for key,name,ref,L,band in (('S1','h122-core5-128-gap-36',1217.2,2.0,(16.79,17.21)),('S2','h122-core8-160-gap-43.75',1135.6,2.5,(17.63,18.03)),
                            ('S3','h123-r24-128-gap-35',1135.6,2.0,(18.74,20.66)),):
    if not os.path.exists(os.path.join(EV,name+'.json')): continue
    o=v49.onset(name,ref,L=L)
    if o: o['Rc_rear_128']=round(o['Rc_rear']*2.0/L,3); o['Rc_front_128']=round(o['Rc_front']*2.0/L,3)
    res[key]={'run':name,'band':band,**(o or {}),'lit':bool(o) and band[0]<=o['Rc_rear_128']<=band[1]}
    print(key,res[key])
json.dump(res,open(os.path.join(EV,'h122-v54.json'),'w'))
if 'S1' in res and res['S1'].get('Rc_rear_128') is not None: res['S1b']=res['S1']['Rc_rear_128']<17.00
if 'S2' in res and res['S2'].get('Rc_rear_128') is not None: res['S2b']=res['S2']['Rc_rear_128']<17.926
print({k:res[k] for k in ('S1b','S2b') if k in res})
json.dump(res,open(os.path.join(EV,'h122-v54.json'),'w'))
