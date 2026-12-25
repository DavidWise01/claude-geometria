# v0+75. Sealed in PREDICTIONS-v0+75.txt (with drawer lookups) before the runs. Every reading through reading.centred().
import sys, os, json
HERE=os.path.dirname(os.path.abspath(__file__)); EV=os.path.join(os.path.dirname(HERE),'evidence'); sys.path.insert(0,HERE)
import reading
ex=lambda n:os.path.exists(os.path.join(EV,n+'.json'))
R23,R26E,R27='h159-r23-147-gap-40.25-c','h159-r26-166-gap-45.5-c','h159-r27-173-gap-47.25-c'
res={}
for k,n in (('r23',R23),('r26e',R26E),('r27',R27)):
    if ex(n): res[k]={'run':n,'centred':reading.centred(n),'legacy':reading.legacy(n)}
res['r24']=round((reading.centred('h157-r24s-154-gap-42-multi')+reading.centred('h157-r24s-155-gap-42-multi'))/2,4)
res['r25']=round((reading.centred('h156-r25-160-gap-43.75-multi')+reading.centred('h156-r25-161-gap-43.75-multi'))/2,4)
res['r26o']=reading.centred('h158-r26-167-gap-45.5-c')
if 'r27' in res: res['W1_dev']=round(res['r27']['centred']-16.3075,4); res['W1']=abs(res['W1_dev'])<=0.01
if 'r23' in res: res['W2_below24']=round(res['r24']-res['r23']['centred'],4); res['W2']=res['r23']['centred']<=16.2555
if 'r26e' in res: res['W3_dev']=round(res['r26e']['centred']-16.3067,4); res['W3']=abs(res['W3_dev'])<=0.01
print(json.dumps(res,indent=0)); json.dump(res,open(os.path.join(EV,'h159-v75.json'),'w'))
