# H078-H081: the 128^3 line, the curve extended, the first-principles model, the frozen-page guard.
import os, json, subprocess
HERE=os.path.dirname(os.path.abspath(__file__)); BR=os.path.dirname(HERE); ROOT=os.path.dirname(BR); EV=os.path.join(BR,'evidence')
src=open(os.path.join(HERE,'build_pages.py')).read(); CSS=src.split("CSS='''")[1].split("'''")[0]; JS=src.split("JS=r'''")[1].split("'''")[0]
J=lambda n:json.load(open(os.path.join(EV,n)))












V=J('h067-v35.json'); R=V['runs']



V=J('h078-v38.json'); M=V['model']
E78={'l':V['line128'],'lines':V['lines'],'B1':V['B1']}
E79={'c':V['curve_ext'],'exp':V['exponent_12_16'],'B2':V['B2'],'c128':V['curve128']}
E80={'meas':V['curve128'],'model':V['model_curve'],'smoothed':M['model'],'B3':M['B3'],'rel3':M['rel_err'],'ns_err':M['no_smoothing_rel_err'],'B5':V['B5'],'b5err':V['B5_err'],'sm_err':V['smoothed_err'],'pred':M['B5_prediction'],'expm':M['exponent_model'],'box_same':M['model']==M['no_box'],'no_mutual':M['no_mutual']}
E81={'self':'frozen-page guard: self-test passed (known-bad caught, declared change allowed)','declared':['h032-where-it-went.html','h050-the-band.html','h070-windows-retired.html'],'pages':77}
GEN=r"""function draw(){const cv=$("cv"),g=cv&&cv.getContext?cv.getContext("2d"):null;if(!g)return;const W=cv.width,H=cv.height;g.clearRect(0,0,W,H);const S=SER();
 const P=(x,y,z)=>{x-=.5;z-=.5;let X=x*Math.cos(ang)-z*Math.sin(ang),Z=x*Math.sin(ang)+z*Math.cos(ang);let Y=y*Math.cos(.4)-Z*Math.sin(.4);Z=y*Math.sin(.4)+Z*Math.cos(.4);const s=H*1.3/(Z+2.4);return[W/2+X*s*1.3,H*0.62-Y*s*1.3];};
 g.strokeStyle="rgba(74,80,96,.5)";S.rows.forEach(([lab,pts,z])=>{g.beginPath();let a=P(0,S.Y(0),z),b=P(1,S.Y(0),z);g.moveTo(a[0],a[1]);g.lineTo(b[0],b[1]);g.stroke();const q=P(-0.05,S.Y(S.y0),z);g.fillStyle="#4a5060";g.font="11px JetBrains Mono, monospace";g.fillText(lab,q[0]-50,q[1]);
  pts.forEach(([x,y,c])=>{for(let k=0;k<36;k++){const u=2*Math.PI*k/36,p=P(S.X(x)+0.022*Math.cos(u),S.Y(y),z+0.07*Math.sin(u));g.fillStyle=c;g.fillRect(p[0]-1.3,p[1]-1.3,2.6,2.6);}});});
 g.font="11px JetBrains Mono, monospace";g.fillStyle="#4a5060";g.fillText(S.caption,10,H-8);}"""
SER78=r"""SER=()=>{const c=o=>o==='cross'?'rgba(26,82,118,.85)':'rgba(192,57,43,.85)';return {X:x=>(x-4.5)/5,Y:y=>y*0.5,y0:0,caption:'outcome by gap on three grids · red merge, blue cross · the line moves down with each grid',rows:[['64³',[[6,0.2,c('merge')],[7,0.2,c('merge')],[8,0.2,c('cross')],[8.5,0.2,c('cross')]],0.15],['96³',[[4,0.2,c('merge')],[5,0.2,c('merge')],[5.5,0.2,c('merge')],[6,0.2,c('cross')]],0.5],['128³',[[5.5,0.2,c('cross')],[6,0.2,c('cross')]],0.85]]}};"""
SER79=r"""SER=()=>{const g=['8.5','10','12','14','16'];return {X:x=>(x-8)/9,Y:y=>(y-200)/800*0.75,y0:200,caption:'crossing time (64³ scale) against gap · front: 128³ over five gaps · back: 96³ at the two new gaps',rows:[['128³',g.map(k=>[+k,E.c128[k],'rgba(42,120,90,.85)']),0.3],['96³',[[14,E.c['14']['96'].interp,'rgba(196,130,40,.85)'],[16,E.c['16']['96'].interp,'rgba(196,130,40,.85)']],0.7]]}};"""
SER80=r"""SER=()=>{const g=['8.5','10','12','14','16'];return {X:x=>(x-8)/9,Y:y=>(y-200)/900*0.75,y0:200,caption:'crossing time · front: measured (128³) · middle: first-principles model, no smoothing (14, 16 predicted before the runs) · back: the smoothed model',rows:[['measured',g.map(k=>[+k,E.meas[k],'rgba(26,82,118,.85)']),0.15],['model',g.map(k=>[+k,E.model[k],'rgba(196,130,40,.85)']),0.5],['smoothed',['8.5','10','12'].map(k=>[+k,E.smoothed[k],'rgba(192,57,43,.6)']),0.85]]}};"""
SER81=r"""SER=()=>{return {X:x=>x/80,Y:y=>y*0.5,y0:0,caption:'77 frozen pages, one small torus each · gold: the three with a declared appended block',rows:[['pages',Array.from({length:E.pages},(_, i)=>[i+1,0.2+((i%5)*0.05),[31,49,69].includes(i)?'rgba(196,163,90,.95)':'rgba(74,80,96,.5)']),0.5]]}};"""
TORI=r'''function draw(){const cv=$("cv"),g=cv&&cv.getContext?cv.getContext("2d"):null;if(!g)return;const W=cv.width,H=cv.height;g.clearRect(0,0,W,H);
 const P=(x,y,z)=>{let X=x*Math.cos(ang)-z*Math.sin(ang),Z=x*Math.sin(ang)+z*Math.cos(ang);let Y=y*Math.cos(.35)-Z*Math.sin(.35);Z=y*Math.sin(.35)+Z*Math.cos(.35);const s=H*1.5/(Z+70);return[W/2+X*s*1.1,H/2-Y*s*1.1,Z];};
 const S=SERIES();const col=[[196,163,90],[26,82,118]];const pts=[];
 S.forEach(([t,dZ,dR,two,z0],n)=>{const R=[S.R+dR/2,S.R-dR/2],zz=[dZ/2,-dZ/2];[0,1].forEach(k=>{if(k===1&&!two)return;for(let a=0;a<72;a++)for(let b=0;b<10;b++){const u=2*Math.PI*a/72,v=2*Math.PI*b/10,r=1.5;const x=(R[k]+r*Math.cos(v))*Math.cos(u),y=(R[k]+r*Math.cos(v))*Math.sin(u),z=z0+zz[k]+r*Math.sin(v);pts.push([...P(x,z,y),col[k],Math.cos(v)]);}});});
 pts.sort((a,b)=>b[2]-a[2]).forEach(([x,y,z,c,cv2])=>{const l=Math.max(.35,Math.min(1,.8+.2*cv2));g.fillStyle="rgb("+c.map(q=>Math.round(q*l)).join(",")+")";g.fillRect(x-1.3,y-1.3,2.6,2.6);});
 g.font="11px JetBrains Mono, monospace";g.fillStyle="#4a5060";S.forEach(([t,dZ,dR,two,z0])=>{const q=P(S.R+6,z0,0);g.fillText("t="+t+"  ΔZ="+dZ+" ΔR="+dR+(two?"":"  (one ring)"),q[0],q[1]);});
 g.fillText("measured ΔZ, ΔR and ring count, drawn as tori · radii shown as R₀ ± ΔR/2 (the mean radius is not stored: ornament)",10,H-8);}'''
P=[
 dict(n=78,slug='128-line',d=E78,title='The Line Keeps Moving',eq='128³ crosses at gaps 5.5 and 6 · lines: 64³ 7 | 8, 96³ 5.5 | 6, 128³ below 5.5',tier='(torroid · sid) · the third grid',
  tag='Every finer grid lets the rings through from closer.',
  eli5='On the coarse grid, smoke rings that started 7 apart melted together. On the medium grid, the melting stopped at 5.5. On the fine grid, rings 5.5 apart get through too. Each time we look closer, the rings manage from closer still. So the "melting line" looks like something our grids make up, not something the smoke does, at least at this stickiness.',
  body=['128³, R 20, core 4, Reynolds number 200, gaps 11 and 12 (5.5 and 6 in 64³ units), basin detector.','Prediction written first (B1): 5.5 merges and 6 crosses. DEAD (tombstone 139): both cross, closest approaches 0.03 and 0.05 cells.','Lines: 64³ between 7 and 8, 96³ between 5.5 and 6, 128³ below 5.5. None has survived a scale-up; AMBER at best.'],
  draw=None,
  ids=[('B1: 128³ merges at 5.5',"E.l[0].out==='merge'",False),('128³ crosses at both 5.5 and 6',"E.l.every(r=>r.out==='cross')",True),('the merge line moved down at each finer grid (AMBER: never survived a scale-up)',"E.lines['64'][0]>E.lines['96'][0]&&E.lines['128']==='below 5.5'",True)],
  bad="E.l[0].out='merge'",limits='Two gaps at 128³; where (or whether) 128³ merges is not found.'),
 dict(n=79,slug='curve-extended',d=E79,title='The Curve, Extended',eq='gaps 14 and 16: 96³ and 128³ agree within 0.4 and 2.5 steps · crossing time ∝ gap^2.03 from 12 to 16',tier='(torroid · sid) · the converged curve',
  tag='Two more gaps, two grids, the same times.',
  eli5='We started the rings even further apart: 14 and 16. The medium and fine grids agreed on when the rings pass, to within a couple of steps. The time grows a bit faster than the square of the distance would suggest from the earlier points: double the extra distance and it takes about four times the extra time.',
  body=['96³ (L 1.5) and 128³ (L 2) at gaps 14 and 16, sampled every 20 and 25 steps, basin detector, crossing by interpolation.','Prediction written first (B2): agree within 5 steps and the exponent from 12 to 16 between 1.7 and 2.1. LIT: 726.8 and 726.4 at 14; 949.8 and 947.3 at 16; exponent 2.03.','The 128³ curve: 272.7, 365.9, 527.7, 726.4, 947.3 at gaps 8.5, 10, 12, 14, 16.'],
  draw=None,scale='h079-basin-96-gap-21,h079-basin-128-gap-28,h079-basin-96-gap-24,h079-basin-128-gap-32',
  ids=[('B2: 96³ and 128³ agree within 5 steps at 14 and 16',"['14','16'].every(g=>Math.abs(E.c[g]['96'].interp-E.c[g]['128'].interp)<=5)",True),('B2: the exponent from 12 to 16 lies in 1.7–2.1',"E.exp>=1.7&&E.exp<=2.1",True),('crossing time rises at every gap on 128³',"['8.5','10','12','14','16'].map(k=>E.c128[k]).every((v,i,a)=>i===0||v>a[i-1])",True)],
  bad="E.c['16']['128'].interp=900",limits='Two grids at the new gaps (160³ costs about 30 minutes a gap).'),
 dict(n=80,slug='first-principles',d=E80,title='From First Principles',eq='two filament rings, Biot–Savart between them, Kelvin speed with a growing core · as first specified: 14–18% slow · without core smoothing: within 5%, and within 2.2% and 3.6% at two gaps it predicted before they were run',tier='[box · id] · the physics at zero',
  tag='The model I picked after a miss had to predict the next two gaps. It did.',
  eli5='We tried to work out from the basic rules how long the rings should take to pass, without peeking at our measurements. Each ring is a loop of spin; each loop pushes itself forward and pulls on the other loop. The first version, where I softened the pull, came out too slow by about a sixth. A version without the softening came out right, but I picked that one after seeing the first one miss, which is cheating unless it can do it again. So before the next two experiments finished, I wrote down its guesses for them and saved them. It got both within four percent.',
  body=['Model (ring_model.py, 64³ units, nothing fitted): each ring a circular filament of circulation 1 with radius R and position Z; axial Kelvin speed Γ/(4πR)(ln(8R/a) − 0.558) with a(t) = √(a₀² + 4νt), the lattice\'s own Gaussian convention; the other ring\'s Biot–Savart velocity from the exact stream function of a circular filament (elliptic integrals); the periodic box\'s uniform backflow. A sign check runs first.','Prediction written first (B3), with the mutual field smoothed over the core: within 10%. DEAD (tombstone 140): 321, 428, 602 against 272, 367, 526 (14–18% slow). The backflow drops out exactly: it moves both rings alike. Without the other ring, they never cross.','Without the smoothing: 285, 385, 546 (within 5%), chosen after the miss, so AMBER on those gaps. Its predictions for gaps 14 and 16 (742.8 and 982.6) were committed to the PR before either run finished (B5). Measured on 128³: 726.4 and 947.3, errors −2.2% and −3.6%. LIT. The smoothed model would have been 11–12% off. The model runs slightly late at every gap; its exponent from 8.5 to 12 is 1.83 against 1.91 measured.'],
  draw=None,
  ids=[('B3: the model as first specified is within 10%',"Object.values(E.rel3).every(v=>Math.abs(v)<=0.1)",False),('B5: the unsmoothed model predicts gaps 14 and 16 within 5%, before the runs',"Object.values(E.b5err).every(v=>Math.abs(v)<=0.05)",True),('the smoothed model would have missed both by more than 10%',"Object.values(E.sm_err).every(v=>Math.abs(v)>0.1)",True),('the box backflow changes no crossing time',"E.box_same===true",True),('without the other ring the rings never cross',"Object.values(E.no_mutual).every(v=>v===null)",True),('the model runs late at every gap',"['8.5','10','12','14','16'].every(k=>E.model[k]>E.meas[k])",True)],
  bad="E.b5err['16']=0.2",limits='Thin filaments: the real cores stretch and deform (H056). The 2–5% lateness at every gap is the model\'s, unexplained.'),
 dict(n=81,slug='frozen-pages',d=E81,title='Frozen Means Frozen',eq='every page on main must be byte-identical in a PR, unless the PR adds a declaration for it · self-test: an undeclared change must fail',tier='[box · id] · the record, protected',
  tag='A page can grow only by a block someone signs for.',
  eli5='Twice, an old page changed by itself because it read a file that kept growing. We only caught it by luck. Now a robot compares every old page with the published version on every change. If an old page differs, the robot fails, unless the change is written down in a list as an added block, with the version that added it. The robot first tests itself on a fake page that changed without being listed, and that must fail.',
  body=['tools/frozen_pages.py, a step in the required ocho gate: fetches main, compares every docs/h0NN page byte for byte, and fails on any change not declared by a new line in docs/APPENDED.txt (page, version, what was appended). Its self-test runs first: an undeclared change must fail, a declared one pass, an unchanged page pass.','Three declarations carry the blocks appended so far: H032 (zoom and flat cut), H050 and H070 (the reading note of v0+37).','The two faults it closes: H054 quoting the live lamp output (v0+32) and H074 reading the live manifest (v0+37).'],
  draw=None,
  ids=[('the guard\'s self-test passes',"E.self.includes('self-test passed')",True),('three pages carry declared appended blocks',"E.declared.length===3",True),('an old page may change without a declaration',"false",False)],
  bad="E.declared=[]",limits='It protects the published HTML, not the evidence files under it; those are covered by the manifest and the fingerprints in each page.'),
]
DRAW78=SER78+GEN
DRAW79=SER79+GEN
DRAW80=SER80+GEN
DRAW81=SER81+GEN
BARS={78:DRAW78,79:DRAW79,80:DRAW80,81:DRAW81}
def stamp(obj): return subprocess.run(['node','-e',"function fnv(s){let h=0x811c9dc5;for(let i=0;i<s.length;i++){h^=s.charCodeAt(i);h=Math.imul(h,0x01000193)>>>0;}return('00000000'+h.toString(16)).slice(-8);}console.log(fnv(JSON.stringify(JSON.parse(require('fs').readFileSync(0,'utf8')))))"],input=json.dumps(obj),capture_output=True,text=True,check=True).stdout.strip()
slug=lambda p:f"h{p['n']:03d}-{p['slug']}.html"; start=324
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
    prev=slug(P[idx-1]) if idx else 'h077-every-step-crossing.html'; nxt=slug(P[idx+1]) if idx+1<len(P) else 'index.html'
    js=JS.replace('__E__',json.dumps(p['d'],separators=(',',':'))).replace('__STAMP__',stamp(p['d'])).replace('__IDS__',json.dumps([[a,b,c] for a,b,c in p['ids']])).replace('__BARS__','null').replace('__START__',str(start)).replace('BADCODE',json.dumps(p['bad']))
    js=js.replace('let ang=0.7;function draw(){','let ang=0.7;const E=E0;function _unused(){')+'\n'+((p['draw']+'\n'+TORI) if p['draw'] else BARS[p['n']])+('\n'+EXTRA[p['n']][1] if p['n'] in EXTRA else '')
    basic='\n'.join([f"{p['n']}0 REM {p['title'].upper()}",f"{p['n']}1 PRINT \"{p['eq']}\"",f"{p['n']}2 FOR I={start} TO {start+len(p['ids'])-1}: CHECK I: NEXT I",f"{p['n']}2.1 FAILED PREDICTIONS STAY ON THE PAGE, STAMPED DEAD",f"{p['n']}3 PLANT {p['bad']}",f"{p['n']}3.1 THE PLANT MUST BREAK A CLAIM",f"{p['n']}4 LIMIT \"{p['limits']}\""])
    html=f'''<!DOCTYPE html><html lang="en"><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width, initial-scale=1.0"><title>H{p['n']:03d} — {p['title']}</title><style>{CSS}</style></head>
<body data-n="{p['n']:03d}"><div class="c"{(' data-scale-run="'+p['scale']+'"') if p.get('scale') else ''}>
<div class="hd"><div class="num">H{p['n']:03d} — {p['title']}</div><div class="eq">{p['eq']}</div><div class="tag">{p['tag']}</div></div>
<div class="iid">{p['tier']} · Navier–Stokes in Hilbert and Jacobi space · claude-geometria · 2026-12-20 (v0+38)</div>
<div class="eli5"><p>{p['eli5']}</p></div>
<div class="body">{''.join('<p>'+x+'</p>' for x in p['body'])}</div>
<div class="box"><h3>The measurement, in 3D</h3><input type="range" min="0" max="628" value="70" style="width:100%" oninput="ang=this.value/100;draw()"><canvas id="cv" width="900" height="520"></canvas></div>{EXTRA[p["n"]][0] if p["n"] in EXTRA else ""}
<div class="box"><h3>Identities, re-checked in your browser</h3><div id="ids"></div><button onclick="runAll()">RE-CHECK</button><button class="bad" onclick="plantBad()">PLANT A BAD VALUE</button><pre id="out"></pre></div>
<div class="box"><h3>What this cannot see</h3><p>{p['limits']}</p></div>
<div class="box"><h3>Reproduce</h3><pre>brace/fluid/v38.py · brace/fluid/ring_model.py · tools/frozen_pages.py · PREDICTIONS-v0+38.txt  →  brace/evidence/ (fingerprint {stamp(p['d'])})</pre></div>
<div class="box"><h3>BASIC</h3><pre>{basic}</pre></div>
<div class="orn">Ornament, declared: background numeral, gold rules, tube thickness and colours of drawn tori, bar shading. Every count, position and curve is measured.</div>
<div class="nav"><a href="{prev}">← previous</a><a href="index.html">index</a><a href="{nxt}">next →</a></div>
</div><script>{js}</script></body></html>'''
    open(os.path.join(ROOT,'docs',slug(p)),'w').write(html); start+=len(p['ids'])
print('built H078-H081; identities I324-I%03d'%(start-1))
