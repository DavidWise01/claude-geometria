# v0+66. Sealed in PREDICTIONS-v0+66.txt (with drawer lookups) before the runs. Fitted ruler default; for this turn's
# runs the no-cut radius and shape (Rc_w2, shape_w2, recorded from v0+66 on) are also read, unsealed (AMBER).
import sys, os, json
HERE=os.path.dirname(os.path.abspath(__file__)); EV=os.path.join(os.path.dirname(HERE),'evidence'); sys.path.insert(0,HERE)
import onset, v66_rulers
RUNS={'w245':('h145-r24.5-157-gap-42.875',1135.65,2.45,24.5),'w255':('h145-r25.5-163-gap-44.625',1135.65,2.55,25.5),
      'c4':('h146-core4-154-gap-42',1746,2.0,20),'c5':('h146-core5-154-gap-42',1746,2.0,20)}
res={}
for k,(n,tc,L,R) in RUNS.items():
    if not os.path.exists(os.path.join(EV,n+'.json')): continue
    f=onset.onset(n,tc,L); res[k]={'run':n,'fit':round(f['Rc_rear_128']*L/2.0*20.0/R,3),'fit_onset':f['onset']}
    try: res[k]['w2']=v66_rulers.fit(n,tc,L,R,1.7,2.3,2.0,key_r='Rc_w2',key_s='shape_w2')
    except Exception as e: res[k]['w2']=None; res[k]['w2_err']=str(e)[:80]
    print(k,res[k])
if 'w245' in res: res['J1']=abs(res['w245']['fit']-16.3855)<=0.05
if 'w255' in res: res['J2']=abs(res['w255']['fit']-16.330)<=0.05
if 'w245' in res and 'w255' in res: res['wide_series']=[16.386,res['w245']['fit'],16.385,res['w255']['fit'],16.275]; res['cpr']=[24,24.5,25,25.5,26]
if 'c4' in res and 'c5' in res: res['step21']=round(res['c5']['fit']-res['c4']['fit'],3); res['G1']=abs(res['step21']-0.365)<=0.03
print({k:res[k] for k in ('J1','J2','wide_series','step21','G1') if k in res})
json.dump(res,open(os.path.join(EV,'h145-v66.json'),'w'))
