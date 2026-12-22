# v0+53. Sealed in PREDICTIONS-v0+53.txt before the runs. Onset by v49.onset (unchanged). Radii in 128^3 cells.
import sys, os, json
HERE=os.path.dirname(os.path.abspath(__file__)); EV=os.path.join(os.path.dirname(HERE),'evidence'); sys.path.insert(0,HERE)
import v49
res={}
for key,name,ref,L,band in (('R1','h120-core5-128-gap-38',1378.3,2.0,(16.87,17.37)),('R2','h120-core8-128-gap-35',1135.6,2.0,(17.93,18.19)),
                            ('R3','h120-core5-160-gap-52.5',1746.04,2.5,(17.05,17.45)),):
    if not os.path.exists(os.path.join(EV,name+'.json')): continue
    o=v49.onset(name,ref,L=L)
    if o: o['Rc_rear_128']=round(o['Rc_rear']*2.0/L,3); o['Rc_front_128']=round(o['Rc_front']*2.0/L,3)
    res[key]={'run':name,'band':band,**(o or {}),'lit':bool(o) and band[0]<=o['Rc_rear_128']<=band[1]}
    print(key,res[key])
json.dump(res,open(os.path.join(EV,'h120-v53.json'),'w'))
