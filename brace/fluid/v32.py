# H055-H057 post-processing (U1, U2, U4 in PREDICTIONS-v0+32.txt, written before the runs).
import sys, os, json
HERE=os.path.dirname(os.path.abspath(__file__)); EV=os.path.join(os.path.dirname(HERE),'evidence'); sys.path.insert(0,HERE)
from passes import crossings
J=lambda n:json.load(open(os.path.join(EV,n+'.json')))
def pen(d):   # as in v31.py: sub-cell penetration past the front ring's plane, both rings present, refused samples skipped
    s0=-1 if d['dZ'][0]<0 else 1; idx=[i for i in range(len(d['t'])) if d['two'][i] and d['dZc'][i] is not None]
    p=max(-s0*d['dZc'][i] for i in idx); cr=crossings(d['t'],d['dZc'],d['two'])
    i=min(idx,key=lambda k:abs(d['dZc'][k])); rear=0 if s0<0 else 1
    return {'penetration':round(p,3),'crossings':cr,'t_closest':d['t'][i],'i_closest':i,'rear':rear,'head':round(abs(d['dRc'][i]),3)}
def regime(p,L=1.0):   # p in cells of the board; L the length scale (1 at 64^3, 1.5 at the scaled board)
    q=p/L
    return 'never' if q<-2 else ('reach' if q<=0 else 'cross')
out={}
# U1: scaled board
G=[12.75,13.125,13.5,13.875,14.25,14.625,15,15.375,15.75]; S=[]
for g in G:
    d=J('h055-scaled-gap-%g'%g); r={'gap':g,'gap_over_1.5':round(g/1.5,4)}|pen(d); r['pen_over_1.5']=round(r['penetration']/1.5,3); r['regime']=regime(r['penetration'],1.5); S.append(r)
out['scaled']=S
def step(rows,a,b):  # between the last gap in regime a and the first gap past it
    la=[r['gap'] for r in rows if r['regime']==a]; nb=[r['gap'] for r in rows if r['regime']==b or (b=='reach' and r['regime']=='cross')]
    return [max(la) if la else None,min([g for g in nb if not la or g>max(la)],default=None)]
out['reach_step']=step(S,'never','reach'); out['cross_step']=[max([r['gap'] for r in S if r['regime']!='cross'],default=None),min([r['gap'] for r in S if r['regime']=='cross'],default=None)]
inside=lambda st,lo,hi:None not in st and lo<=st[0] and st[1]<=hi
out['U1_reach']=inside(out['reach_step'],12.75,13.875); out['U1_cross']=inside(out['cross_step'],14.25,15.375); out['U1']=out['U1_reach'] and out['U1_cross']
out['regime_order_breaks']=sum(1 for a,b in zip(S,S[1:]) if ['never','reach','cross'].index(b['regime'])<['never','reach','cross'].index(a['regime']))
# U2: core shape in the flat stretch
F=[]
for g in (8.75,9,9.25,9.5,9.75,10):
    d=J('h056-flat-gap-%g'%g); r=pen(d); i=r['i_closest']; rr=r['rear']; s=d['shape'][i][rr]; s0=d['shape'][0][rr]
    F.append({'gap':g,'t':d['t'][i],'sr':round(s[0],3),'sz':round(s[1],3),'ratio':round(s[1]/s[0],3),'ratio0':round(s0[1]/s0[0],3),'front_ratio':round(d['shape'][i][1-rr][1]/d['shape'][i][1-rr][0],3),
              'penetration':r['penetration'],'map_t':[k for k in d['maps'] if k!='0']})
out['flat']=F; out['U2']=all(f['ratio']<=0.8 for f in F if 9<=f['gap']<=9.75)
# U4: core 2.5
C=[{'gap':g}|pen(J('h057-core25-gap-%g'%g)) for g in (11.5,12,12.5)]; out['core25']=C; out['U4']=any(c['crossings'] for c in C)
json.dump(out,open(os.path.join(EV,'h055-v32.json'),'w'))
print(json.dumps({k:v for k,v in out.items()},default=str)[:3500])
