# v0+73: the onset reading under fixed names, so every script asks for it the same way.
#   legacy(name)   the analyser every run has always had: fixed centre N/2-0.5, radius rounded to whole bins (v0+66's fit,
#                  four places). Every sealed bet up to v0+72 was made on this one.
#   centred(name)  centred each step on the rings' measured axis, radius split between the two nearest bins: the extra
#                  analyser labelled ['auto','cic'] (v0+72 on). None for a run without it.
# The ruler's pass time and length scale come from the ring's setup (radius, gap), as each turn's scripts used them.
import sys, os, json
HERE=os.path.dirname(os.path.abspath(__file__)); EV=os.path.join(os.path.dirname(HERE),'evidence'); sys.path.insert(0,HERE)
import v66_rulers
RULERS={(25.0,43.75):(1135.65,2.5),(20.0,37.0):(1297,2.0),(24.0,42.0):(1300,2.0),(26.0,45.5):(1135.65,2.6),(23.0,40.25):(1135.65,2.3),(27.0,47.25):(1135.65,2.7),(28.0,49.0):(1135.65,2.8)}   # v0+77: radius 28   # v0+75: radius 23 and 27, scaled the same way   # v0+74: radius 26 as v66_rulers.SIX reads it
def _d(name): return json.load(open(os.path.join(EV,name+'.json')))
def _ruler(d): return RULERS[(float(d['R']),float(d['d0']))]
class ShortRun(Exception): pass
MIN_ROOM=100   # v0+76: the ruler fits up to 100 time units (t/L^2) past its read moment; a run must reach that far
def room(name,key_s='shape'):
    """time units (t/L^2) between the ruler's read moment (the rear ring's shape ratio first reaching 2.0) and the run's end"""
    import numpy as np
    d=_d(name); tc,L=_ruler(d); t=np.array(d['t'])/L**2; sh=d[key_s]; dR=d['dRc']
    i=int(np.argmin(abs(t-tc/2))); rear=0 if dR[i]<0 else 1
    a=[(s[rear][1]/s[rear][0]) if s and s[rear][0] else float('nan') for s in sh]
    k=next((j for j in range(len(t)) if a[j]>=2.0),None)
    return None if k is None else float(t[-1]-t[k])
def _guard(name,key_s,guard):
    if not guard: return
    r=room(name,key_s)
    if r is None or r<MIN_ROOM: raise ShortRun(f'{name}: the run ends {r if r is None else round(r,1)} time units after the read moment (needs {MIN_ROOM}); refused')
def legacy(name,guard=True):   # v0+76: refuses a run too short for the ruler's window (guard=False reads it anyway, for the record)
    _guard(name,'shape',guard); d=_d(name); tc,L=_ruler(d); return v66_rulers.fit(name,tc,L,d['R'],1.7,2.3,2.0,places=4)
def centred(name,guard=True):
    d=_d(name); c=d.get('centres',[])
    if ['auto','cic'] not in c: return None
    i=c.index(['auto','cic']); _guard(name,f'shape_c{i}',guard); tc,L=_ruler(d); return v66_rulers.fit(name,tc,L,d['R'],1.7,2.3,2.0,key_r=f'Rc_c{i}',key_s=f'shape_c{i}',places=4)
def at(name,label,guard=True):   # v0+77: the extra analyser with this centres label, e.g. [0.5,0] (rounded bins) or [0.5,0,'cic']
    d=_d(name); c=d.get('centres',[])
    if label not in c: return None
    i=c.index(label); _guard(name,f'shape_c{i}',guard); tc,L=_ruler(d)
    return v66_rulers.fit(name,tc,L,d['R'],1.7,2.3,2.0,key_r=f'Rc_c{i}',key_s=f'shape_c{i}',places=4)
def runs_with_centred():
    out=[]
    for f in sorted(os.listdir(EV)):
        if not (f.startswith('h') and f.endswith('.json')): continue
        try: d=json.load(open(os.path.join(EV,f)))
        except Exception: continue
        if isinstance(d,dict) and ['auto','cic'] in d.get('centres',[]): out.append(f[:-5])
    return out
if __name__=='__main__':
    if sys.argv[1:]==['--selftest']:
        n='h156-r25-160-gap-43.75-multi'; ok=abs(legacy(n)-16.3851)<1e-9 and abs(centred(n)-16.3147)<1e-9 and centred('h150-r25-161-gap-43.75') is None
        print(('LIT ' if ok else 'DEAD')+' reading.py: legacy and centred read h156 as v0+72 did (16.3851, 16.3147); a run without the centred analyser gives None')
        try: centred('h157-r24s-154-gap-42-multi'); kb=False
        except ShortRun: kb=True
        ok2=kb and abs(centred('h157-r24s-154-gap-42-multi',guard=False)-16.2714)<1e-9
        print(('LIT ' if ok2 else 'DEAD')+' reading.py KNOWN-BAD: the radius-24 run that ends 62.5 time units after its read moment is refused (and still reads 16.2714 when asked with guard=False)')
        sys.exit(0 if ok and ok2 else 1)
