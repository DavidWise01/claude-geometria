# v0+71. Sealed in PREDICTIONS-v0+71.txt (with drawer lookups) before the runs. Fitted ruler on four places; no-cut alongside.
import sys, os, json
HERE=os.path.dirname(os.path.abspath(__file__)); EV=os.path.join(os.path.dirname(HERE),'evidence'); sys.path.insert(0,HERE)
import v66_rulers
A=(1135.65,2.5,25)
def rd(n,c=None,w2=False):
    kr=('Rc_w2' if w2 else 'Rc')+(f'_c{c}' if c is not None else ''); ks=('shape_w2' if w2 else 'shape')+(f'_c{c}' if c is not None else '')
    return v66_rulers.fit(n,*A,1.7,2.3,2.0,key_r=kr,key_s=ks,places=4)
ex=lambda n:os.path.exists(os.path.join(EV,n+'.json'))
res={}
RUNS={'a':'h155-r25-160-gap-43.75-multi','b':'h155-r25-160-gap-43.75-x05','c':'h155-r25-161-gap-43.75-xy05','d':'h155-r25-161-gap-43.75-x05'}
for k,n in RUNS.items():
    if not ex(n): continue
    res[k]={'run':n,'centres':[rd(n,i) for i in range(4)],'centres_w2':[rd(n,i,True) for i in range(4)],'main':rd(n)}
    print(k,res[k])
if 'a' in res:
    # sealed control: reproduce h147's 16.3854. h147 sampled every 25 steps, this run every 50, so the fit sees other points (0.0003 off).
    # The like-for-like control: centre 3 (0.5,0.5) is v0+69's ANA_SHIFT=0.5 run's setup, sampled the same way: it must match bit for bit.
    res['control']=res['a']['main']; res['control_h147']=rd('h147-r25-160-gap-43.75-fresh'); res['control_ok']=abs(res['control']-res['control_h147'])<1e-9
    res['bitwise_c3_vs_h152']=json.load(open(os.path.join(EV,'h155-r25-160-gap-43.75-multi.json')))['Rc_c3']==json.load(open(os.path.join(EV,'h152-r25-160-gap-43.75-anacentre.json')))['Rc']
    res['c0_is_main']=res['a']['centres'][0]==res['a']['main']
    c=res['a']['centres']; res['span']=round(max(c)-min(c),4); res['S1']=res['span']>=0.05; res['xy_mirror']=round(abs(c[1]-c[2]),4)
if 'b' in res and 'd' in res and 'c' in res:
    ev=[rd('h147-r25-160-gap-43.75-fresh'),res['b']['main'],res['b']['main'],rd('h154-r25-160-gap-43.75-ringonly')]
    od=[rd('h150-r25-161-gap-43.75'),res['d']['main'],res['d']['main'],res['c']['main']]
    res['even_placements']=ev; res['odd_placements']=od; res['even_mean']=round(sum(ev)/4,4); res['odd_mean']=round(sum(od)/4,4)
    res['gap']=round(res['even_mean']-res['odd_mean'],4); res['S2']=abs(res['gap'])<=0.03
print({k:res[k] for k in ('control','control_h147','control_ok','bitwise_c3_vs_h152','c0_is_main','span','S1','xy_mirror','even_mean','odd_mean','gap','S2') if k in res})
json.dump(res,open(os.path.join(EV,'h155-v71.json'),'w'))
