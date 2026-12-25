# v0+73: the onset reading under fixed names, so every script asks for it the same way.
#   legacy(name)   the analyser every run has always had: fixed centre N/2-0.5, radius rounded to whole bins (v0+66's fit,
#                  four places). Every sealed bet up to v0+72 was made on this one.
#   centred(name)  centred each step on the rings' measured axis, radius split between the two nearest bins: the extra
#                  analyser labelled ['auto','cic'] (v0+72 on). None for a run without it.
# The ruler's pass time and length scale come from the ring's setup (radius, gap), as each turn's scripts used them.
import sys, os, json
HERE=os.path.dirname(os.path.abspath(__file__)); EV=os.path.join(os.path.dirname(HERE),'evidence'); sys.path.insert(0,HERE)
import v66_rulers
RULERS={(25.0,43.75):(1135.65,2.5),(20.0,37.0):(1297,2.0),(24.0,42.0):(1300,2.0),(26.0,45.5):(1135.65,2.6),(23.0,40.25):(1135.65,2.3),(27.0,47.25):(1135.65,2.7)}   # v0+75: radius 23 and 27, scaled the same way   # v0+74: radius 26 as v66_rulers.SIX reads it
def _d(name): return json.load(open(os.path.join(EV,name+'.json')))
def _ruler(d): return RULERS[(float(d['R']),float(d['d0']))]
def legacy(name):
    d=_d(name); tc,L=_ruler(d); return v66_rulers.fit(name,tc,L,d['R'],1.7,2.3,2.0,places=4)
def centred(name):
    d=_d(name); c=d.get('centres',[])
    if ['auto','cic'] not in c: return None
    i=c.index(['auto','cic']); tc,L=_ruler(d); return v66_rulers.fit(name,tc,L,d['R'],1.7,2.3,2.0,key_r=f'Rc_c{i}',key_s=f'shape_c{i}',places=4)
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
        sys.exit(0 if ok else 1)
