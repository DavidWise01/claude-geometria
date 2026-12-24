# v0+70 recommendation 3: every sealed bet read through v66_rulers (v0+66 to v0+69) judged again on four places.
# The runs and bars are taken from each turn's own script (its RUNS table, parsed, not copied); the bets are listed here
# with the bar each script used. A stamp that changes is printed; none is rewritten on its page (pages are frozen).
import sys, os, json, ast
HERE=os.path.dirname(os.path.abspath(__file__)); EV=os.path.join(os.path.dirname(HERE),'evidence'); sys.path.insert(0,HERE)
import v66_rulers
def runs(v):
    t=ast.parse(open(os.path.join(HERE,f'v{v}.py')).read())
    for n in t.body:
        if isinstance(n,ast.Assign) and getattr(n.targets[0],'id',None)=='RUNS': return ast.literal_eval(n.value)
def rd(v,k,p,w2=False):
    n,tc,L,R=runs(v)[k]
    return v66_rulers.fit(n,tc,L,R,1.7,2.3,2.0,places=p,**({'key_r':'Rc_w2','key_s':'shape_w2'} if w2 else {}))
# (turn, bet, reading function of places, target, bar, kind)  kind 'near': |x-target|<=bar ; 'spread': x<=bar
B=[(66,'J1',lambda p:rd(66,'w245',p),16.3855,0.05,'near'),(66,'J2',lambda p:rd(66,'w255',p),16.330,0.05,'near'),
   (66,'G1',lambda p:rd(66,'c5',p)-rd(66,'c4',p),0.365,0.03,'near'),
   (67,'K1',lambda p:rd(67,'k1',p),16.385,0.02,'near'),(67,'K2',lambda p:rd(67,'k2',p),16.386,0.02,'near'),
   (67,'N1',lambda p:(lambda w:max(w)-min(w))([rd(66,'w245',p,1),rd(66,'w255',p,1),rd(67,'k1',p,1),rd(67,'k2',p,1)]),0,0.02,'spread'),
   (67,'F1',lambda p:rd(67,'c5',p)-rd(67,'c4',p),0.527,0.03,'near'),
   (68,'P1a',lambda p:rd(68,'e158',p),16.385,0.03,'near'),(68,'P1b',lambda p:rd(68,'o161',p),16.276,0.03,'near'),
   (68,'P2',lambda p:rd(68,'nyq',p),16.276,0.03,'near'),(68,'P3',lambda p:rd(68,'c5',p)-rd(68,'c4',p),0.612,0.03,'near'),
   (69,'Q1',lambda p:rd(69,'q1',p),16.276,0.03,'near'),(69,'Q2',lambda p:rd(69,'q2',p),16.385,0.03,'near'),
   (69,'Q3',lambda p:rd(69,'c5',p)-rd(69,'c4',p),0.625,0.03,'near')]
def judge(x,tg,bar,kind): m=abs(x-tg) if kind=='near' else x; return m<=bar+1e-12, bar-m   # 1e-12: a margin of exactly 0 counts as inside
out=[];changed=[]
for v,b,f,tg,bar,kind in B:
    try: x3,x4=round(f(3),3),round(f(4),4)
    except (KeyError,TypeError,FileNotFoundError) as e: out.append({'turn':v,'bet':b,'error':repr(e)}); continue
    (s3,m3),(s4,m4)=judge(x3,tg,bar,kind),judge(x4,tg,bar,kind)
    row={'turn':f'v0+{v}','bet':b,'three':x3,'four':x4,'margin3':round(m3,4),'margin4':round(m4,4),'near_edge':abs(m3)<=0.002,'stamp3':'LIT' if s3 else 'DEAD','stamp4':'LIT' if s4 else 'DEAD'}
    out.append(row);print(row)
    if s3!=s4: changed.append(b)
res={'bets':out,'near_edge':[r['bet'] for r in out if r.get('near_edge')],'changed':changed}
print('near the edge (|margin| <= 0.002 on three places):',res['near_edge'],' changed on four places:',changed)
json.dump(res,open(os.path.join(EV,'h154-v70-rejudge.json'),'w'))
