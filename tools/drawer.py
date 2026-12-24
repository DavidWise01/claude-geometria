#!/usr/bin/env python3
# v0+61: check the drawer before a run. Lists every run already in brace/evidence with the same setup (grid N, ring
# radius R, core a, gap d0, tau, rear-ring circulation ratio), so a sealed prediction can be scored from a run on file
# instead of re-running it (v0+60 found two 45-minute runs already on file). A run made with Z_SHIFT is listed with a
# mark, since its file name says so but its JSON does not.
#   python3 tools/drawer.py N R a d0 [tau=0.515] [G2=1] [--seal PREDICTIONS-file]
# Exit 0 always; prints MATCH lines (or "drawer: empty"). Also: python3 tools/drawer.py --selftest
import sys, os, json, glob
EV=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','brace','evidence')
def find(N,R,a,d0,tau=0.515,G2=1.0):
    out=[]
    for f in sorted(glob.glob(os.path.join(EV,'h*.json'))):
        try: d=json.load(open(f))
        except Exception: continue
        if not isinstance(d,dict) or 'N' not in d: continue
        try:
            if d['N']==N and abs(d['R']-R)<1e-9 and abs(d['a']-a)<1e-9 and abs(d['d0']-d0)<1e-9 and abs(d.get('tau',0)-tau)<1e-9 and abs(d.get('G2',1.0)-G2)<1e-9:
                n=os.path.basename(f)[:-5]; o=d.get('options') or {}
                # v0+70: options recorded by the run (v0+70 on) or, for earlier runs, read from the name (v0+69's -oddgeom / -anacentre, Z_SHIFT's -s25 etc, -nyq0)
                if not o:
                    if n.endswith('-oddgeom'): o={'XY_SHIFT':'0.5','ANA_SHIFT':'0.5'}
                    elif n.endswith('-anacentre'): o={'ANA_SHIFT':'0.5'}
                    elif n.endswith('-nyq0'): o={'NYQ0':'1'}
                    elif 'shift' in n or '-s1' in n or '-s2' in n or '-s5' in n: o={'Z_SHIFT':'?'}
                out.append((n,d.get('steps'),o))
        except (KeyError,TypeError): continue
    return out
if __name__=='__main__':
    if sys.argv[1:]==['--selftest']:
        hit=find(160,25.0,5.0,43.75); miss=find(160,25.0,5.0,43.76)
        ok=any(h[0]=='h109-blind-160-gap-43.75' for h in hit) and not miss
        print(('LIT ' if ok else 'DEAD')+' drawer finds h109 (the v0+60 run that was already on file) and nothing at a gap 0.01 off'); sys.exit(0 if ok else 1)
    # v0+62: --seal FILE appends the lookup and its result to a seal file, so every seal shows the drawer was checked
    args=sys.argv[1:]; seal=None
    if '--seal' in args: i=args.index('--seal'); seal=args[i+1]; args=args[:i]+args[i+2:]
    a=[float(x) for x in args]; N=int(a[0]); hits=find(N,*a[1:])
    lines=[f"MATCH {n}  steps {st}{('  (options: '+', '.join(f'{k}={v}' for k,v in sh.items())+')') if sh else '  (plain)'}" for n,st,sh in hits] or ['drawer: empty']
    for l in lines: print(l)
    if seal:
        with open(seal,'a') as fh: fh.write(f"drawer {' '.join(args)} ~~> "+'; '.join(lines)+'\n')
