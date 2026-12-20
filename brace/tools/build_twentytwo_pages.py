# H090-H092: a forecast from the first third, oval cores from first principles, Re 300 at gap 8.5 every step.
import os, json, subprocess
HERE=os.path.dirname(os.path.abspath(__file__)); BR=os.path.dirname(HERE); ROOT=os.path.dirname(BR); EV=os.path.join(BR,'evidence')
src=open(os.path.join(HERE,'build_pages.py')).read(); CSS=src.split("CSS='''")[1].split("'''")[0]; JS=src.split("JS=r'''")[1].split("'''")[0]
J=lambda n:json.load(open(os.path.join(EV,n)))












V=J('h067-v35.json'); R=V['runs']






V=J('h090-v41.json'); O=J('h093-oval.json')
E90={'full':V['full'],'fc':V['forecast'],'err':V['E1_err'],'rep':V['repeat_diff'],'old':V['v37_160_gap12'],'seen':V['seen']}
E91={'meas':O['meas'],'r':O['r'],'mean':O['mean'],'rerr':O['r_err'],'merr':O['mean_err'],'cores':O['r_cores']}
E92={'e':V['re300'],'err':V['E3_err'],'coarse':V['re300_coarse']}
GEN=r"""function draw(){const cv=$("cv"),g=cv&&cv.getContext?cv.getContext("2d"):null;if(!g)return;const W=cv.width,H=cv.height;g.clearRect(0,0,W,H);const S=SER();
 const P=(x,y,z)=>{x-=.5;z-=.5;let X=x*Math.cos(ang)-z*Math.sin(ang),Z=x*Math.sin(ang)+z*Math.cos(ang);let Y=y*Math.cos(.4)-Z*Math.sin(.4);Z=y*Math.sin(.4)+Z*Math.cos(.4);const s=H*1.3/(Z+2.4);return[W/2+X*s*1.3,H*0.62-Y*s*1.3];};
 g.strokeStyle="rgba(74,80,96,.5)";S.rows.forEach(([lab,pts,z])=>{g.beginPath();let a=P(0,S.Y(0),z),b=P(1,S.Y(0),z);g.moveTo(a[0],a[1]);g.lineTo(b[0],b[1]);g.stroke();const q=P(-0.05,S.Y(S.y0),z);g.fillStyle="#4a5060";g.font="11px JetBrains Mono, monospace";g.fillText(lab,q[0]-50,q[1]);
  pts.forEach(([x,y,c])=>{for(let k=0;k<36;k++){const u=2*Math.PI*k/36,p=P(S.X(x)+0.022*Math.cos(u),S.Y(y),z+0.07*Math.sin(u));g.fillStyle=c;g.fillRect(p[0]-1.3,p[1]-1.3,2.6,2.6);}});});
 g.font="11px JetBrains Mono, monospace";g.fillStyle="#4a5060";g.fillText(S.caption,10,H-8);}"""
SER90=r"""SER=()=>{return {X:x=>(x-11)/7,Y:y=>(y-500)/550*0.75,y0:500,caption:'early-third forecast (gold) against the measured crossing (blue) · gaps 14 and 16 were seen, gap 12 was not',rows:[['measured',[[12,E.full.interp,'rgba(26,82,118,.85)'],[14,E.seen['14'].meas,'rgba(26,82,118,.85)'],[16,E.seen['16'].meas,'rgba(26,82,118,.85)']],0.3],['forecast',[[12,E.fc,'rgba(196,130,40,.9)'],[14,E.seen['14'].forecast,'rgba(196,130,40,.6)'],[16,E.seen['16'].forecast,'rgba(196,130,40,.6)']],0.7]]}};"""
SER91=r"""SER=()=>{const g=['8.5','10','12','14','16'];return {X:x=>(x-8)/9,Y:y=>(y-200)/1000*0.75,y0:200,caption:'crossing time against gap · blue measured (128³) · gold oval model, radial width · red oval model, mean width',rows:[['measured',g.map(k=>[+k,E.meas[k],'rgba(26,82,118,.85)']),0.15],['oval r',g.map(k=>[+k,E.r[k],'rgba(196,130,40,.85)']),0.5],['oval mean',g.map(k=>[+k,E.mean[k],'rgba(192,57,43,.8)']),0.85]]}};"""
SER92=r"""SER=()=>{return {X:x=>(x-1)/3,Y:y=>(y-255)/40*0.75,y0:255,caption:'96³ Re 300 gap 8.5 · left: every 20 steps (v0+40) · right: every step · gold: the model, and the 5% line below it',rows:[['measured',[[1.5,E.coarse,'rgba(26,82,118,.85)'],[2.5,E.e.interp,'rgba(26,82,118,.85)']],0.3],['model',[[1.5,283.3,'rgba(196,130,40,.85)'],[2.5,283.3,'rgba(196,130,40,.85)'],[2,283.3*0.95,'rgba(192,57,43,.7)']],0.7]]}};"""
TORI=r'''function draw(){const cv=$("cv"),g=cv&&cv.getContext?cv.getContext("2d"):null;if(!g)return;const W=cv.width,H=cv.height;g.clearRect(0,0,W,H);
 const P=(x,y,z)=>{let X=x*Math.cos(ang)-z*Math.sin(ang),Z=x*Math.sin(ang)+z*Math.cos(ang);let Y=y*Math.cos(.35)-Z*Math.sin(.35);Z=y*Math.sin(.35)+Z*Math.cos(.35);const s=H*1.5/(Z+70);return[W/2+X*s*1.1,H/2-Y*s*1.1,Z];};
 const S=SERIES();const col=[[196,163,90],[26,82,118]];const pts=[];
 S.forEach(([t,dZ,dR,two,z0],n)=>{const R=[S.R+dR/2,S.R-dR/2],zz=[dZ/2,-dZ/2];[0,1].forEach(k=>{if(k===1&&!two)return;for(let a=0;a<72;a++)for(let b=0;b<10;b++){const u=2*Math.PI*a/72,v=2*Math.PI*b/10,r=1.5;const x=(R[k]+r*Math.cos(v))*Math.cos(u),y=(R[k]+r*Math.cos(v))*Math.sin(u),z=z0+zz[k]+r*Math.sin(v);pts.push([...P(x,z,y),col[k],Math.cos(v)]);}});});
 pts.sort((a,b)=>b[2]-a[2]).forEach(([x,y,z,c,cv2])=>{const l=Math.max(.35,Math.min(1,.8+.2*cv2));g.fillStyle="rgb("+c.map(q=>Math.round(q*l)).join(",")+")";g.fillRect(x-1.3,y-1.3,2.6,2.6);});
 g.font="11px JetBrains Mono, monospace";g.fillStyle="#4a5060";S.forEach(([t,dZ,dR,two,z0])=>{const q=P(S.R+6,z0,0);g.fillText("t="+t+"  ΔZ="+dZ+" ΔR="+dR+(two?"":"  (one ring)"),q[0],q[1]);});
 g.fillText("measured ΔZ, ΔR and ring count, drawn as tori · radii shown as R₀ ± ΔR/2 (the mean radius is not stored: ornament)",10,H-8);}'''
P=[
 dict(n=90,slug='early-third-forecast',d=E90,title='A Forecast From the First Third',eq='160³ gap 12: forecast 546.2 from the first third (radii and radial cores, straight lines) · measured 525.7 · +3.9%',tier='[box · id] · the oval reading, out of sample',
  tag='Straight lines through the first third miss what the cores do later.',
  eli5='We tried to guess when the back ring would get through, watching only the first third of the race. We measured how big the rings and their tubes were early on, drew straight lines to guess how they would keep changing, and fed that into the model. The guess was about 4 percent too slow. We had tried the same trick on two races we had already seen and it was too slow there too, so we expected this. The tubes do something later that a straight line cannot see coming.',
  body=['Recipe (early_forecast.py, committed before the full run crossed): front ring first; over the samples up to a third of the 128³ crossing time, fit each ring\'s radius and radial core size squared as straight lines in time; extrapolate; drive the thin model with them.','Not blind: 160³ gap 12 was run in v0+37 (525.65), and the recipe was 3.1% and 4.9% late on gaps 14 and 16. Prediction written first (E1): within 1.5% of the new run. DEAD (tombstone 150): 546.16 against the measured crossing (+3.9%).','The rerun repeats v0+37\'s crossing to within the difference shown on the page (the lattice is deterministic).'],
  draw=None,scale='h090-early-160-gap-30,h090-basin-160-gap-30',
  ids=[('E1: the early-third forecast is within 1.5%',"Math.abs(E.err)<=0.015",False),('the forecast is late, as on the two seen gaps',"E.err>0&&E.seen['14'].forecast>E.seen['14'].meas&&E.seen['16'].forecast>E.seen['16'].meas",True),('the rerun repeats v0+37 within a step',"Math.abs(E.rep)<=1",True)],
  bad="E.err=0.001",limits='A third of a run, straight lines. The core history after the first third carries the answer.'),
 dict(n=91,slug='oval-model',d=E91,title='Oval, But the Wrong Way Round',eq='oval cores from strain (radial width): +0.9% at gap 14, +2.6% at 16 · mean width: +15%, +20% · the model stretches the rear core across the path; the lattice stretches it along',tier='[box · id] · the physics at zero, tested',
  tag='Closer numbers, wrong picture.',
  eli5='We tried to work out the squished tube shapes from the rules alone: the front ring\'s pull squeezes the back ring\'s tube. The model got the passing time a bit closer than before, but when we looked at the shape it made, the back tube was squished the wrong way, standing up instead of lying along the path. A right answer for a wrong reason does not count, so this one goes in the graveyard too.',
  body=['oval_model.py (committed with E2 before it ran): core area from volume plus diffusion; aspect ratio from the steady elliptical vortex patch in a pure strain (e/ω = L(L−1)/((L²+1)(L+1)), held at its maximum, L = 2.89, beyond 0.150); e and direction from the other ring\'s velocity gradient at the core centre.','Predictions written first (E2r, E2mean): within 1.5% at 14 and 16. Both DEAD (tombstone 148). E2r: +0.87%, +2.58%. E2mean: +14.9%, +19.8%.','Side check: at gap 16 the model\'s rear core is 11.7 across by 4.1 along the path; the lattice\'s is about 5 across by 10 along. Wrong way round, so E2r\'s closeness is not credited.'],
  draw=None,
  ids=[('E2r within 1.5% at gaps 14 and 16',"Math.abs(E.rerr['14'])<=0.015&&Math.abs(E.rerr['16'])<=0.015",False),('E2mean within 1.5% at gaps 14 and 16',"Math.abs(E.merr['14'])<=0.015&&Math.abs(E.merr['16'])<=0.015",False),('the model stretches the rear core across the path (wrong way)',"E.cores['16'].rear[1]>E.cores['16'].rear[2]",True)],
  bad="E.cores['16'].rear=[4.9,4,11]",limits='Quasi-steady strain at the core centre only; the real core is pulled through the other ring\'s whole field.'),
 dict(n=92,slug='re300-every-step',d=E92,title='Every Step, Same Miss',eq='96³ Re 300 gap 8.5, every step from 540 to 660: 266.99 · v0+40\'s every-20 estimate: 267.30 · −5.76% from the sealed 283.30',tier='[box · id] · the sampling doubt, removed',
  tag='The coarse samples were telling the truth.',
  eli5='Last time the Re 300 race ended just outside our 5 percent rule, and I said maybe our snapshots were too far apart to see the exact moment. So we took a snapshot every single step around the crossing. The exact moment was almost the same as before. The miss is real: the model really is more than 5 percent slow there.',
  body=['96³, τ 0.51, gap 8.5, SAMPLE_WINDOW 540–660 (every lattice step), basin detector.','Prediction written first (E3): within 5% of 283.30. DEAD (tombstone 149): 266.99, −5.76%. The every-20 interpolation (267.30) was 0.3 off.','So tombstone 146 stands, without the sampling doubt.'],
  draw=None,scale='h092-re300-96-gap-12.75-every',
  ids=[('E3: within 5% of the sealed forecast',"Math.abs(E.err)<=0.05",False),('the coarse estimate was within 1 of the every-step one',"Math.abs(E.coarse-E.e.interp)<=1",True)],
  bad="E.err=0.01",limits='One run.'),
]
DRAW90=SER90+GEN
DRAW91=SER91+GEN
DRAW92=SER92+GEN
BARS={90:DRAW90,91:DRAW91,92:DRAW92}
def stamp(obj): return subprocess.run(['node','-e',"function fnv(s){let h=0x811c9dc5;for(let i=0;i<s.length;i++){h^=s.charCodeAt(i);h=Math.imul(h,0x01000193)>>>0;}return('00000000'+h.toString(16)).slice(-8);}console.log(fnv(JSON.stringify(JSON.parse(require('fs').readFileSync(0,'utf8')))))"],input=json.dumps(obj),capture_output=True,text=True,check=True).stdout.strip()
slug=lambda p:f"h{p['n']:03d}-{p['slug']}.html"; start=367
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
    prev=slug(P[idx-1]) if idx else 'h089-160-line-ring-order.html'; nxt=slug(P[idx+1]) if idx+1<len(P) else 'index.html'
    js=JS.replace('__E__',json.dumps(p['d'],separators=(',',':'))).replace('__STAMP__',stamp(p['d'])).replace('__IDS__',json.dumps([[a,b,c] for a,b,c in p['ids']])).replace('__BARS__','null').replace('__START__',str(start)).replace('BADCODE',json.dumps(p['bad']))
    js=js.replace('let ang=0.7;function draw(){','let ang=0.7;const E=E0;function _unused(){')+'\n'+((p['draw']+'\n'+TORI) if p['draw'] else BARS[p['n']])+('\n'+EXTRA[p['n']][1] if p['n'] in EXTRA else '')
    basic='\n'.join([f"{p['n']}0 REM {p['title'].upper()}",f"{p['n']}1 PRINT \"{p['eq']}\"",f"{p['n']}2 FOR I={start} TO {start+len(p['ids'])-1}: CHECK I: NEXT I",f"{p['n']}2.1 FAILED PREDICTIONS STAY ON THE PAGE, STAMPED DEAD",f"{p['n']}3 PLANT {p['bad']}",f"{p['n']}3.1 THE PLANT MUST BREAK A CLAIM",f"{p['n']}4 LIMIT \"{p['limits']}\""])
    html=f'''<!DOCTYPE html><html lang="en"><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width, initial-scale=1.0"><title>H{p['n']:03d} — {p['title']}</title><style>{CSS}</style></head>
<body data-n="{p['n']:03d}"><div class="c"{(' data-scale-run="'+p['scale']+'"') if p.get('scale') else ''}>
<div class="hd"><div class="num">H{p['n']:03d} — {p['title']}</div><div class="eq">{p['eq']}</div><div class="tag">{p['tag']}</div></div>
<div class="iid">{p['tier']} · Navier–Stokes in Hilbert and Jacobi space · claude-geometria · 2026-12-20 (v0+41)</div>
<div class="eli5"><p>{p['eli5']}</p></div>
<div class="body">{''.join('<p>'+x+'</p>' for x in p['body'])}</div>
<div class="box"><h3>The measurement, in 3D</h3><input type="range" min="0" max="628" value="70" style="width:100%" oninput="ang=this.value/100;draw()"><canvas id="cv" width="900" height="520"></canvas></div>{EXTRA[p["n"]][0] if p["n"] in EXTRA else ""}
<div class="box"><h3>Identities, re-checked in your browser</h3><div id="ids"></div><button onclick="runAll()">RE-CHECK</button><button class="bad" onclick="plantBad()">PLANT A BAD VALUE</button><pre id="out"></pre></div>
<div class="box"><h3>What this cannot see</h3><p>{p['limits']}</p></div>
<div class="box"><h3>Reproduce</h3><pre>brace/fluid/early_forecast.py · oval_model.py · v41_oval.py · v41.py · PREDICTIONS-v0+41.txt  →  brace/evidence/ (fingerprint {stamp(p['d'])})</pre></div>
<div class="box"><h3>BASIC</h3><pre>{basic}</pre></div>
<div class="orn">Ornament, declared: background numeral, gold rules, tube thickness and colours of drawn tori, bar shading. Every count, position and curve is measured.</div>
<div class="nav"><a href="{prev}">← previous</a><a href="index.html">index</a><a href="{nxt}">next →</a></div>
</div><script>{js}</script></body></html>'''
    open(os.path.join(ROOT,'docs',slug(p)),'w').write(html); start+=len(p['ids'])
print('built H090-H092; identities I367-I%03d'%(start-1))
