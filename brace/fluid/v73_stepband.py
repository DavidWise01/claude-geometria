# v0+73 recommendation 3: the four sealed STEP bets since v0+66 (core 5 minus core 4 in one box and one placement) judged again
# with a band of +-0.045 on each step: half the 0.0912 span one step showed across four analyser centres (v0+72, H157, T3).
# v0+71's band left the steps out on the guess that the analyser's error cancels in a difference; H157 showed it does not.
# Readings are the four-place ones from v70_rejudge.py. LIT only if the whole band sits inside the bar, DEAD only if outside.
import os, json
HERE=os.path.dirname(os.path.abspath(__file__)); EV=os.path.join(os.path.dirname(HERE),'evidence'); U=0.045
RJ={r['bet']:r for r in json.load(open(os.path.join(EV,'h154-v70-rejudge.json')))['bets'] if 'bet' in r}
T={'G1':(0.365,0.03),'F1':(0.527,0.03),'P3':(0.612,0.03),'Q3':(0.625,0.03)}
out=[]
for b,(t,bar) in T.items():
    x=RJ[b]['four']; m=abs(x-t); was='LIT' if m<=bar+1e-12 else 'DEAD'; now='LIT' if m+U<=bar else ('DEAD' if m-U>bar else "CAN'T TELL")
    out.append({'turn':RJ[b]['turn'],'bet':b,'reading':round(x,4),'miss':round(m,4),'bar':bar,'was':was,'now':now}); print(out[-1])
res={'u':U,'bets':out,'lit_to_cant':[r['bet'] for r in out if r['was']=='LIT' and r['now']!='LIT'],'dead_to_cant':[r['bet'] for r in out if r['was']=='DEAD' and r['now']!='DEAD'],'dead_stays':[r['bet'] for r in out if r['now']=='DEAD']}
print({k:res[k] for k in ('lit_to_cant','dead_to_cant','dead_stays')}); json.dump(res,open(os.path.join(EV,'h157-v73-stepband.json'),'w'))
