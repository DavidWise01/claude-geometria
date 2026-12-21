# H099-H100 post-processing (H3: gap 19 blind; H1: gap 20 run twice as long, with both peaks logged every sample).
import sys, os, json
HERE=os.path.dirname(os.path.abspath(__file__)); EV=os.path.join(os.path.dirname(HERE),'evidence'); sys.path.insert(0,HERE)
src=open(os.path.join(HERE,'v39.py')).read().split("m.SMOOTH=0.0\nout={}")[0]; exec(compile(src,'v39','exec'))
out={'forecast19':1352.87,'curve1416_19':1333.04,'thin19':1440.15}
b=cross('h101-blind-128-gap-38',2.0); out['gap19']=b
out['H3_err']=round(out['forecast19']/b['interp']-1,4) if b['out']=='cross' else None
out['H3']=out['H3_err'] is not None and abs(out['H3_err'])<=0.02
d=json.load(open(os.path.join(EV,'h100-long-128-gap-40.json')))
t=[x/4 for x in d['t']]; S=d['strengths']; Z=d['dZc']
ser=[{'t':round(t[i],1),'front':S[i][0],'rear':S[i][1],'ratio':(round(min(S[i])/max(S[i]),3) if max(S[i])>0 else None),'dz':(None if Z[i] is None else round(abs(Z[i])/2,2))} for i in range(len(t))]
out['gap20_series']=ser[::8]; out['gap20']=cross('h100-long-128-gap-40',2.0)
below=next((r for r in ser if r['ratio'] is not None and r['ratio']<0.25),None); out['gap20_ratio_below_quarter']=below
lost=next((r for r in ser if r['ratio'] is None or r['ratio']==0),None); out['gap20_lost']=lost
closest=min((r['dz'] for r in ser if r['dz'] is not None),default=None); out['gap20_closest_dz']=closest
out['H1']=out['gap20']['out']=='cross'
json.dump(out,open(os.path.join(EV,'h100-v44.json'),'w')); print(json.dumps({k:v for k,v in out.items() if k!='gap20_series'},indent=0)[:1500])
