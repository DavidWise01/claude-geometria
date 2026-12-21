# v0+50. Sealed in PREDICTIONS-v0+50.txt before the runs. Onset by v49.onset (the one ruler, interpolated); the rear
# ring chosen at half a reference pass: 1135.6 for the gap 17.5 runs, 2162 for gap 23.
import sys, os, json
HERE=os.path.dirname(os.path.abspath(__file__)); EV=os.path.join(os.path.dirname(HERE),'evidence'); sys.path.insert(0,HERE)
import v49
res={}
for key,name,ref in (('thick','h114-thick-128-gap-35',1135.6),('re150','h115-re150-128-gap-35',1135.6),('g23','h114-onset-128-gap-46',2162.0)):
    if os.path.exists(os.path.join(EV,name+'.json')):
        o=v49.onset(name,ref); res[key]={'run':name,'ref_pass':ref,**(o or {'onset':None})}; print(key,res[key])
inb=lambda k:k in res and res[k].get('Rc_rear') is not None and 15.5<=res[k]['Rc_rear']<=17.1
if 'thick' in res: res['N1']=inb('thick')
if 're150' in res: res['N2']=inb('re150')
if 'g23' in res:
    t=res['g23'].get('onset'); res['N3']={'onset':t,'forecast':1078,'err_pct':None if t is None else round((t-1078)/1078*100,2),'lit':t is not None and 1003<=t<=1154}; res['N4']=inb('g23')
print({k:res[k] for k in ('N1','N2','N3','N4') if k in res})
json.dump(res,open(os.path.join(EV,'h114-v50.json'),'w'))
