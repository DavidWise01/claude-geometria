# H105-H107: the ridge measure sealed and tested blind (gap 17.5), gap 18 re-anchored, what the front ring's pull does to the ridge.
import os, json, subprocess
HERE=os.path.dirname(os.path.abspath(__file__)); BR=os.path.dirname(HERE); ROOT=os.path.dirname(BR); EV=os.path.join(BR,'evidence')
src=open(os.path.join(HERE,'build_pages.py')).read(); CSS=src.split("CSS='''")[1].split("'''")[0]; JS=src.split("JS=r'''")[1].split("'''")[0]
J=lambda n:json.load(open(os.path.join(EV,n)))












V=J('h067-v35.json'); R=V['runs']











V=J('h118-v52.json')
E118={'c':[[3,15.977],[4,16.346],[5,17.123],[6,17.665],[7,V['Q2']['Rc_rear_128']]],'f':V['Q1']['Rc_rear_128'],'Q1':V['Q1']['lit'],'Q2':V['Q2']['lit'],'on160':V['Q1']['onset'],'on7':V['Q2']['onset']}
E119={'g175':[[3,15.977],[4,16.346],[5,17.123]],'g21':[[3,V['Q4']['Rc_rear_128']],[4,16.939],[5,V['Q3']['Rc_rear_128']]],'Q3':V['Q3']['lit'],'Q4':V['Q4']['lit']}
GEN=r"""function draw(){const cv=$("cv"),g=cv&&cv.getContext?cv.getContext("2d"):null;if(!g)return;const W=cv.width,H=cv.height;g.clearRect(0,0,W,H);const S=SER();
 const P=(x,y,z)=>{x-=.5;z-=.5;let X=x*Math.cos(ang)-z*Math.sin(ang),Z=x*Math.sin(ang)+z*Math.cos(ang);let Y=y*Math.cos(.4)-Z*Math.sin(.4);Z=y*Math.sin(.4)+Z*Math.cos(.4);const s=H*1.3/(Z+2.4);return[W/2+X*s*1.3,H*0.62-Y*s*1.3];};
 g.strokeStyle="rgba(74,80,96,.5)";S.rows.forEach(([lab,pts,z])=>{g.beginPath();let a=P(0,S.Y(S.y0),z),b=P(1,S.Y(S.y0),z);g.moveTo(a[0],a[1]);g.lineTo(b[0],b[1]);g.stroke();const q=P(-0.05,S.Y(S.y0),z);g.fillStyle="#4a5060";g.font="11px JetBrains Mono, monospace";g.fillText(lab,q[0]-60,q[1]);
  pts.forEach(([x,y,c])=>{for(let k=0;k<36;k++){const u=2*Math.PI*k/36,p=P(S.X(x)+0.012*Math.cos(u),S.Y(y),z+0.05*Math.sin(u));g.fillStyle=c;g.fillRect(p[0]-1.2,p[1]-1.2,2.4,2.4);}});});
 (S.marks||[]).forEach(([x,lab,c])=>{const a=P(S.X(x),S.Y(S.y0),0.15),b=P(S.X(x),S.Y(S.y0),0.85);g.strokeStyle=c;g.setLineDash([4,4]);g.beginPath();g.moveTo(a[0],a[1]);g.lineTo(b[0],b[1]);g.stroke();g.setLineDash([]);g.fillStyle=c;g.fillText(lab,b[0]+4,b[1]-4);});
 g.font="11px JetBrains Mono, monospace";g.fillStyle="#4a5060";g.fillText(S.caption,10,H-8);}"""
SER118=r"""SER=()=>{return {X:x=>(x-2.5)/5,Y:y=>(y-15.5)*0.38,y0:15.5,caption:'gap 17.5, Re 200 · rear radius at onset (128³ cells) for cores 3–7 · gold: 128³ · blue: core 3 on 160³ (Q1) and core 7 (Q2), both sealed first',
 rows:[['128³',E.c.map(q=>[q[0],q[1],q[0]===7?'rgba(26,82,118,.95)':'rgba(196,130,40,.95)']),0.4],['160³',[[3,E.f,'rgba(26,82,118,.95)']],0.7]],marks:[]}};"""
SER119=r"""SER=()=>{return {X:x=>(x-2.5)/3,Y:y=>(y-15.5)*0.4,y0:15.5,caption:'rear radius at onset against core size · gold: gap 17.5 · blue: gap 21 · the core-size steps are about half as big at gap 21',
 rows:[['gap 17.5',E.g175.map(q=>[q[0],q[1],'rgba(196,130,40,.95)']),0.35],['gap 21',E.g21.map(q=>[q[0],q[1],'rgba(26,82,118,.95)']),0.65]],marks:[]}};"""
q1,q2,q3,q4=V['Q1'],V['Q2'],V['Q3'],V['Q4']
P=[
 dict(n=118,slug='core-line-ends',d=E118,title='Core 3 Holds on a Finer Grid; the Core Line Bends',eq='gap 17.5 · core 3 on 160³: %.2f (128³ gave 15.98; sealed 15.68–16.28, LIT) · core 7: %.2f (line through 5 and 6 said 18.21; sealed 17.71–18.71, LIT)'%(q1['Rc_rear_128'],q2['Rc_rear_128']),tier='[box · id] · two sealed, both LIT',
  tag='The thinnest core was not a coarse-grid artefact, and the line flattens at the fat end.',
  eli5='The thinnest smoke-ring middle was only 3 squares wide, so we worried the grid was too coarse to see it properly. We ran it again on a finer grid and got the same answer, within about two hundredths of a square. Then we tried an even fatter middle, size 7. Our straight line said it would land at 18.2; it landed at 17.9, still inside the window we allowed, but lower: the line is starting to bend flat at the fat end.',
  body=['Two new runs, Re 200, gap 17.5, from t = 0: core 3 on 160³ (3.75 cells across; radii scaled by 2/2.5 to 128³ cells) and core 7 on 128³. Onset: v49.onset, unchanged.','<b>Q1 LIT</b>: core 3 on 160³ reaches onset at %.3f (128³: 15.977; the grids agree within 0.14%%), at t = %.1f (128³: 640.3). <b>Q2 LIT</b>: core 7 at %.2f, t = %.1f.'%(q1['Rc_rear_128'],q1['onset'],q2['Rc_rear_128'],q2['onset']),'Not sealed (AMBER): the steps between core sizes are 0.37, 0.78, 0.54, %.2f cells, so above core 5 the line flattens. Onset keeps coming sooner with core size (640, 599, 508, 421, %.0f).'%(q2['Rc_rear_128']-17.665,q2['onset'])],
  draw=None,scale='h118-core7-128-gap-35',
  ids=[('Q1: core 3 on 160³ in 15.68–16.28',"E.Q1",True),('Q2: core 7 in 17.71–18.71',"E.Q2",True),('the two grids agree on core 3 within 0.2 cells',"Math.abs(E.f-15.977)<0.2",True),('the step from core 6 to 7 is smaller than from 5 to 6',"(E.c[4][1]-E.c[3][1])<(E.c[3][1]-E.c[2][1])",True)],
  bad="E.Q1=false",limits='One gap; the finer grid checked only core 3.'),
 dict(n=119,slug='core-and-gap-interact',d=E119,title='Core Size and Gap Do Not Simply Add',eq='gap 21 · sealed as gap 21\'s core-4 radius plus gap 17.5\'s core step: core 5 17.72 ± 0.4 → %.2f (DEAD) · core 3 16.57 ± 0.4 → %.2f (LIT)'%(q3['Rc_rear_128'],q4['Rc_rear_128']),tier='[box · id] · one LIT, one DEAD',
  tag='At the wider gap, the core matters about half as much.',
  eli5='We guessed that making the ring\'s middle fatter would change things by the same amount whether the rings started close or far apart. For the thin middle the guess landed. For the fat middle it was too high: at the wider gap, a fatter middle made about half as much difference as it did at the closer gap. So the two changes don\'t just stack; one changes how much the other matters.',
  body=['Two new runs, 128³, Re 200, gap 21, from t = 0: core 5 and core 3 (core 4 at gap 21 is H112). The forecasts assumed no interaction: gap 21\'s core-4 value (16.939) plus the core step measured at gap 17.5.','<b>Q3 DEAD</b>: core 5 at %.2f, under the sealed 17.32–18.12 (the step from core 4 was +%.2f, against +0.777 at gap 17.5). <b>Q4 LIT</b>: core 3 at %.2f, inside 16.17–16.97 (step %.2f, against −0.369 at gap 17.5).'%(q3['Rc_rear_128'],q3['Rc_rear_128']-16.939,q4['Rc_rear_128'],q4['Rc_rear_128']-16.939),'What it means (AMBER): both core steps at gap 21 are about half their size at gap 17.5 (+0.31 against +0.78, −0.18 against −0.37). Q4 landed only because its step was small to begin with and the band was ±0.4. Core size and gap interact; a forecast that adds them will miss whenever the core step is large.'],
  draw=None,scale='h119-core5-128-gap-42',
  ids=[('Q3: core 5 at gap 21 in 17.32–18.12',"E.Q3",False),('Q4: core 3 at gap 21 in 16.17–16.97',"E.Q4",True),('the core-4-to-5 step at gap 21 is under half its gap-17.5 size',"(E.g21[2][1]-E.g21[1][1])<0.5*(E.g175[2][1]-E.g175[1][1])",True)],
  bad="E.Q4=false",limits='Two gaps and three core sizes; one grid; one Reynolds number.'),
]
BARS={118:SER118+GEN,119:SER119+GEN}





def stamp(obj): return subprocess.run(['node','-e',"function fnv(s){let h=0x811c9dc5;for(let i=0;i<s.length;i++){h^=s.charCodeAt(i);h=Math.imul(h,0x01000193)>>>0;}return('00000000'+h.toString(16)).slice(-8);}console.log(fnv(JSON.stringify(JSON.parse(require('fs').readFileSync(0,'utf8')))))"],input=json.dumps(obj),capture_output=True,text=True,check=True).stdout.strip()
slug=lambda p:f"h{p['n']:03d}-{p['slug']}.html"; start=451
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
    prev=slug(P[idx-1]) if idx else 'h117-gap-25-clock.html'; nxt=slug(P[idx+1]) if idx+1<len(P) else 'index.html'
    js=JS.replace('__E__',json.dumps(p['d'],separators=(',',':'))).replace('__STAMP__',stamp(p['d'])).replace('__IDS__',json.dumps([[a,b,c] for a,b,c in p['ids']])).replace('__BARS__','null').replace('__START__',str(start)).replace('BADCODE',json.dumps(p['bad']))
    js=js.replace('let ang=0.7;function draw(){','let ang=0.7;const E=E0;function _unused(){')+'\n'+((p['draw']+'\n'+TORI) if p['draw'] else BARS[p['n']])+('\n'+EXTRA[p['n']][1] if p['n'] in EXTRA else '')
    basic='\n'.join([f"{p['n']}0 REM {p['title'].upper()}",f"{p['n']}1 PRINT \"{p['eq']}\"",f"{p['n']}2 FOR I={start} TO {start+len(p['ids'])-1}: CHECK I: NEXT I",f"{p['n']}2.1 FAILED PREDICTIONS STAY ON THE PAGE, STAMPED DEAD",f"{p['n']}3 PLANT {p['bad']}",f"{p['n']}3.1 THE PLANT MUST BREAK A CLAIM",f"{p['n']}4 LIMIT \"{p['limits']}\""])
    html=f'''<!DOCTYPE html><html lang="en"><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width, initial-scale=1.0"><title>H{p['n']:03d} — {p['title']}</title><style>{CSS}</style></head>
<body data-n="{p['n']:03d}"><div class="c"{(' data-scale-run="'+p['scale']+'"') if p.get('scale') else ''}>
<div class="hd"><div class="num">H{p['n']:03d} — {p['title']}</div><div class="eq">{p['eq']}</div><div class="tag">{p['tag']}</div></div>
<div class="iid">{p['tier']} · Navier–Stokes in Hilbert and Jacobi space · claude-geometria · 2026-12-22 (v0+52)</div>
<div class="eli5"><p>{p['eli5']}</p></div>
<div class="body">{''.join('<p>'+x+'</p>' for x in p['body'])}</div>
<div class="box"><h3>The measurement, in 3D</h3><input type="range" min="0" max="628" value="70" style="width:100%" oninput="ang=this.value/100;draw()"><canvas id="cv" width="900" height="520"></canvas></div>{EXTRA[p["n"]][0] if p["n"] in EXTRA else ""}
<div class="box"><h3>Identities, re-checked in your browser</h3><div id="ids"></div><button onclick="runAll()">RE-CHECK</button><button class="bad" onclick="plantBad()">PLANT A BAD VALUE</button><pre id="out"></pre></div>
<div class="box"><h3>What this cannot see</h3><p>{p['limits']}</p></div>
<div class="box"><h3>Reproduce</h3><pre>brace/fluid/v45_head.py (sealed) · v47.py · v49.py · v52.py · PREDICTIONS-v0+52.txt  →  brace/evidence/ (fingerprint {stamp(p['d'])})</pre></div>
<div class="box"><h3>BASIC</h3><pre>{basic}</pre></div>
<div class="orn">Ornament, declared: background numeral, gold rules, tube thickness and colours of drawn tori, bar shading. Every count, position and curve is measured.</div>
<div class="nav"><a href="{prev}">← previous</a><a href="index.html">index</a><a href="{nxt}">next →</a></div>
</div><script>{js}</script></body></html>'''
    open(os.path.join(ROOT,'docs',slug(p)),'w').write(html); start+=len(p['ids'])
print('built H118-H119; identities I451-I%03d'%(start-1))
