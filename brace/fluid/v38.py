# H078-H080 post-processing (B1-B3, B5 in PREDICTIONS-v0+38.txt). Basin detector; evidence.load refuses anything else.
import sys, os, json, math
HERE=os.path.dirname(os.path.abspath(__file__)); EV=os.path.join(os.path.dirname(HERE),'evidence'); sys.path.insert(0,HERE)
from passes import crossings
import evidence
def cross(n,L):
    d=evidence.load(n); cr=crossings(d['t'],d['dZc'],d['two'])
    idx=[i for i in range(len(d['t'])) if d['two'][i] and d['dZc'][i] is not None]; closest=round(min(abs(d['dZc'][i]) for i in idx)/L,3)
    if not cr: return {'run':n,'out':'merge','closest':closest}
    a=d['t'].index(cr[0][0]); b=d['t'].index(cr[0][1]); za,zb=abs(d['dZc'][a]),abs(d['dZc'][b])
    return {'run':n,'out':'cross','closest':closest,'bracket':[round(d['t'][a]/L**2,2),round(d['t'][b]/L**2,2)],'interp':round((d['t'][a]+(d['t'][b]-d['t'][a])*za/(za+zb))/L**2,2)}
out={}
LN={'64':[(7,'merge'),(8,'cross')],'96':[(5.5,'merge'),(6,'cross')]}
B1=[{'gap':5.5}|cross('h078-basin-128-gap-11',2),{'gap':6}|cross('h078-basin-128-gap-12',2)]
out['line128']=B1; out['lines']={'64':[7,8],'96':[5.5,6],'128':'below 5.5' if B1[0]['out']=='cross' else ([5.5,6] if B1[1]['out']=='cross' else 'above 6')}
out['B1']=B1[0]['out']=='merge' and B1[1]['out']=='cross'
C={'14':{'96':cross('h079-basin-96-gap-21',1.5),'128':cross('h079-basin-128-gap-28',2)},'16':{'96':cross('h079-basin-96-gap-24',1.5),'128':cross('h079-basin-128-gap-32',2)}}
out['curve_ext']=C
prev=json.load(open(os.path.join(EV,'h075-v37.json')))['curve']
t12=prev['12']['128']['interp']; t16=C['16']['128']['interp']; out['exponent_12_16']=round(math.log(t16/t12)/math.log(16/12),3)
out['B2_agree']=all(abs(C[g]['96']['interp']-C[g]['128']['interp'])<=5 for g in C); out['B2']=out['B2_agree'] and 1.7<=out['exponent_12_16']<=2.1
M=json.load(open(os.path.join(EV,'h080-ring-model.json'))); out['model']=M
out['B5_err']={g:round(C[g]['128']['interp']/M['B5_prediction'][g]-1,4) for g in ('14','16')}
out['B5']=all(abs(v)<=0.05 for v in out['B5_err'].values())
out['smoothed_err']={g:round(C[g]['128']['interp']/M['B5_smoothed'][g]-1,4) for g in ('14','16')}
out['B3']=M['B3']
# the full curve on 128^3 with the unsmoothed model beside it
out['curve128']={'8.5':prev['8.5']['128']['interp'],'10':prev['10']['128']['interp'],'12':t12,'14':C['14']['128']['interp'],'16':t16}
out['model_curve']={**M['no_smoothing'],**M['B5_prediction']}
json.dump(out,open(os.path.join(EV,'h078-v38.json'),'w'))
print(json.dumps({k:v for k,v in out.items() if k not in ('model',)},indent=0)[:2500])
