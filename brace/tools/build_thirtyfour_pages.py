# H105-H107: the ridge measure sealed and tested blind (gap 17.5), gap 18 re-anchored, what the front ring's pull does to the ridge.
import os, json, subprocess
HERE=os.path.dirname(os.path.abspath(__file__)); BR=os.path.dirname(HERE); ROOT=os.path.dirname(BR); EV=os.path.join(BR,'evidence')
src=open(os.path.join(HERE,'build_pages.py')).read(); CSS=src.split("CSS='''")[1].split("'''")[0]; JS=src.split("JS=r'''")[1].split("'''")[0]
J=lambda n:json.load(open(os.path.join(EV,n)))












V=J('h067-v35.json'); R=V['runs']











V=J('h120-v53.json'); r1,r2,r3=V['R1'],V['R2'],V['R3']
E120={'c':[[3,15.977],[4,16.346],[5,17.123],[6,17.665],[7,17.926],[8,r2['Rc_rear_128']]],'R2':r2['lit'],'R3':r3['lit'],'f':r3['Rc_rear_128'],'on8':r2['onset']}
E121={'st':[[17.5,0.777],[19,round(r1['Rc_rear_128']-16.541,3)],[21,0.308]],'R1':r1['lit'],'r':r1['Rc_rear_128']}
GEN=r"""function draw(){const cv=$("cv"),g=cv&&cv.getContext?cv.getContext("2d"):null;if(!g)return;const W=cv.width,H=cv.height;g.clearRect(0,0,W,H);const S=SER();
 const P=(x,y,z)=>{x-=.5;z-=.5;let X=x*Math.cos(ang)-z*Math.sin(ang),Z=x*Math.sin(ang)+z*Math.cos(ang);let Y=y*Math.cos(.4)-Z*Math.sin(.4);Z=y*Math.sin(.4)+Z*Math.cos(.4);const s=H*1.3/(Z+2.4);return[W/2+X*s*1.3,H*0.62-Y*s*1.3];};
 g.strokeStyle="rgba(74,80,96,.5)";S.rows.forEach(([lab,pts,z])=>{g.beginPath();let a=P(0,S.Y(S.y0),z),b=P(1,S.Y(S.y0),z);g.moveTo(a[0],a[1]);g.lineTo(b[0],b[1]);g.stroke();const q=P(-0.05,S.Y(S.y0),z);g.fillStyle="#4a5060";g.font="11px JetBrains Mono, monospace";g.fillText(lab,q[0]-60,q[1]);
  pts.forEach(([x,y,c])=>{for(let k=0;k<36;k++){const u=2*Math.PI*k/36,p=P(S.X(x)+0.012*Math.cos(u),S.Y(y),z+0.05*Math.sin(u));g.fillStyle=c;g.fillRect(p[0]-1.2,p[1]-1.2,2.4,2.4);}});});
 (S.marks||[]).forEach(([x,lab,c])=>{const a=P(S.X(x),S.Y(S.y0),0.15),b=P(S.X(x),S.Y(S.y0),0.85);g.strokeStyle=c;g.setLineDash([4,4]);g.beginPath();g.moveTo(a[0],a[1]);g.lineTo(b[0],b[1]);g.stroke();g.setLineDash([]);g.fillStyle=c;g.fillText(lab,b[0]+4,b[1]-4);});
 g.font="11px JetBrains Mono, monospace";g.fillStyle="#4a5060";g.fillText(S.caption,10,H-8);}"""
SER120=r"""SER=()=>{return {X:x=>(x-2.5)/6,Y:y=>(y-15.5)*0.38,y0:15.5,caption:'gap 17.5, Re 200 · rear radius at onset (128³ cells), cores 3–8 · red: core 8, sealed at 17.93–18.19, came in under core 7',
 rows:[['core line',E.c.map(q=>[q[0],q[1],q[0]===8?'rgba(192,57,43,.95)':'rgba(196,130,40,.95)']),0.5]],marks:[]}};"""
SER121=r"""SER=()=>{return {X:x=>(x-16.5)/5.5,Y:y=>y*0.9,y0:0,caption:'the core-4-to-5 step in onset radius against gap · gold: measured at 17.5 and 21 · blue: gap 19, sealed on the straight line between them (0.576) and measured',
 rows:[['step',E.st.map(q=>[q[0],q[1],q[0]===19?'rgba(26,82,118,.95)':'rgba(196,130,40,.95)']),0.5]],marks:[[19,'line said 0.576','rgba(26,82,118,.8)']]}};"""
P=[
 dict(n=120,slug='core-line-turns',d=E120,title='The Core Line Turns Over; the Gap-21 Miss Is Real',eq='gap 17.5 · core 8 onset radius %.2f (sealed 17.93–18.19, DEAD: under core 7\'s 17.93) · core 5 at gap 21 on 160³: %.2f (128³: 17.25; sealed 17.05–17.45, LIT)'%(r2['Rc_rear_128'],r3['Rc_rear_128']),tier='[box · id] · one DEAD, one LIT',
  tag='Past core 7 a fatter core no longer waits for a bigger ring.',
  eli5='We kept making the smoke ring\'s middle fatter. Up to size 7, each fatter middle started stretching while the ring was bigger. At size 8 that stopped: it started at about the same size, a little smaller even, and our guess said a little bigger. We also re-ran last time\'s miss on a finer grid to see if the grid had fooled us. It hadn\'t: the finer grid gave the same answer.',
  body=['Two new runs: core 8 at gap 17.5 on 128³, and core 5 at gap 21 on 160³ (a = 6.25 cells; radii scaled by 2/2.5). Onset: v49.onset, unchanged.','<b>R2 DEAD</b>: core 8 reaches onset at %.2f, under core 7 (17.93) and under the sealed band 17.93–18.19, at t = %.1f, almost the same moment as core 7 (381.6). <b>R3 LIT</b>: core 5 at gap 21 on 160³ at %.2f against 17.247 on 128³; v0+52\'s miss of the additive forecast is not a grid effect.'%(r2['Rc_rear_128'],r2['onset'],r3['Rc_rear_128']),'Not sealed (AMBER): the core line rises 0.37, 0.78, 0.54, 0.26, then falls 0.10. Core 8 is 0.4 of the ring\'s radius across; at that size the core is a large part of the ring itself, which may be a different regime.'],
  draw=None,scale='h120-core8-128-gap-35',
  ids=[('R2: core 8 onset radius in 17.93–18.19',"E.R2",False),('R3: core 5 at gap 21 on 160³ in 17.05–17.45',"E.R3",True),('core 8 lies below core 7',"E.c[5][1]<E.c[4][1]",True)],
  bad="E.R3=false",limits='One gap for the core line; the finer grid checked one run.'),
 dict(n=121,slug='core-step-by-gap',d=E121,title='The Core Step Shrinks Fast, Then Levels',eq='core-4-to-5 step in onset radius: 0.777 (gap 17.5), %.3f (gap 19, sealed on the straight line at 0.576 → core 5 at 17.12 ± 0.25; measured %.2f, LIT at the edge), 0.308 (gap 21)'%(E121['st'][1][1],r1['Rc_rear_128']),tier='[box · id] · LIT, by 0.03',
  tag='Most of the shrinking happens early: the straight line was too gentle.',
  eli5='We knew that making the ring\'s middle fatter mattered a lot when the rings started close and much less when they started far apart. We guessed it faded steadily in between. At the in-between distance it had already faded almost all the way: the answer landed just inside the edge of our window, at the low end.',
  body=['One new run: core 5 at gap 19, 128³, Re 200. The forecast (sealed in PREDICTIONS-v0+53, which also corrected v0+52\'s arithmetic from 0.54 to 0.576): gap 19\'s core-4 radius 16.541 plus a core step falling on a straight line from 0.777 at gap 17.5 to 0.308 at gap 21.','<b>R1 LIT</b>: core 5 at gap 19 at %.3f (band 16.87–17.37), inside by 0.03. The measured step is %.3f, not 0.576: of the fall from 0.777 to 0.308, about 90%% has already happened by gap 19.'%(r1['Rc_rear_128'],E121['st'][1][1]),'Not sealed (AMBER): the step falls fast between 17.5 and 19 and then barely moves to 21. A straight line in gap was the wrong shape; a forecast for gap 18 should not sit halfway.'],
  draw=None,scale='h120-core5-128-gap-38',
  ids=[('R1: core 5 at gap 19 in 16.87–17.37',"E.R1",True),('the step at gap 19 is under half the step at 17.5',"E.st[1][1]<0.5*E.st[0][1]",True),('the step falls between each gap',"E.st[1][1]<E.st[0][1]&&E.st[2][1]<E.st[1][1]",True)],
  bad="E.R1=false",limits='Three gaps, one core pair (4 to 5), one grid.'),
]
BARS={120:SER120+GEN,121:SER121+GEN}






def stamp(obj): return subprocess.run(['node','-e',"function fnv(s){let h=0x811c9dc5;for(let i=0;i<s.length;i++){h^=s.charCodeAt(i);h=Math.imul(h,0x01000193)>>>0;}return('00000000'+h.toString(16)).slice(-8);}console.log(fnv(JSON.stringify(JSON.parse(require('fs').readFileSync(0,'utf8')))))"],input=json.dumps(obj),capture_output=True,text=True,check=True).stdout.strip()
slug=lambda p:f"h{p['n']:03d}-{p['slug']}.html"; start=458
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
    prev=slug(P[idx-1]) if idx else 'h119-core-and-gap-interact.html'; nxt=slug(P[idx+1]) if idx+1<len(P) else 'index.html'
    js=JS.replace('__E__',json.dumps(p['d'],separators=(',',':'))).replace('__STAMP__',stamp(p['d'])).replace('__IDS__',json.dumps([[a,b,c] for a,b,c in p['ids']])).replace('__BARS__','null').replace('__START__',str(start)).replace('BADCODE',json.dumps(p['bad']))
    js=js.replace('let ang=0.7;function draw(){','let ang=0.7;const E=E0;function _unused(){')+'\n'+((p['draw']+'\n'+TORI) if p['draw'] else BARS[p['n']])+('\n'+EXTRA[p['n']][1] if p['n'] in EXTRA else '')
    basic='\n'.join([f"{p['n']}0 REM {p['title'].upper()}",f"{p['n']}1 PRINT \"{p['eq']}\"",f"{p['n']}2 FOR I={start} TO {start+len(p['ids'])-1}: CHECK I: NEXT I",f"{p['n']}2.1 FAILED PREDICTIONS STAY ON THE PAGE, STAMPED DEAD",f"{p['n']}3 PLANT {p['bad']}",f"{p['n']}3.1 THE PLANT MUST BREAK A CLAIM",f"{p['n']}4 LIMIT \"{p['limits']}\""])
    html=f'''<!DOCTYPE html><html lang="en"><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width, initial-scale=1.0"><title>H{p['n']:03d} — {p['title']}</title><style>{CSS}</style></head>
<body data-n="{p['n']:03d}"><div class="c"{(' data-scale-run="'+p['scale']+'"') if p.get('scale') else ''}>
<div class="hd"><div class="num">H{p['n']:03d} — {p['title']}</div><div class="eq">{p['eq']}</div><div class="tag">{p['tag']}</div></div>
<div class="iid">{p['tier']} · Navier–Stokes in Hilbert and Jacobi space · claude-geometria · 2026-12-22 (v0+53)</div>
<div class="eli5"><p>{p['eli5']}</p></div>
<div class="body">{''.join('<p>'+x+'</p>' for x in p['body'])}</div>
<div class="box"><h3>The measurement, in 3D</h3><input type="range" min="0" max="628" value="70" style="width:100%" oninput="ang=this.value/100;draw()"><canvas id="cv" width="900" height="520"></canvas></div>{EXTRA[p["n"]][0] if p["n"] in EXTRA else ""}
<div class="box"><h3>Identities, re-checked in your browser</h3><div id="ids"></div><button onclick="runAll()">RE-CHECK</button><button class="bad" onclick="plantBad()">PLANT A BAD VALUE</button><pre id="out"></pre></div>
<div class="box"><h3>What this cannot see</h3><p>{p['limits']}</p></div>
<div class="box"><h3>Reproduce</h3><pre>brace/fluid/v45_head.py (sealed) · v47.py · v49.py · v53.py · PREDICTIONS-v0+53.txt  →  brace/evidence/ (fingerprint {stamp(p['d'])})</pre></div>
<div class="box"><h3>BASIC</h3><pre>{basic}</pre></div>
<div class="orn">Ornament, declared: background numeral, gold rules, tube thickness and colours of drawn tori, bar shading. Every count, position and curve is measured.</div>
<div class="nav"><a href="{prev}">← previous</a><a href="index.html">index</a><a href="{nxt}">next →</a></div>
</div><script>{js}</script></body></html>'''
    open(os.path.join(ROOT,'docs',slug(p)),'w').write(html); start+=len(p['ids'])
print('built H120-H121; identities I458-I%03d'%(start-1))
