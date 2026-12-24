# v0+72. Sealed in PREDICTIONS-v0+72.txt (with drawer lookups) before the runs. Fitted ruler on four places.
# Extra analysers per run (ANA_MULTI order): 0-3 fixed centres (0,0) (0.5,0) (0,0.5) (0.5,0.5) with fractional bins; 4 auto;
# 5 auto with fractional bins; 6-9 the same fixed centres with rounded bins (6 is the default: the control).
import sys, os, json
HERE=os.path.dirname(os.path.abspath(__file__)); EV=os.path.join(os.path.dirname(HERE),'evidence'); sys.path.insert(0,HERE)
import v66_rulers
G={'e':('h156-r25-160-gap-43.75-multi',1135.65,2.5,25),'o':('h156-r25-161-gap-43.75-multi',1135.65,2.5,25),
   'c4':('h156-core4-128-gap-37-multi',1297,2.0,20),'c5':('h156-core5-128-gap-37-multi',1297,2.0,20)}
OLD={'e':'h155-r25-160-gap-43.75-multi','o':'h150-r25-161-gap-43.75','c4':'h124-core4-128-gap-37','c5':'h124-core5-128-gap-37'}
LAB=['(0,0) frac','(.5,0) frac','(0,.5) frac','(.5,.5) frac','auto','auto frac','(0,0)','(.5,0)','(0,.5)','(.5,.5)']
ld=lambda n:json.load(open(os.path.join(EV,n+'.json')))
def rd(k,c=None):
    n,tc,L,R=G[k]; kr='Rc'+(f'_c{c}' if c is not None else ''); ks='shape'+(f'_c{c}' if c is not None else '')
    return v66_rulers.fit(n,tc,L,R,1.7,2.3,2.0,key_r=kr,key_s=ks,places=4)
res={'labels':LAB}
for k,(n,*_) in G.items():
    if not os.path.exists(os.path.join(EV,n+'.json')): continue
    d=ld(n); res[k]={'run':n,'main':rd(k),'c':[rd(k,i) for i in range(10)],'axis_mean':[round(sum(a[j] for a in d['axis_c4'])/len(d['axis_c4']),4) for j in (0,1)],
        'control_c6':d['Rc_c6']==d['Rc'],'repro_old':d['Rc']==ld(OLD[k])['Rc']}
    print(k,res[k])
sp=lambda v:round(max(v)-min(v),4)
if 'e' in res: res['T2_span']=sp(res['e']['c'][0:4]); res['T2']=res['T2_span']<0.02; res['rounded_span_e']=sp(res['e']['c'][6:10])
if 'o' in res: res['frac_span_o']=sp(res['o']['c'][0:4]); res['rounded_span_o']=sp(res['o']['c'][6:10])
if 'e' in res and 'o' in res:
    res['T1_gap']=round(res['e']['c'][4]-res['o']['c'][4],4); res['T1']=abs(res['T1_gap'])<=0.03
    res['autofrac_gap']=round(res['e']['c'][5]-res['o']['c'][5],4)
if 'c4' in res and 'c5' in res:
    st=[round(res['c5']['c'][i]-res['c4']['c'][i],4) for i in range(10)]; res['steps']=st
    res['T3_span']=sp(st[6:10]); res['T3']=res['T3_span']<0.02; res['core4_span']=sp(res['c4']['c'][6:10]); res['core5_span']=sp(res['c5']['c'][6:10])
print({k:res[k] for k in ('T1_gap','T1','autofrac_gap','T2_span','T2','rounded_span_e','frac_span_o','rounded_span_o','steps','T3_span','T3','core4_span','core5_span') if k in res})
json.dump(res,open(os.path.join(EV,'h156-v72.json'),'w'))
