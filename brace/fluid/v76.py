# v0+76. Sealed in PREDICTIONS-v0+76.txt (with drawer lookups) before the runs. Every reading through reading.centred(),
# which now refuses a run too short for the ruler's window (the short-run guard).
import sys, os, json
HERE=os.path.dirname(os.path.abspath(__file__)); EV=os.path.join(os.path.dirname(HERE),'evidence'); sys.path.insert(0,HERE)
import reading
ex=lambda n:os.path.exists(os.path.join(EV,n+'.json'))
R24,R23='h160-r24s-154-gap-42-long','h160-r23-147-gap-40.25-long'
res={'old24':[reading.centred('h157-r24s-154-gap-42-multi',guard=False),reading.centred('h157-r24s-155-gap-42-multi',guard=False)],'old23':reading.centred('h159-r23-147-gap-40.25-c')}
for k,n in (('r24',R24),('r23',R23)):
    if ex(n):
        d=json.load(open(os.path.join(EV,n+'.json'))); i=d['centres'].index(['auto','cic'])
        res[k]={'run':n,'centred':reading.centred(n),'legacy':reading.legacy(n),'room':round(reading.room(n,f'shape_c{i}'),1)}
if 'r24' in res: res['X1_dev']=round(res['r24']['centred']-16.3075,4); res['X1']=abs(res['X1_dev'])<=0.01
if 'r23' in res: res['X2_move']=round(res['r23']['centred']-res['old23'],4); res['X2']=abs(res['X2_move'])<=0.005
res['short_behind_bets']=json.load(open(os.path.join(EV,'h160-v76-rooms.json')))['short']
print(json.dumps(res,indent=0)); json.dump(res,open(os.path.join(EV,'h160-v76.json'),'w'))
