# H105-H107: the ridge measure sealed and tested blind (gap 17.5), gap 18 re-anchored, what the front ring's pull does to the ridge.
import os, json, subprocess
HERE=os.path.dirname(os.path.abspath(__file__)); BR=os.path.dirname(HERE); ROOT=os.path.dirname(BR); EV=os.path.join(BR,'evidence')
src=open(os.path.join(HERE,'build_pages.py')).read(); CSS=src.split("CSS='''")[1].split("'''")[0]; JS=src.split("JS=r'''")[1].split("'''")[0]
J=lambda n:json.load(open(os.path.join(EV,n)))












V=J('h067-v35.json'); R=V['runs']











V=J('h108-v47.json'); K1=V['K1']; F=V['K1_fit']; K2=V['K2']
E108={'on':K1['rear_aspect_over_2_at'],'fmax':K1['front_aspect_max_before_400'],'x':K1['ridge_crossing'],'fit':F,
      's':[[q['t'],q['rear_aspect'],q['front_aspect'],q['rear']['len'],q['rear']['wid'],q['rear']['r']] for q in K1['series']]}
E109={'x':K2['crossing'],'err':K2['err_pct'],'sha':V['ridge_measure_sha256_prefix'],'ok':K2['lit'],'x128':1135.6}
GEN=r"""function draw(){const cv=$("cv"),g=cv&&cv.getContext?cv.getContext("2d"):null;if(!g)return;const W=cv.width,H=cv.height;g.clearRect(0,0,W,H);const S=SER();
 const P=(x,y,z)=>{x-=.5;z-=.5;let X=x*Math.cos(ang)-z*Math.sin(ang),Z=x*Math.sin(ang)+z*Math.cos(ang);let Y=y*Math.cos(.4)-Z*Math.sin(.4);Z=y*Math.sin(.4)+Z*Math.cos(.4);const s=H*1.3/(Z+2.4);return[W/2+X*s*1.3,H*0.62-Y*s*1.3];};
 g.strokeStyle="rgba(74,80,96,.5)";S.rows.forEach(([lab,pts,z])=>{g.beginPath();let a=P(0,S.Y(S.y0),z),b=P(1,S.Y(S.y0),z);g.moveTo(a[0],a[1]);g.lineTo(b[0],b[1]);g.stroke();const q=P(-0.05,S.Y(S.y0),z);g.fillStyle="#4a5060";g.font="11px JetBrains Mono, monospace";g.fillText(lab,q[0]-60,q[1]);
  pts.forEach(([x,y,c])=>{for(let k=0;k<36;k++){const u=2*Math.PI*k/36,p=P(S.X(x)+0.012*Math.cos(u),S.Y(y),z+0.05*Math.sin(u));g.fillStyle=c;g.fillRect(p[0]-1.2,p[1]-1.2,2.4,2.4);}});});
 (S.marks||[]).forEach(([x,lab,c])=>{const a=P(S.X(x),S.Y(S.y0),0.15),b=P(S.X(x),S.Y(S.y0),0.85);g.strokeStyle=c;g.setLineDash([4,4]);g.beginPath();g.moveTo(a[0],a[1]);g.lineTo(b[0],b[1]);g.stroke();g.setLineDash([]);g.fillStyle=c;g.fillText(lab,b[0]+4,b[1]-4);});
 g.font="11px JetBrains Mono, monospace";g.fillStyle="#4a5060";g.fillText(S.caption,10,H-8);}"""
SER108=r"""SER=()=>{return {X:x=>x/1000,Y:y=>(y-1)*0.35,y0:1,caption:'128³ gap 17.5 from t = 0 · height: length over width of each core (its cells above 80% of its own peak) · red: rear · blue: front · gold dashes: the sealed onset (t 400) and the measured one',
 rows:[['rear',E.s.map(q=>[q[0],q[1],'rgba(192,57,43,.9)']),0.35],['front',E.s.map(q=>[q[0],q[2],'rgba(26,82,118,.9)']),0.65]],marks:[[400,'sealed: 400','rgba(196,130,40,.95)'],[E.on,'measured: '+E.on,'rgba(192,57,43,.95)']]}};"""
SER109=r"""SER=()=>{return {X:x=>(x-1110)/50,Y:y=>y*0.5,y0:0,caption:'gap 17.5 · gold: the sealed forecast (128³\'s 1135.6, ±1% shown as dashes) · blue: where the locked ridge measure saw the pass on 160³',
 rows:[['sealed',[[E.x128,0.3,'rgba(196,130,40,.95)']],0.35],['160³',[[E.x,0.3,'rgba(26,82,118,.95)']],0.65]],marks:[[E.x128*0.99,'−1%','rgba(196,130,40,.7)'],[E.x128*1.01,'+1%','rgba(196,130,40,.7)']]}};"""
P=[
 dict(n=108,slug='the-stretch-begins',d=E108,title='The Stretch Begins Late',eq='128³ gap 17.5 from t = 0 · sealed: the rear core twice as long as wide before t = 400 · measured: at t = 575 · the core grows by 1.9 cells per 100 time units from t ≈ 100 at a near-fixed width (5.4)',tier='[box · id] · a sealed guess, DEAD',
  tag='It starts round, it grows steadily, and it gets there later than we said.',
  eli5='We filmed the back smoke ring\'s middle from the very start of the race, one picture every 12 and a half ticks. It starts as a round blob and then grows longer at a steady pace, about two squares every hundred ticks, while it stays the same width. We had guessed it would be twice as long as wide by tick 400. It only got there at tick 575, so that guess was wrong, and it stays on the page marked wrong. The front ring\'s middle stretches too, but more slowly, and never reached twice before tick 400, which we got right.',
  body=['128³ (core 4), gap 17.5, Reynolds number 200, rerun from t = 0 with swirl maps every 50 lattice steps (12.5 time units) to the pass. Each ring is found in the map itself (the two highest columns at least half a gap apart, tracked map to map), not by the detector. Each core\'s region: cells with |swirl| ≥ 80% of that ring\'s own peak, in its half of the axis. Aspect = cells along the axis over cells across.','Prediction written first (K1): the rear aspect first exceeds 2 before t = 400, and the front\'s never does before t = 400. <b>DEAD</b>: the rear first exceeds 2 at t = 575 (it is 2.0 exactly at 550). The front\'s largest before 400 is 1.75 (that half held). My threshold came from H093\'s swirl-weighted spread, a different measure that reads higher; I sealed a number from one ruler and measured with another.','What the film shows (AMBER, no prediction): the rear core\'s length grows steadily from t ≈ 100, about 1.86 cells per 100 time units, while its width stays near 5.4 cells and its radius shrinks by about 0.93 cells per 100. So the ridge is built slowly from the start, not in a burst. Tracking ends at t = 1000, when the rings come within half a gap. The rerun\'s own ridge crossing is 1135.2, against 1135.6 from the same run with maps every 25 steps.'],
  draw=None,scale='h108-form-128-gap-35',
  ids=[('K1: the rear core is twice as long as wide before t = 400',"E.on<400",False),('the front core is never twice as long as wide before t = 400',"E.fmax<=2",True),('the length grows at a steady pace from t ≈ 100 (over 1 cell per 100)',"E.fit.len_cells_per_100>1",True),('the rerun gives the same crossing within 0.1%',"Math.abs(E.x-1135.6)/1135.6<0.001",True)],
  bad="E.fit.len_cells_per_100=0",limits='One gap, one grid, one threshold (80%); widths are 4 to 6 cells, so one cell moves an aspect by up to 25%.'),
 dict(n=109,slug='blind-finer-grid',d=E109,title='The Locked Measure on a Finer Grid',eq='160³ gap 17.5, never run · sealed: 128³\'s 1135.6 within 1% · the locked ridge measure (hash 41ed9185…) on 160³: '+str(E109['x'])+' · '+('%+.2f'%E109['err'])+'%',tier='[box · id] · out of sample, a second grid',
  tag='Same ruler, finer lattice, sealed before the run.',
  eli5='We ran the same race again on a finer grid of squares, after writing down that the answer should land within one percent of the coarser grid\'s. The measuring method was still locked with its fingerprint. '+('It landed inside the window, so the coarse grid was already fine enough here.' if E109['ok'] else 'It landed outside the window, so the coarse grid was not fine enough here, and the guess is marked wrong.'),
  body=['160³ (core 5), gap 17.5, Reynolds number 200, swirl maps every 25 lattice steps from 6400 to 7800.','Prediction written first (K2): the locked ridge middle\'s crossing within 1% of 1135.6 (1124.2 to 1147.0). '+('<b>LIT</b>' if E109['ok'] else '<b>DEAD</b>')+': '+str(E109['x'])+' ('+('%+.2f'%E109['err'])+'%). The measure\'s file hash was checked before and after: unchanged.'],
  draw=None,scale='h109-blind-160-gap-43.75',
  ids=[('K2: the 160³ crossing within 1% of 128³\'s',"Math.abs(E.err)<=1",E109['ok']),('the measure\'s file is the sealed one (hash prefix)',"E.sha==='41ed918546175483'",True)],
  bad="E.err=3",limits='One gap at two grids; a third grid would say whether the difference is converging.'),
]
BARS={108:SER108+GEN,109:SER109+GEN}
def stamp(obj): return subprocess.run(['node','-e',"function fnv(s){let h=0x811c9dc5;for(let i=0;i<s.length;i++){h^=s.charCodeAt(i);h=Math.imul(h,0x01000193)>>>0;}return('00000000'+h.toString(16)).slice(-8);}console.log(fnv(JSON.stringify(JSON.parse(require('fs').readFileSync(0,'utf8')))))"],input=json.dumps(obj),capture_output=True,text=True,check=True).stdout.strip()
slug=lambda p:f"h{p['n']:03d}-{p['slug']}.html"; start=420
EXTRA0={32:('''<div class="box"><h3>v0+1 · 2026-12-19 · zoomed: z 55–85</h3><p>Appended, not edited: the drawing above shows each moment whole, and at step 950 the two rings blur into one shape. Here only z = 55 to 85 and r up to 30 are drawn, so the two peaks stand apart (z 64 and 71) before the swallow and one remains after it.</p><input type="range" min="0" max="628" value="40" style="width:100%" oninput="ang2=this.value/100;draw2()"><canvas id="cv2" width="900" height="520"></canvas></div>''',r"""let ang2=0.4;function draw2(){const cv=document.getElementById("cv2"),g=cv&&cv.getContext?cv.getContext("2d"):null;if(!g)return;const W=cv.width,H=cv.height;g.clearRect(0,0,W,H);
 const ts=["950","1025","1100"],Z0=55,Z1=85,RM=30,col=[[196,163,90],[192,57,43],[26,82,118]];let mx=0;ts.forEach(t=>E.maps[t].slice(0,RM).forEach(r=>r.slice(Z0,Z1+1).forEach(v=>mx=Math.max(mx,v))));
 ts.forEach((t,k)=>{const M=E.maps[t],cx=W*(0.2+0.3*k),pts=[];
  const P=(x,y,z)=>{x-=.5;z-=.5;let X=x*Math.cos(ang2)-z*Math.sin(ang2),Zd=x*Math.sin(ang2)+z*Math.cos(ang2);let Y=y*Math.cos(.55)-Zd*Math.sin(.55);Zd=y*Math.sin(.55)+Zd*Math.cos(.55);const sc=H*0.75/(Zd+2.4);return[cx+X*sc,H*0.62-Y*sc,Zd];};
  for(let r=0;r<RM;r++)for(let z=Z0;z<=Z1;z++){const v=M[r][z];if(v<=mx*0.03)continue;pts.push([...P(r/RM,v/mx*0.9,(z-Z0)/(Z1-Z0)),v/mx]);}
  pts.sort((a,b)=>b[2]-a[2]).forEach(([x,y,zz,v])=>{g.fillStyle="rgba("+col[k].join(",")+","+(0.3+0.7*v)+")";g.fillRect(x-1.6,y-1.6,3.2,3.2);});
  const row=E.rows.find(q=>q.t===+t);g.font="11px JetBrains Mono, monospace";g.fillStyle="rgb("+col[k].join(",")+")";g.fillText("t="+t+"  peaks z "+row.peaks.map(p=>p[1]).join(" & "),cx-80,24);});
 g.fillStyle="#4a5060";g.font="11px JetBrains Mono, monospace";g.fillText("zoom z 55–85, r 0–30 · height = ω_θ(r,z) · one shared height scale across the three moments",10,H-8);}
if(typeof window!=="undefined")window.addEventListener("load",draw2);""")}
EXTRA={}
for idx,p in enumerate(P):
    prev=slug(P[idx-1]) if idx else 'h107-what-makes-the-ridge.html'; nxt=slug(P[idx+1]) if idx+1<len(P) else 'index.html'
    js=JS.replace('__E__',json.dumps(p['d'],separators=(',',':'))).replace('__STAMP__',stamp(p['d'])).replace('__IDS__',json.dumps([[a,b,c] for a,b,c in p['ids']])).replace('__BARS__','null').replace('__START__',str(start)).replace('BADCODE',json.dumps(p['bad']))
    js=js.replace('let ang=0.7;function draw(){','let ang=0.7;const E=E0;function _unused(){')+'\n'+((p['draw']+'\n'+TORI) if p['draw'] else BARS[p['n']])+('\n'+EXTRA[p['n']][1] if p['n'] in EXTRA else '')
    basic='\n'.join([f"{p['n']}0 REM {p['title'].upper()}",f"{p['n']}1 PRINT \"{p['eq']}\"",f"{p['n']}2 FOR I={start} TO {start+len(p['ids'])-1}: CHECK I: NEXT I",f"{p['n']}2.1 FAILED PREDICTIONS STAY ON THE PAGE, STAMPED DEAD",f"{p['n']}3 PLANT {p['bad']}",f"{p['n']}3.1 THE PLANT MUST BREAK A CLAIM",f"{p['n']}4 LIMIT \"{p['limits']}\""])
    html=f'''<!DOCTYPE html><html lang="en"><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width, initial-scale=1.0"><title>H{p['n']:03d} — {p['title']}</title><style>{CSS}</style></head>
<body data-n="{p['n']:03d}"><div class="c"{(' data-scale-run="'+p['scale']+'"') if p.get('scale') else ''}>
<div class="hd"><div class="num">H{p['n']:03d} — {p['title']}</div><div class="eq">{p['eq']}</div><div class="tag">{p['tag']}</div></div>
<div class="iid">{p['tier']} · Navier–Stokes in Hilbert and Jacobi space · claude-geometria · 2026-12-21 (v0+47)</div>
<div class="eli5"><p>{p['eli5']}</p></div>
<div class="body">{''.join('<p>'+x+'</p>' for x in p['body'])}</div>
<div class="box"><h3>The measurement, in 3D</h3><input type="range" min="0" max="628" value="70" style="width:100%" oninput="ang=this.value/100;draw()"><canvas id="cv" width="900" height="520"></canvas></div>{EXTRA[p["n"]][0] if p["n"] in EXTRA else ""}
<div class="box"><h3>Identities, re-checked in your browser</h3><div id="ids"></div><button onclick="runAll()">RE-CHECK</button><button class="bad" onclick="plantBad()">PLANT A BAD VALUE</button><pre id="out"></pre></div>
<div class="box"><h3>What this cannot see</h3><p>{p['limits']}</p></div>
<div class="box"><h3>Reproduce</h3><pre>brace/fluid/v45_head.py (sealed) · v47.py · PREDICTIONS-v0+47.txt  →  brace/evidence/ (fingerprint {stamp(p['d'])})</pre></div>
<div class="box"><h3>BASIC</h3><pre>{basic}</pre></div>
<div class="orn">Ornament, declared: background numeral, gold rules, tube thickness and colours of drawn tori, bar shading. Every count, position and curve is measured.</div>
<div class="nav"><a href="{prev}">← previous</a><a href="index.html">index</a><a href="{nxt}">next →</a></div>
</div><script>{js}</script></body></html>'''
    open(os.path.join(ROOT,'docs',slug(p)),'w').write(html); start+=len(p['ids'])
print('built H108-H109; identities I420-I%03d'%(start-1))
