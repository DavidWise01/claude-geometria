# v0+60. Sealed in PREDICTIONS-v0+60.txt before any onset here was computed. Both rulers reported; fitted is default.
import sys, os, json
HERE=os.path.dirname(os.path.abspath(__file__)); EV=os.path.join(os.path.dirname(HERE),'evidence'); sys.path.insert(0,HERE)
import onset
P={'14':(569,'h112-onset-128-gap-28','h082-basin-160-gap-35'),'16':(893,'h110-form-128-gap-32','h082-basin-160-gap-40'),
   '17.5':(1135.65,'h105-blind-128-gap-35','h109-blind-160-gap-43.75'),'19':(1378.4,'h102-maps-128-gap-38','h104-blind-160-gap-47.5')}
res={}
for g,(tc,a,b) in P.items():
    A=onset.both(a,tc,2.0); B=onset.both(b,tc,2.5)
    res[g]={'r128':A['fit']['Rc_rear_128'],'r160':B['fit']['Rc_rear_128'],'r128_first':A['first_row']['Rc_rear_128'],'r160_first':B['first_row']['Rc_rear_128'],'share':round(B['fit']['Rc_rear_128']/A['fit']['Rc_rear_128']-1,4)}
    print(g,res[g])
res['Z1']=abs(res['17.5']['r160']-16.57)<=0.06
res['Z2']=abs(res['19']['r160']-16.817)<=0.06
res['Z3']=all(0.005<=res[g]['share']<=0.025 for g in ('14','16'))
print({k:res[k] for k in ('Z1','Z2','Z3')})
json.dump(res,open(os.path.join(EV,'h134-v60.json'),'w'))
