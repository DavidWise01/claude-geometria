# H088-H089 post-processing (D2, D3, D4). Basin detector only.
import sys, os, json
HERE=os.path.dirname(os.path.abspath(__file__)); EV=os.path.join(os.path.dirname(HERE),'evidence'); sys.path.insert(0,HERE)
src=open(os.path.join(HERE,'v39.py')).read().split("m.SMOOTH=0.0\nout={}")[0]; exec(compile(src,'v39','exec'))
import ringorder
out={}
out['l160']={'5':cross('h087-basin-160-gap-12.5',2.5),'5.5':cross('h087-basin-160-gap-13.75',2.5)}
out['D2']=out['l160']['5']['out']=='merge' and out['l160']['5.5']['out']=='cross'
r=cross('h088-re300-96-gap-12.75',1.5); out['re300_85']=r; out['model_85']=283.30; out['re200_85_96']=272.47; out['model_shift']=1.81
out['D3_err']=round(r['interp']/283.30-1,4); out['D3_shift']=round(272.47-r['interp'],2)
out['D3']=abs(out['D3_err'])<=0.05 and 0<=out['D3_shift']<=6
out['re300_12']={'meas':519.82,'model':538.92,'shift':6.36,'model_shift':7.11}
import glob
files=[]
for p in sorted(glob.glob(os.path.join(EV,'*.json'))):
    d=json.load(open(p))
    if isinstance(d,dict) and 'Rc' in d: files.append({'file':os.path.basename(p)[:-5],'front':ringorder.front_index(d['t'],d['Rc'],(d['crossings'][0][1] if d.get('crossings') else None)),'recorded':d.get('front')})
out['order']=files; out['D4']=ringorder.selftest()
json.dump(out,open(os.path.join(EV,'h089-v40.json'),'w')); print(json.dumps(out,indent=0)[:1800])
