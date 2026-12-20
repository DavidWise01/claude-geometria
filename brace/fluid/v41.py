# H090-H092 post-processing (E1, E3) plus E2's summary. Basin detector only.
import sys, os, json
HERE=os.path.dirname(os.path.abspath(__file__)); EV=os.path.join(os.path.dirname(HERE),'evidence'); sys.path.insert(0,HERE)
src=open(os.path.join(HERE,'v39.py')).read().split("m.SMOOTH=0.0\nout={}")[0]; exec(compile(src,'v39','exec'))
out={}
full=cross('h090-basin-160-gap-30',2.5); out['full']=full; out['forecast']=546.16; out['v37_160_gap12']=525.65
out['E1_err']=round(546.16/full['interp']-1,4); out['E1']=abs(out['E1_err'])<=0.015
out['repeat_diff']=round(full['interp']-525.65,2)
seen={'14':{'forecast':744.05,'meas':721.76},'16':{'forecast':995.19,'meas':948.47}}; out['seen']=seen
e=cross('h092-re300-96-gap-12.75-every',1.5); out['re300']=e; out['E3_err']=round(e['interp']/283.30-1,4); out['E3']=abs(out['E3_err'])<=0.05
out['re300_coarse']=267.30
O=json.load(open(os.path.join(EV,'h093-oval.json'))); out['E2r']=O['E2r']; out['E2mean']=O['E2mean']
json.dump(out,open(os.path.join(EV,'h090-v41.json'),'w')); print(json.dumps(out,indent=0)[:1500])
