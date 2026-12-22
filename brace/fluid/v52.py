# v0+52. Sealed in PREDICTIONS-v0+52.txt before the runs. Onset by v49.onset (unchanged). Radii in 128^3 cells.
import sys, os, json
HERE=os.path.dirname(os.path.abspath(__file__)); EV=os.path.join(os.path.dirname(HERE),'evidence'); sys.path.insert(0,HERE)
import v49
res={}
for key,name,ref,L,band in (('Q1','h118-core3-160-gap-43.75',1135.6,2.5,(15.68,16.28)),('Q2','h118-core7-128-gap-35',1135.6,2.0,(17.71,18.71)),
                            ('Q3','h119-core5-128-gap-42',1746.04,2.0,(17.32,18.12)),('Q4','h119-core3-128-gap-42',1746.04,2.0,(16.17,16.97))):
    if not os.path.exists(os.path.join(EV,name+'.json')): continue
    o=v49.onset(name,ref,L=L)
    if o: o['Rc_rear_128']=round(o['Rc_rear']*2.0/L,3); o['Rc_front_128']=round(o['Rc_front']*2.0/L,3)
    res[key]={'run':name,'band':band,**(o or {}),'lit':bool(o) and band[0]<=o['Rc_rear_128']<=band[1]}
    print(key,res[key])
json.dump(res,open(os.path.join(EV,'h118-v52.json'),'w'))
