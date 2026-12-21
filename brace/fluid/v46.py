# H105-H106 (J1, J2): the sealed ridge measure (v45_head.head, unchanged; its file's hash is in PREDICTIONS-v0+46.txt)
# on the blind gap 17.5 and on gap 18 with maps; the basin detector's view of the same runs beside it.
import sys, os, json, hashlib
HERE=os.path.dirname(os.path.abspath(__file__)); EV=os.path.join(os.path.dirname(HERE),'evidence'); sys.path.insert(0,HERE)
import v45_head
src=open(os.path.join(HERE,'v39.py')).read().split("m.SMOOTH=0.0\nout={}")[0]; exec(compile(src,'v39','exec'))
def cross_at(series,key):
    S=[o for o in series if key in o]
    for a,b in zip(S,S[1:]):
        if a[key]<0<=b[key]: return round(a['t']+(b['t']-a['t'])*(-a[key])/(b[key]-a[key]),1)
    return None
out={'head_sha16':hashlib.sha256(open(os.path.join(HERE,'v45_head.py'),'rb').read()).hexdigest()[:16]}
for g,name,fc in (('17.5','h105-blind-128-gap-35',1140.74),('18','h106-maps-128-gap-36',1209.37)):
    h=v45_head.head(name,2.0); mid=cross_at(h['series'],'mid'); tail=cross_at(h['series'],'tail')
    out[g]={'mid':mid,'tail':tail,'detector':cross(name,2.0),'target':fc,'err':None if mid is None else round(mid/fc-1,4),
            'first':h['series'][0],'last':h['series'][-1]}
out['J1']=out['17.5']['err'] is not None and abs(out['17.5']['err'])<=0.02
out['J2']=out['18']['err'] is not None and abs(out['18']['err'])<=0.01
json.dump(out,open(os.path.join(EV,'h105-v46.json'),'w')); print(json.dumps(out,indent=0)[:1800])
