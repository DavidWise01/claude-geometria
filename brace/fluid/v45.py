# H102-H103 summary (I1, I3): the sealed peak tracker, the ridge measure (chosen after), and 160^3 at gap 19.
import sys, os, json
HERE=os.path.dirname(os.path.abspath(__file__)); EV=os.path.join(os.path.dirname(HERE),'evidence'); sys.path.insert(0,HERE)
src=open(os.path.join(HERE,'v39.py')).read().split("m.SMOOTH=0.0\nout={}")[0]; exec(compile(src,'v39','exec'))
T=json.load(open(os.path.join(EV,'h105-track.json'))); H=json.load(open(os.path.join(EV,'h105-head.json')))
def cross_at(series,key):
    S=[o for o in series if key in o]
    for a,b in zip(S,S[1:]):
        if a[key]<0<=b[key]: return round(a['t']+(b['t']-a['t'])*(-a[key])/(b[key]-a[key]),1)
    return None
K={'19':'h102-maps-128-gap-38','20':'h103-maps-128-gap-40','160':'h104-blind-160-gap-47.5'}
out={'tracker':{g:(T[k]['crossing'] if k in T else None) for g,k in K.items()},
     'mid_cross':{g:(cross_at(H[k]['series'],'mid') if k in H else None) for g,k in K.items()},
     'tail_cross':{g:(cross_at(H[k]['series'],'tail') if k in H else None) for g,k in K.items()}}
out['g160']=cross('h104-blind-160-gap-47.5',2.5)
out['I3']=out['g160']['out']=='cross' and abs(out['g160']['interp']/1352.87-1)<=0.02
json.dump(out,open(os.path.join(EV,'h104-v45.json'),'w')); print(json.dumps(out,indent=0)[:1500])
