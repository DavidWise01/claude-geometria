# v0+57: the core-4-to-5 step against gap, re-measured with the fitted ruler (v57_fit) next to the first-row ruler (v49).
# Unsealed (AMBER): the fitted ruler was written after the fork was seen. Same runs, same passes as their own pages used.
import sys, os, json
HERE=os.path.dirname(os.path.abspath(__file__)); EV=os.path.join(os.path.dirname(HERE),'evidence'); sys.path.insert(0,HERE)
import v49, v57_fit
P={17.5:(1135.65,'h105-blind-128-gap-35','h114-thick-128-gap-35'),18:(1217.2,'h106-maps-128-gap-36','h122-core5-128-gap-36'),18.25:(1297,'h128-core4-128-gap-36.5','h128-core5-128-gap-36.5'),
   18.5:(1297,'h124-core4-128-gap-37','h124-core5-128-gap-37'),19:(1378.4,'h102-maps-128-gap-38','h120-core5-128-gap-38'),21:(1746,'h112-onset-128-gap-42','h119-core5-128-gap-42')}
out={}
for g,(tc,c4,c5) in P.items():
    a4,a5=v49.onset(c4,tc),v49.onset(c5,tc); f4,f5=v57_fit.fitonset(c4,tc),v57_fit.fitonset(c5,tc)
    out[str(g)]={'first_row':round(a5['Rc_rear']-a4['Rc_rear'],3),'fit':round(f5['Rc_rear_128']-f4['Rc_rear_128'],3),'c4_fit':f4['Rc_rear_128'],'c5_fit':f5['Rc_rear_128']}
    print(g,out[str(g)])
json.dump(out,open(os.path.join(EV,'h129-curve.json'),'w'))
