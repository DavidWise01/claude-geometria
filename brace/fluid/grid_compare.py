# H073: gap 10 on 128^3 (2x) and 160^3 (2.5x). Do the rings already differ before they meet? Everything put on the 64^3
# scale: lengths / L, times / L^2 (same Gamma and nu, exact similarity). Circulation (summed swirl, cell area 1) needs no
# scaling. Both runs are basin-detector runs (evidence.load refuses anything else).
import sys, os, json, numpy as np
HERE=os.path.dirname(os.path.abspath(__file__)); EV=os.path.join(os.path.dirname(HERE),'evidence'); sys.path.insert(0,HERE)
import evidence
A=evidence.load('h068-basin-128-gap-20'); B=evidence.load('h069-basin-160-gap-25')
def series(d,L):
    s0=-1 if d['dZ'][0]<0 else 1; rear=0 if s0<0 else 1; out=[]
    for i,t in enumerate(d['t']):
        if not d['two'][i] or d['dZc'][i] is None or d['shape'][i] is None: continue
        sh=d['shape'][i]
        if sh[rear][0] is None or sh[1-rear][0] is None: continue
        out.append({'ts':t/L**2,'dZ':-s0*d['dZc'][i]/L,'dR':abs(d['dRc'][i])/L,'sr_rear':sh[rear][0]/L,'sz_rear':sh[rear][1]/L,'sr_front':sh[1-rear][0]/L,
                    'circ_rear':d['circ'][i][rear],'circ_front':d['circ'][i][1-rear],'E':d['E'][i] if 'E' in d and isinstance(d['E'],list) else None})
    return out
a=series(A,2.0); b=series(B,2.5)
keys=['dZ','dR','sr_rear','sz_rear','sr_front','circ_rear','circ_front']
tb=np.array([x['ts'] for x in b]); rows=[]
for x in a:
    if x['ts']<tb[0] or x['ts']>tb[-1]: continue
    r={'ts':round(x['ts'],2)}
    for k in keys:
        yb=np.interp(x['ts'],tb,[y[k] for y in b]); r[k]=[round(x[k],4),round(float(yb),4)]; r[k+'_rel']=round((float(yb)-x[k])/abs(x[k]),4) if abs(x[k])>1e-9 else None
    rows.append(r)
def first_div(k,tol=0.05):
    return next((r['ts'] for r in rows if r[k+'_rel'] is not None and abs(r[k+'_rel'])>tol),None)
meet=next((r['ts'] for r in rows if abs(r['dZ'][0])<=2.0),None)
at_meet=min(rows,key=lambda r:abs(r['ts']-meet)) if meet is not None else None
out={'rows':rows,'meet_ts':meet,'at_meet':at_meet,'first_divergence_5pct':{k:first_div(k) for k in keys},
     'Z4':bool(at_meet and abs(at_meet['sr_rear_rel'])>0.05),'n':len(rows)}
json.dump(out,open(os.path.join(EV,'h073-grid-compare.json'),'w'))
print('meet (128 rings 2 apart) at scaled t',meet); print('at meet',at_meet); print('first >5% divergence',out['first_divergence_5pct'])
for r in rows[::max(1,len(rows)//12)]: print(r['ts'],{k:r[k] for k in ('dZ','sr_rear','circ_rear')})
