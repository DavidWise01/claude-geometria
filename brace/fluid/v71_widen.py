# v0+71 recommendation 4: every sealed onset-LEVEL bet since v0+66 judged again with a placement uncertainty of +-0.075
# on each reading (half the 0.150 spread one ring showed across six placements, v0+70). Three outcomes: LIT only if the
# whole +-0.075 band sits inside the bar, DEAD only if the whole band sits outside it, otherwise CAN'T TELL.
# Steps (core 5 minus core 4 in one box and one placement: G1, F1, P3, Q3) are left out: both cores share the placement,
# and whether its error cancels in the difference has not been measured (AMBER). Bets before v0+66: not covered.
import os, json
HERE=os.path.dirname(os.path.abspath(__file__)); EV=os.path.join(os.path.dirname(HERE),'evidence'); U=0.075
RJ={r['bet']:r for r in json.load(open(os.path.join(EV,'h154-v70-rejudge.json')))['bets'] if 'bet' in r}
V=json.load(open(os.path.join(EV,'h154-v70.json')))
T={'J1':(16.3855,0.05),'J2':(16.330,0.05),'K1':(16.385,0.02),'K2':(16.386,0.02),'P1a':(16.385,0.03),'P1b':(16.276,0.03),'P2':(16.276,0.03),'Q1':(16.276,0.03),'Q2':(16.385,0.03)}
rows=[(RJ[b]['turn'],b,RJ[b]['four'],t,bar,'near') for b,(t,bar) in T.items()]
rows+=[('v0+70','R1',V['r1']['fit'],16.344,0.02,'near'),('v0+70','R2',V['r2']['fit'],16.315,0.02,'near'),('v0+70',"R2'",V['r2']['fit'],16.221,0.02,'near'),('v0+67','N1',RJ['N1']['four'],0,0.02,'spread')]
out=[]
for turn,b,x,t,bar,kind in rows:
    m=abs(x-t) if kind=='near' else x; u=U if kind=='near' else 2*U   # a spread of readings each +-U can shrink by 2U
    was='LIT' if m<=bar+1e-12 else 'DEAD'; now='LIT' if m+u<=bar else ('DEAD' if m-u>bar else "CAN'T TELL")
    out.append({'turn':turn,'bet':b,'reading':round(x,4),'miss':round(m,4),'bar':bar,'was':was,'now':now}); print(out[-1])
res={'u':U,'bets':out,'lit_to_cant':[r['bet'] for r in out if r['was']=='LIT' and r['now']!='LIT'],'dead_to_cant':[r['bet'] for r in out if r['was']=='DEAD' and r['now']!='DEAD'],'dead_stays':[r['bet'] for r in out if r['now']=='DEAD']}
print({k:res[k] for k in ('lit_to_cant','dead_to_cant','dead_stays')})
json.dump(res,open(os.path.join(EV,'h155-v71-widen.json'),'w'))
