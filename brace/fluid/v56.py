# v0+56. Sealed in PREDICTIONS-v0+56.txt before the runs. Onset by v49.onset (unchanged). Radii in 128^3 cells.
import sys, os, json
HERE=os.path.dirname(os.path.abspath(__file__)); EV=os.path.join(os.path.dirname(HERE),'evidence'); sys.path.insert(0,HERE)
import v49
res={}
for key,name,ref,L in (('s4','h127-core4-128-gap-37-shift',1297.0,2.0),('s5','h127-core5-128-gap-37-shift',1297.0,2.0),
                       ('q4','h128-core4-128-gap-36.5',1297.0,2.0),('q5','h128-core5-128-gap-36.5',1297.0,2.0),('U3','h126-r24s-160-gap-52.5',2031.0,2.5)):
    if not os.path.exists(os.path.join(EV,name+'.json')): continue
    o=v49.onset(name,ref,L=L)
    if o: o['Rc_rear_128']=round(o['Rc_rear']*2.0/L,3)
    res[key]={'run':name,**(o or {})}; print(key,res[key])
def step(a,b): return round(res[b]['Rc_rear_128']-res[a]['Rc_rear_128'],3) if a in res and b in res and res[a].get('Rc_rear_128') and res[b].get('Rc_rear_128') else None
s=step('s4','s5')
if s is not None: res['U1']={'step':s,'lit':s<0.4}; res['U1b']={'dist':round(abs(s-0.296),3),'lit':abs(s-0.296)<0.061}
q=step('q4','q5')
if q is not None: res['U2']={'step':q,'lit':q<0.574}
if res.get('U3',{}).get('Rc_rear_128'): r=res['U3']['Rc_rear_128']; res['U3']['band']=[19.785,20.185]; res['U3']['lit']=19.785<=r<=20.185
print({k:res[k] for k in ('U1','U1b','U2') if k in res}, res.get('U3',{}).get('lit'))
json.dump(res,open(os.path.join(EV,'h126-v56.json'),'w'))
