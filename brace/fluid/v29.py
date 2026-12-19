# H043, H044, H046 post-processing (R1, R2, R4 in PREDICTIONS-v0+29.txt, written before the runs).
import sys, os, json
HERE=os.path.dirname(os.path.abspath(__file__)); EV=os.path.join(os.path.dirname(HERE),'evidence'); sys.path.insert(0,HERE)
from passes import threads
J=lambda n:json.load(open(os.path.join(EV,n+'.json')))
def head(d,cut='0.5'):
    Z=d['dZc'] if cut=='0.5' else d['cuts'][cut]['dZc']; R=d['dRc'] if cut=='0.5' else d['cuts'][cut]['dRc']   # same as cuts_core.head
    th=threads(d['t'],d['dZ'],d['two']); end=th[0][1] if th else d['first_single']
    idx=[i for i,t in enumerate(d['t']) if t<=end and d['two'][i]]; i=min(idx,key=lambda j:(abs(Z[j]),-d['t'][j]))
    return {'kind':'pass' if th else 'merge','t':d['t'][i],'head':round(abs(R[i]),3),'threads':th,'first_single':d['first_single']}

out={}
# R1: core 1.5 line
C=[{'gap':g}|head(J(f'h043-core15-gap-{g}')) for g in (6,7,8)]+[{'gap':g}|head(J(f'h039-core15-gap-{g}')) for g in (9,10,11,12)]
for c in C: c['head_over_R']=round(c['head']/10,4)
M=[c['head_over_R'] for c in C if c['kind']=='merge']; P=[c['head_over_R'] for c in C if c['kind']=='pass']
out['core15']=C; out['core15_line']=[max(M),min(P)] if M and P else None; out['core2_line']=[0.4603,0.4822]
out['R1_merge_found']=bool(M); out['R1_line_below_core2']=bool(M and P and min(P)<0.4603 and max(M)<0.4603)
out['core15_separates']=bool(M and P and min(P)>max(M))
# R2: cut-free weighting
EVN=['gap-7','gap-8','gap-9','gap-10','gap-12','gap-14','re300-gap-9','re300-gap-10','unequal-gap-9','unequal-gap-12']
T=[]; same=True
for k in EVN:
    d=J('h044-w2-'+k); o=J('h040-cuts-'+k); same&=(d['dZ']==o['dZ'] and d['first_single']==o['first_single'] and d['dRc']==o['dRc'])
    h=head(d,'w2'); T.append({'event':k,'w2':h['head'],'half':head(d)['head'],'kind':h['kind']})
Pw=[r['w2'] for r in T if r['kind']=='pass']; Mw=[r['w2'] for r in T if r['kind']=='merge']
out['w2_table']=T; out['w2_reruns_match']=bool(same); out['w2_sep']=[min(Pw),max(Mw)]; out['R2_w2_separates']=min(Pw)>max(Mw)
# R4
R4=[]
for n,lab in (('h046-unequal-gap-10','stronger rear, gap 10'),('h046-equal-gap-9.5','equal, gap 9.5')):
    h=head(J(n)); side='inside' if 4.603<h['head']<4.822 else ('matches' if (h['kind']=='pass')==(h['head']>=4.822) else 'contradicts')
    R4.append({'run':n,'label':lab}|h|{'verdict':side})
out['R4']=R4
for r in R4: r['w2']=head(J(r['run']),'w2')['head']
out['R4_w2_consistent']=all((r['kind']=='pass')==(r['w2']>out['w2_sep'][1]) for r in R4) and all((r['kind']=='merge')==(r['w2']<out['w2_sep'][0]) for r in R4)
# cut-free weighting at core 1.5: merges 6, 7, 8 (full runs) against passes 9, 10 (short reruns with the weighting)
C2=[{'gap':g,'w2':head(J(f'h043-core15-gap-{g}'),'w2')['head'],'kind':'merge'} for g in (6,7,8)]+[{'gap':g}|{'w2':head(J(f'h043-w2-core15-gap-{g}'),'w2')['head'],'kind':head(J(f'h043-w2-core15-gap-{g}'),'w2')['kind']} for g in (9,10)]
out['core15_w2']=C2; out['core15_w2_separates']=min(c['w2'] for c in C2 if c['kind']=='pass')>max(c['w2'] for c in C2 if c['kind']=='merge')
lo,hi=4.603,4.822
for r in R4:
    if r['verdict']=='inside': lo,hi=(lo,min(hi,r['head'])) if r['kind']=='pass' else (max(lo,r['head']),hi)
out['line_after']=[lo,hi]
for n in ('h043-core15-gap-8','h039-core15-gap-9','h046-unequal-gap-10','h046-equal-gap-9.5'):
    out['series_'+n]={k:J(n)[k][:14] for k in ('t','dZ','dR','two')}
json.dump(out,open(os.path.join(EV,'h043-v29.json'),'w'))
print({k:v for k,v in out.items() if not k.startswith('series_')})
