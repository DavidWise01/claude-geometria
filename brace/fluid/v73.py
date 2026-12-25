# v0+73. Sealed in PREDICTIONS-v0+73.txt (with drawer lookups) before the runs. Readings through reading.py (fixed names).
import sys, os, json
HERE=os.path.dirname(os.path.abspath(__file__)); EV=os.path.join(os.path.dirname(HERE),'evidence'); sys.path.insert(0,HERE)
import reading
E,O='h157-r24s-154-gap-42-multi','h157-r24s-155-gap-42-multi'
res={}
ex=lambda n:os.path.exists(os.path.join(EV,n+'.json'))
if ex(E) and ex(O):
    res['e']={'legacy':reading.legacy(E),'centred':reading.centred(E)}; res['o']={'legacy':reading.legacy(O),'centred':reading.centred(O)}
    res['U1_gap']=round(res['e']['centred']-res['o']['centred'],4); res['U1']=abs(res['U1_gap'])<=0.03
    res['U2_gap']=round(res['e']['legacy']-res['o']['legacy'],4); res['U2']=abs(res['U2_gap'])>=0.08
    res['control']=json.load(open(os.path.join(EV,E+'.json')))['Rc']==json.load(open(os.path.join(EV,'h147-r24s-154-gap-42-fresh.json')))['Rc']
# recommendation 2: every run on file with the centred analyser, read both ways under the fixed names
rr={n:{'legacy':reading.legacy(n),'centred':reading.centred(n)} for n in reading.runs_with_centred()}; res['reread']=rr
pairs=[('h156-r25-160-gap-43.75-multi','h156-r25-161-gap-43.75-multi','radius 25 (160 / 161)')]+([(E,O,'radius 24 (154 / 155)')] if ex(E) and ex(O) else [])
res['pairs']=[{'label':l,'legacy_gap':round(rr[a]['legacy']-rr[b]['legacy'],4),'centred_gap':round(rr[a]['centred']-rr[b]['centred'],4)} for a,b,l in pairs]
res['band_centred']=round(max(abs(p['centred_gap']) for p in res['pairs'])/2,4); res['band_legacy_parity']=round(max(abs(p['legacy_gap']) for p in res['pairs'])/2,4)
if 'h156-core4-128-gap-37-multi' in rr: res['step_centred']=round(rr['h156-core5-128-gap-37-multi']['centred']-rr['h156-core4-128-gap-37-multi']['centred'],4); res['step_legacy']=round(rr['h156-core5-128-gap-37-multi']['legacy']-rr['h156-core4-128-gap-37-multi']['legacy'],4)
print(json.dumps({k:v for k,v in res.items() if k!='reread'},indent=0)); [print(n,v) for n,v in rr.items()]
json.dump(res,open(os.path.join(EV,'h157-v73.json'),'w'))
