# v0+74. Sealed in PREDICTIONS-v0+74.txt (with drawer lookups) before the runs. Every reading through reading.centred().
import sys, os, json
HERE=os.path.dirname(os.path.abspath(__file__)); EV=os.path.join(os.path.dirname(HERE),'evidence'); sys.path.insert(0,HERE)
import reading
ex=lambda n:os.path.exists(os.path.join(EV,n+'.json'))
X,XY,R26='h158-r25-160-gap-43.75-x05c','h158-r25-160-gap-43.75-xy05c','h158-r26-167-gap-45.5-c'
BASE=reading.centred('h156-r25-160-gap-43.75-multi')
res={'base':BASE}
for k,n in (('x',X),('xy',XY),('r26',R26)):
    if ex(n): res[k]={'run':n,'centred':reading.centred(n),'legacy':reading.legacy(n),'axis':json.load(open(os.path.join(EV,n+'.json')))['axis_c0'][0]}
if 'x' in res and 'xy' in res:
    res['V1_dev']=[round(res['x']['centred']-BASE,4),round(res['xy']['centred']-BASE,4)]; res['V1']=all(abs(d)<=0.03 for d in res['V1_dev'])
    w=[BASE,res['x']['centred'],res['x']['centred'],res['xy']['centred']]; res['placement_mean']=round(sum(w)/4,4); res['band_measured']=round((max(w)-min(w))/2,4)
    res['legacy_spread']=round(max(16.3854,res['x']['legacy'],res['xy']['legacy'])-min(16.3854,res['x']['legacy'],res['xy']['legacy']),4)
m24=(reading.centred('h157-r24s-154-gap-42-multi')+reading.centred('h157-r24s-155-gap-42-multi'))/2; m25=(BASE+reading.centred('h156-r25-161-gap-43.75-multi'))/2
res['m24']=round(m24,4); res['m25']=round(m25,4); res['line26']=round(2*m25-m24,4)
# judged against the sealed 16.3411 (the means rounded by hand when sealing; the line is 16.3410)
if 'r26' in res: res['V2_dev']=round(res['r26']['centred']-16.3411,4); res['V2']=abs(res['V2_dev'])<=0.01
print(json.dumps(res,indent=0)); json.dump(res,open(os.path.join(EV,'h158-v74.json'),'w'))
