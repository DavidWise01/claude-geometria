# H075-H077: the crossing curve, the 96^3 line, and crossings to the step.
import os, json, subprocess
HERE=os.path.dirname(os.path.abspath(__file__)); BR=os.path.dirname(HERE); ROOT=os.path.dirname(BR); EV=os.path.join(BR,'evidence')
src=open(os.path.join(HERE,'build_pages.py')).read(); CSS=src.split("CSS='''")[1].split("'''")[0]; JS=src.split("JS=r'''")[1].split("'''")[0]
J=lambda n:json.load(open(os.path.join(EV,n)))












V=J('h067-v35.json'); R=V['runs']


V=J('h075-v37.json')
cur=V['curve']; G=['64','96','128','160']; GAPS=['8.5','10','12']
E75={'curve':cur,'conv':V['conv'],'A1':V['A1'],'fine':{g:[cur[k][g]['interp'] for k in GAPS] for g in G}}
E76={'l':V['line96'],'A2':V['A2'],'between':V['line96_between']}
E77={'s':V['step'],'A3':V['A3'],'check':V['interp_check']}
GEN=r"""function draw(){const cv=$("cv"),g=cv&&cv.getContext?cv.getContext("2d"):null;if(!g)return;const W=cv.width,H=cv.height;g.clearRect(0,0,W,H);const S=SER();
 const P=(x,y,z)=>{x-=.5;z-=.5;let X=x*Math.cos(ang)-z*Math.sin(ang),Z=x*Math.sin(ang)+z*Math.cos(ang);let Y=y*Math.cos(.4)-Z*Math.sin(.4);Z=y*Math.sin(.4)+Z*Math.cos(.4);const s=H*1.3/(Z+2.4);return[W/2+X*s*1.3,H*0.62-Y*s*1.3];};
 g.strokeStyle="rgba(74,80,96,.5)";S.rows.forEach(([lab,pts,z])=>{g.beginPath();let a=P(0,S.Y(0),z),b=P(1,S.Y(0),z);g.moveTo(a[0],a[1]);g.lineTo(b[0],b[1]);g.stroke();const q=P(-0.05,S.Y(S.y0),z);g.fillStyle="#4a5060";g.font="11px JetBrains Mono, monospace";g.fillText(lab,q[0]-50,q[1]);
  pts.forEach(([x,y,c])=>{for(let k=0;k<36;k++){const u=2*Math.PI*k/36,p=P(S.X(x)+0.022*Math.cos(u),S.Y(y),z+0.07*Math.sin(u));g.fillStyle=c;g.fillRect(p[0]-1.3,p[1]-1.3,2.6,2.6);}});});
 g.font="11px JetBrains Mono, monospace";g.fillStyle="#4a5060";g.fillText(S.caption,10,H-8);}"""
SER75=r"""SER=()=>{const C={'64':'rgba(192,57,43,.85)','96':'rgba(196,130,40,.85)','128':'rgba(42,120,90,.85)','160':'rgba(26,82,118,.85)'};return {X:x=>(x-8)/4.5,Y:y=>(y-250)/300*0.75,y0:250,caption:'crossing time (64³ time scale) against gap · one row per grid, 64³ in front · the curve the finer grids agree on',rows:['64','96','128','160'].map((g,i)=>[g+'³',[[8.5,E.fine[g][0],C[g]],[10,E.fine[g][1],C[g]],[12,E.fine[g][2],C[g]]],0.1+0.27*i])}};"""
SER76=r"""SER=()=>{return {X:x=>(x-3.5)/5,Y:y=>(y+0)/3*0.6,y0:0,caption:'96³ closest approach (64³ cells) by gap · red merge, blue cross · the line between 5.5 and 6',rows:[['96³',E.l.map(r=>[r.gap,r.closest,r.out==='cross'?'rgba(26,82,118,.85)':'rgba(192,57,43,.85)']),0.5]]}};"""
SER77=r"""SER=()=>{const C=['rgba(192,57,43,.85)','rgba(196,130,40,.85)','rgba(42,120,90,.85)'];return {X:x=>(x-360)/16,Y:y=>y*0.5,y0:0,caption:'gap 10 crossing, every step (dot pairs: the 1-step bracket) · rows 64³, 96³, 128³',rows:E.s.map((s,i)=>[['64³','96³','128³'][i],[[s.bracket[0],0.2,C[i]],[s.bracket[1],0.2,C[i]],[s.old_bracket[0],0.6,'rgba(150,150,150,.6)'],[s.old_bracket[1],0.6,'rgba(150,150,150,.6)']],0.15+0.35*i])}};"""
TORI=r'''function draw(){const cv=$("cv"),g=cv&&cv.getContext?cv.getContext("2d"):null;if(!g)return;const W=cv.width,H=cv.height;g.clearRect(0,0,W,H);
 const P=(x,y,z)=>{let X=x*Math.cos(ang)-z*Math.sin(ang),Z=x*Math.sin(ang)+z*Math.cos(ang);let Y=y*Math.cos(.35)-Z*Math.sin(.35);Z=y*Math.sin(.35)+Z*Math.cos(.35);const s=H*1.5/(Z+70);return[W/2+X*s*1.1,H/2-Y*s*1.1,Z];};
 const S=SERIES();const col=[[196,163,90],[26,82,118]];const pts=[];
 S.forEach(([t,dZ,dR,two,z0],n)=>{const R=[S.R+dR/2,S.R-dR/2],zz=[dZ/2,-dZ/2];[0,1].forEach(k=>{if(k===1&&!two)return;for(let a=0;a<72;a++)for(let b=0;b<10;b++){const u=2*Math.PI*a/72,v=2*Math.PI*b/10,r=1.5;const x=(R[k]+r*Math.cos(v))*Math.cos(u),y=(R[k]+r*Math.cos(v))*Math.sin(u),z=z0+zz[k]+r*Math.sin(v);pts.push([...P(x,z,y),col[k],Math.cos(v)]);}});});
 pts.sort((a,b)=>b[2]-a[2]).forEach(([x,y,z,c,cv2])=>{const l=Math.max(.35,Math.min(1,.8+.2*cv2));g.fillStyle="rgb("+c.map(q=>Math.round(q*l)).join(",")+")";g.fillRect(x-1.3,y-1.3,2.6,2.6);});
 g.font="11px JetBrains Mono, monospace";g.fillStyle="#4a5060";S.forEach(([t,dZ,dR,two,z0])=>{const q=P(S.R+6,z0,0);g.fillText("t="+t+"  ΔZ="+dZ+" ΔR="+dR+(two?"":"  (one ring)"),q[0],q[1]);});
 g.fillText("measured ΔZ, ΔR and ring count, drawn as tori · radii shown as R₀ ± ΔR/2 (the mean radius is not stored: ornament)",10,H-8);}'''
P=[
 dict(n=75,slug='crossing-curve',d=E75,title='The Crossing Curve',eq='crossing time (64³ scale) at gaps 8.5, 10, 12 on 96³–160³: 272 ± 1, 367 ± 3, 526 ± 2.5 · 64³ late by about 6 steps everywhere',tier='(torroid · sid) · the first curve that survives scale-ups',
  tag='Three gaps, four grids. The three finer grids agree on when the rings pass, to within the ruler.',
  eli5='We timed exactly when the back smoke ring passes through the front one, starting from three different distances, on four grids from coarse to fine. The three finer grids agree on the time every time, as closely as our stopwatch can tell. The coarse grid is always a little late. The further apart the rings start, the longer it takes, and the time grows faster than the distance does.',
  body=['Crossing time: the sample bracket where the centre separation changes sign, and a linear interpolation inside it, on the 64³ time scale (t / L²). Basin detector; every file loaded through evidence.load.','Prediction written first (A1): 160³ and 128³ agree within 3 steps, and the 128–160 difference is smaller than the 96–128 one, at gaps 8.5 and 12. The first clause holds at every gap; the second fails (tombstone 137): the three finer grids already agree inside the interpolation\'s error, measured in H077 at up to 2.5 steps.','Curve (160³): 272.2, 366.7, 525.7 at gaps 8.5, 10, 12. 96³–160³ spread: 0.5, 3.9 (1.6 between the every-step 96³ and 128³), 2.1. 64³ is late by 5.6 to 8.0 steps at every gap. Between 8.5 and 12 the time grows about as gap^1.9 (three points: AMBER as a law).'],
  draw=None,scale='h075-basin-160-gap-21.25,h069-basin-160-gap-25,h075-basin-160-gap-30',
  ids=[('A1 as written: agree within 3 steps and the differences shrink, at 8.5 and 12',"E.conv['8.5'].ok&&E.conv['12'].ok",False),('96³, 128³ and 160³ agree within 4 steps at every gap',"['8.5','10','12'].every(k=>{const v=['96','128','160'].map(g=>E.curve[k][g].interp);return Math.max(...v)-Math.min(...v)<4})",True),('64³ crosses later than 160³ at every gap',"['8.5','10','12'].every(k=>E.curve[k]['64'].interp>E.curve[k]['160'].interp+4)",True),('crossing time rises with the gap on every grid',"['64','96','128','160'].every(g=>E.fine[g][0]<E.fine[g][1]&&E.fine[g][1]<E.fine[g][2])",True)],
  bad="E.curve['12']['160'].interp=505",limits='Three gaps; brackets 6–10 steps wide except H077\'s every-step runs; interpolation good to about 2.5 steps.'),
 dict(n=76,slug='96-line',d=E76,title='The 96³ Line',eq='96³ at gaps 4, 5, 5.5: merge, merge, merge · 6: cross · the line between 5.5 and 6 (64³: between 7 and 8)',tier='(torroid · sid) · the line on the finer grid',
  tag='On the finer grid the line is lower, and 5.5 nearly made it.',
  eli5='On the finer grid we started the smoke rings even closer: 4, 5 and 5.5 apart. All three melted together. From 6 apart they get through. So on this grid the line is between 5.5 and 6. At 5.5 the back ring came within three-quarters of a square of getting through. On the coarse grid the line was between 7 and 8, so the line keeps moving as the grid gets finer, and we can\'t call it a fact yet.',
  body=['96³, R 15, core 3, Reynolds number 200, gaps 6, 7.5, 8.25 (4, 5, 5.5 in 64³ units), basin detector; with v0+36\'s 6, 6.67, 8.','Prediction written first (A2): 4 merges and 5.5 crosses. DEAD (tombstone 138): 4, 5 and 5.5 merge, with closest approaches 2.9, 1.9 and 0.74 cells.','Lines by grid: 64³ between 7 and 8, 96³ between 5.5 and 6. AMBER under the standing rule: it moved at the one scale-up it has had.'],
  draw=None,
  ids=[('A2: gap 5.5 crosses at 96³',"E.l.find(r=>r.gap===5.5).out==='cross'",False),('the 96³ line lies between 5.5 and 6 (AMBER: it moved with the grid)',"E.between[0]===5.5&&E.between[1]===6",True),('closest approach shrinks as the gap grows toward the line',"E.l.filter(r=>r.out==='merge').every((r,i,a)=>i===0||r.closest<a[i-1].closest)",True)],
  bad="E.l[2].out='cross'",limits='One grid; a 128³ check at 5.5 and 6 would test whether the line keeps moving.'),
 dict(n=77,slug='every-step-crossing',d=E77,title='Crossings to the Step',eq='gap 10, every step around the crossing: 373.7, 367.3, 365.7 on 64³, 96³, 128³ · inside every old bracket · interpolation good to 2.5 steps',tier='[box · id] · the stopwatch, calibrated',
  tag='The bracket shrank from eight steps to a quarter of one. The answer stayed inside it.',
  eli5='Before, we only checked the rings every few steps, so we knew they passed "somewhere in here". This time we watched every single step right around the moment of passing. Every time, the exact moment was inside our old "somewhere in here", and it keeps getting closer between grids. We also checked our old trick of guessing the moment by drawing a straight line between two looks: it was off by at most two and a half steps.',
  body=['Every step inside a window around the crossing, every 10–25 steps outside, at 64³, 96³ and 128³ (gap 10).','Prediction written first (A3): each crossing inside its old bracket, and the differences still shrinking. LIT: 373.0–374.0, 367.1–367.6, 365.5–365.8 (64³ scale), differences −6.4 then −1.6.','The coarse runs\' linear interpolation against these: −1.5, +2.5, +0.15 steps. That is the tolerance quoted in H075.'],
  draw=None,scale='h077-step-96-gap-15,h077-step-128-gap-20',
  ids=[('A3: every every-step crossing lies inside its old bracket',"E.s.every(s=>s.inside)",True),('the every-step differences shrink from grid to grid',"Math.abs(E.s[2].interp-E.s[1].interp)<Math.abs(E.s[1].interp-E.s[0].interp)",True),('the interpolation is within 2.5 steps on every grid',"Object.values(E.check).every(v=>Math.abs(v)<=2.5)",True),('every bracket is at most one step wide',"E.s.every(s=>s.width<=1)",True)],
  bad="E.s[2].inside=false",limits='Gap 10 only; 160³ every-step not run (about 25 minutes).'),
]
DRAW75=SER75+GEN
DRAW76=SER76+GEN
DRAW77=SER77+GEN
BARS={75:DRAW75,76:DRAW76,77:DRAW77}
def stamp(obj): return subprocess.run(['node','-e',"function fnv(s){let h=0x811c9dc5;for(let i=0;i<s.length;i++){h^=s.charCodeAt(i);h=Math.imul(h,0x01000193)>>>0;}return('00000000'+h.toString(16)).slice(-8);}console.log(fnv(JSON.stringify(JSON.parse(require('fs').readFileSync(0,'utf8')))))"],input=json.dumps(obj),capture_output=True,text=True,check=True).stdout.strip()
slug=lambda p:f"h{p['n']:03d}-{p['slug']}.html"; start=313
EXTRA={32:('''<div class="box"><h3>v0+1 · 2026-12-19 · zoomed: z 55–85</h3><p>Appended, not edited: the drawing above shows each moment whole, and at step 950 the two rings blur into one shape. Here only z = 55 to 85 and r up to 30 are drawn, so the two peaks stand apart (z 64 and 71) before the swallow and one remains after it.</p><input type="range" min="0" max="628" value="40" style="width:100%" oninput="ang2=this.value/100;draw2()"><canvas id="cv2" width="900" height="520"></canvas></div>''',r"""let ang2=0.4;function draw2(){const cv=document.getElementById("cv2"),g=cv&&cv.getContext?cv.getContext("2d"):null;if(!g)return;const W=cv.width,H=cv.height;g.clearRect(0,0,W,H);
 const ts=["950","1025","1100"],Z0=55,Z1=85,RM=30,col=[[196,163,90],[192,57,43],[26,82,118]];let mx=0;ts.forEach(t=>E.maps[t].slice(0,RM).forEach(r=>r.slice(Z0,Z1+1).forEach(v=>mx=Math.max(mx,v))));
 ts.forEach((t,k)=>{const M=E.maps[t],cx=W*(0.2+0.3*k),pts=[];
  const P=(x,y,z)=>{x-=.5;z-=.5;let X=x*Math.cos(ang2)-z*Math.sin(ang2),Zd=x*Math.sin(ang2)+z*Math.cos(ang2);let Y=y*Math.cos(.55)-Zd*Math.sin(.55);Zd=y*Math.sin(.55)+Zd*Math.cos(.55);const sc=H*0.75/(Zd+2.4);return[cx+X*sc,H*0.62-Y*sc,Zd];};
  for(let r=0;r<RM;r++)for(let z=Z0;z<=Z1;z++){const v=M[r][z];if(v<=mx*0.03)continue;pts.push([...P(r/RM,v/mx*0.9,(z-Z0)/(Z1-Z0)),v/mx]);}
  pts.sort((a,b)=>b[2]-a[2]).forEach(([x,y,zz,v])=>{g.fillStyle="rgba("+col[k].join(",")+","+(0.3+0.7*v)+")";g.fillRect(x-1.6,y-1.6,3.2,3.2);});
  const row=E.rows.find(q=>q.t===+t);g.font="11px JetBrains Mono, monospace";g.fillStyle="rgb("+col[k].join(",")+")";g.fillText("t="+t+"  peaks z "+row.peaks.map(p=>p[1]).join(" & "),cx-80,24);});
 g.fillStyle="#4a5060";g.font="11px JetBrains Mono, monospace";g.fillText("zoom z 55–85, r 0–30 · height = ω_θ(r,z) · one shared height scale across the three moments",10,H-8);}
if(typeof window!=="undefined")window.addEventListener("load",draw2);""")}
for idx,p in enumerate(P):
    prev=slug(P[idx-1]) if idx else 'h074-evidence-manifest.html'; nxt=slug(P[idx+1]) if idx+1<len(P) else 'index.html'
    js=JS.replace('__E__',json.dumps(p['d'],separators=(',',':'))).replace('__STAMP__',stamp(p['d'])).replace('__IDS__',json.dumps([[a,b,c] for a,b,c in p['ids']])).replace('__BARS__','null').replace('__START__',str(start)).replace('BADCODE',json.dumps(p['bad']))
    js=js.replace('let ang=0.7;function draw(){','let ang=0.7;const E=E0;function _unused(){')+'\n'+((p['draw']+'\n'+TORI) if p['draw'] else BARS[p['n']])+('\n'+EXTRA[p['n']][1] if p['n'] in EXTRA else '')
    basic='\n'.join([f"{p['n']}0 REM {p['title'].upper()}",f"{p['n']}1 PRINT \"{p['eq']}\"",f"{p['n']}2 FOR I={start} TO {start+len(p['ids'])-1}: CHECK I: NEXT I",f"{p['n']}2.1 FAILED PREDICTIONS STAY ON THE PAGE, STAMPED DEAD",f"{p['n']}3 PLANT {p['bad']}",f"{p['n']}3.1 THE PLANT MUST BREAK A CLAIM",f"{p['n']}4 LIMIT \"{p['limits']}\""])
    html=f'''<!DOCTYPE html><html lang="en"><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width, initial-scale=1.0"><title>H{p['n']:03d} — {p['title']}</title><style>{CSS}</style></head>
<body data-n="{p['n']:03d}"><div class="c"{(' data-scale-run="'+p['scale']+'"') if p.get('scale') else ''}>
<div class="hd"><div class="num">H{p['n']:03d} — {p['title']}</div><div class="eq">{p['eq']}</div><div class="tag">{p['tag']}</div></div>
<div class="iid">{p['tier']} · Navier–Stokes in Hilbert and Jacobi space · claude-geometria · 2026-12-20 (v0+37)</div>
<div class="eli5"><p>{p['eli5']}</p></div>
<div class="body">{''.join('<p>'+x+'</p>' for x in p['body'])}</div>
<div class="box"><h3>The measurement, in 3D</h3><input type="range" min="0" max="628" value="70" style="width:100%" oninput="ang=this.value/100;draw()"><canvas id="cv" width="900" height="520"></canvas></div>{EXTRA[p["n"]][0] if p["n"] in EXTRA else ""}
<div class="box"><h3>Identities, re-checked in your browser</h3><div id="ids"></div><button onclick="runAll()">RE-CHECK</button><button class="bad" onclick="plantBad()">PLANT A BAD VALUE</button><pre id="out"></pre></div>
<div class="box"><h3>What this cannot see</h3><p>{p['limits']}</p></div>
<div class="box"><h3>Reproduce</h3><pre>brace/fluid/v37.py · PREDICTIONS-v0+37.txt  →  brace/evidence/ (fingerprint {stamp(p['d'])})</pre></div>
<div class="box"><h3>BASIC</h3><pre>{basic}</pre></div>
<div class="orn">Ornament, declared: background numeral, gold rules, tube thickness and colours of drawn tori, bar shading. Every count, position and curve is measured.</div>
<div class="nav"><a href="{prev}">← previous</a><a href="index.html">index</a><a href="{nxt}">next →</a></div>
</div><script>{js}</script></body></html>'''
    open(os.path.join(ROOT,'docs',slug(p)),'w').write(html); start+=len(p['ids'])
print('built H075-H077; identities I313-I%03d'%(start-1))
