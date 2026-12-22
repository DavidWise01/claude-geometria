# H105-H107: the ridge measure sealed and tested blind (gap 17.5), gap 18 re-anchored, what the front ring's pull does to the ridge.
import os, json, subprocess
HERE=os.path.dirname(os.path.abspath(__file__)); BR=os.path.dirname(HERE); ROOT=os.path.dirname(BR); EV=os.path.join(BR,'evidence')
src=open(os.path.join(HERE,'build_pages.py')).read(); CSS=src.split("CSS='''")[1].split("'''")[0]; JS=src.split("JS=r'''")[1].split("'''")[0]
J=lambda n:json.load(open(os.path.join(EV,n)))












V=J('h067-v35.json'); R=V['runs']











V=J('h122-v54.json'); s1,s2,s3=V['S1'],V['S2'],V['S3']
st18=round(s1['Rc_rear_128']-16.435,3)
E122={'st':[[17.5,0.777],[18,st18],[19,0.357],[21,0.308]],'S1':s1['lit'],'S1b':V['S1b'],'r':s1['Rc_rear_128']}
E123={'r8':s2['Rc_rear_128'],'r7':17.926,'S2':s2['lit'],'S2b':V['S2b'],'r24':s3['Rc_rear_128'],'S3':s3['lit'],'on24':s3['onset']}
GEN=r"""function draw(){const cv=$("cv"),g=cv&&cv.getContext?cv.getContext("2d"):null;if(!g)return;const W=cv.width,H=cv.height;g.clearRect(0,0,W,H);const S=SER();
 const P=(x,y,z)=>{x-=.5;z-=.5;let X=x*Math.cos(ang)-z*Math.sin(ang),Z=x*Math.sin(ang)+z*Math.cos(ang);let Y=y*Math.cos(.4)-Z*Math.sin(.4);Z=y*Math.sin(.4)+Z*Math.cos(.4);const s=H*1.3/(Z+2.4);return[W/2+X*s*1.3,H*0.62-Y*s*1.3];};
 g.strokeStyle="rgba(74,80,96,.5)";S.rows.forEach(([lab,pts,z])=>{g.beginPath();let a=P(0,S.Y(S.y0),z),b=P(1,S.Y(S.y0),z);g.moveTo(a[0],a[1]);g.lineTo(b[0],b[1]);g.stroke();const q=P(-0.05,S.Y(S.y0),z);g.fillStyle="#4a5060";g.font="11px JetBrains Mono, monospace";g.fillText(lab,q[0]-60,q[1]);
  pts.forEach(([x,y,c])=>{for(let k=0;k<36;k++){const u=2*Math.PI*k/36,p=P(S.X(x)+0.012*Math.cos(u),S.Y(y),z+0.05*Math.sin(u));g.fillStyle=c;g.fillRect(p[0]-1.2,p[1]-1.2,2.4,2.4);}});});
 (S.marks||[]).forEach(([x,lab,c])=>{const a=P(S.X(x),S.Y(S.y0),0.15),b=P(S.X(x),S.Y(S.y0),0.85);g.strokeStyle=c;g.setLineDash([4,4]);g.beginPath();g.moveTo(a[0],a[1]);g.lineTo(b[0],b[1]);g.stroke();g.setLineDash([]);g.fillStyle=c;g.fillText(lab,b[0]+4,b[1]-4);});
 g.font="11px JetBrains Mono, monospace";g.fillStyle="#4a5060";g.fillText(S.caption,10,H-8);}"""
SER122=r"""SER=()=>{return {X:x=>(x-16.5)/5.5,Y:y=>y*0.9,y0:0,caption:'the core-4-to-5 step in onset radius against gap · gold: measured before · red: gap 18, sealed between the 19 and 17.5 steps, came in above both',
 rows:[['step',E.st.map(q=>[q[0],q[1],q[0]===18?'rgba(192,57,43,.95)':'rgba(196,130,40,.95)']),0.5]],marks:[]}};"""
SER123=r"""SER=()=>{return {X:x=>x,Y:y=>(y-15)*0.25,y0:15,caption:'rear radius at onset · gold: core 7 and core 8 on 128³ · blue: core 8 on 160³ · red: ring radius 24 (core 4), with 0.82 × 24 = 19.68 marked',
 rows:[['core 7/8',[[0.25,E.r7,'rgba(196,130,40,.95)'],[0.4,17.83,'rgba(196,130,40,.95)'],[0.55,E.r8,'rgba(26,82,118,.95)']],0.35],['R = 24',[[0.75,E.r24,'rgba(192,57,43,.95)'],[0.85,19.68,'rgba(120,120,120,.8)']],0.65]],marks:[]}};"""
P=[
 dict(n=122,slug='step-cliff',d=E122,title='The Core Step Holds to 18, Then Falls',eq='core-4-to-5 step in onset radius · gap 17.5: 0.777 · gap 18: %.3f (sealed 0.357–0.777, DEAD; core 5 at %.2f against 16.79–17.21) · gap 19: 0.357 · gap 21: 0.308'%(st18,s1['Rc_rear_128']),tier='[box · id] · two sealed, both DEAD',
  tag='It doesn\'t fade; it holds, then drops.',
  eli5='We knew a fatter smoke-ring middle mattered a lot when the rings started 17½ apart and much less at 19. We guessed that at 18 it would be somewhere in between, probably closer to the small value. It was neither: at 18 it mattered just as much as at 17½, a hair more. So all of the drop happens between 18 and 19, like stepping off a cliff.',
  body=['One new run: core 5 at gap 18, 128³, Re 200. Core 4 at gap 18 was already on file (h106, from t = 0): onset radius 16.435. The seal put the core-5 radius between 16.435 + 0.357 and 16.435 + 0.777, and (S1b) in the lower half, under 17.00.','<b>S1 DEAD</b>: core 5 at %.3f, just above 17.21; the step is %.3f, a hair above the gap-17.5 step. <b>S1b DEAD</b>: not in the lower half. The onset came at t = %.1f.'%(s1['Rc_rear_128'],st18,s1['onset']),'What it shows (AMBER): the step is 0.777, %.3f, 0.357, 0.308 at gaps 17.5, 18, 19, 21. Nearly the whole drop lies between 18 and 19. A smooth curve through 17.5 and 19 cannot carry this; there is a change of regime between gaps 18 and 19, the same stretch where the basin detector first failed (v0+44, gap 19).'%st18],
  draw=None,scale='h122-core5-128-gap-36',
  ids=[('S1: the gap-18 step between the 19 and 17.5 steps',"E.S1",False),('S1b: in the lower half',"E.S1b",False),('the drop from 18 to 19 is larger than the other two changes together',"(E.st[1][1]-E.st[2][1])>(Math.abs(E.st[1][1]-E.st[0][1])+Math.abs(E.st[3][1]-E.st[2][1]))",True)],
  bad="E.st[2][1]=0.78",limits='One core pair (4 to 5); gaps 17.5, 18, 19, 21 only, so where between 18 and 19 is not known.'),
 dict(n=123,slug='core8-fine-and-r24',d=E123,title='Core 8 Turns on a Finer Grid; a Bigger Ring Shrinks More',eq='core 8 on 160³: %.2f (128³: 17.83; sealed 17.63–18.03 and under core 7, both LIT) · ring radius 24, core 4: %.2f (sealed 0.82 × 24 = 19.7 ± 0.96, LIT at the low edge)'%(s2['Rc_rear_128'],s3['Rc_rear_128']),tier='[box · id] · three sealed, all LIT',
  tag='The turnover is real; the radius rule only half-scales.',
  eli5='We checked the fattest middle on a finer grid: it again started stretching a little below size 7, so the turnover is real. Then we made the whole ring bigger, 24 squares across instead of 20, and guessed the stretch would start once it had shrunk to the same share of its size as before. It started a bit later than that, when it had shrunk more, so our guess landed just inside the bottom of our window.',
  body=['Two new runs: core 8 at gap 17.5 on 160³ (a = 10 cells), and a ring of radius 24 (core 4, gap 35 cells, 128³). Onset: v49.onset, unchanged.','<b>S2 LIT</b>: core 8 on 160³ at %.3f (128³: 17.830). <b>S2b LIT</b>: under core 7 (17.926): the turnover holds on the finer grid. <b>S3 LIT</b>: radius 24 reaches onset at %.2f, at t = %.1f, inside 18.74–20.66 by 0.09.'%(s2['Rc_rear_128'],s3['Rc_rear_128'],s3['onset']),'Not sealed (AMBER): the radius-24 ring shrank %.2f cells before onset, against 3.65 for radius 20: 1.42 times as much for a ring 1.2 times as big, and its onset ratio is %.3f, not 0.82. The gap was kept at 35 cells, so gap over radius fell from 1.75 to 1.46; core over radius also fell. This run changes three ratios at once and cannot say which one moved the onset.'%(24-s3['Rc_rear_128'],s3['Rc_rear_128']/24)],
  draw=None,scale='h123-r24-128-gap-35',
  ids=[('S2: core 8 on 160³ in 17.63–18.03',"E.S2",True),('S2b: under core 7',"E.S2b",True),('S3: radius 24 in 18.74–20.66',"E.S3",True),('the radius-24 ring shrank more than 1.2× the radius-20 ring',"(24-E.r24)>1.2*3.65",True)],
  bad="E.S2b=false",limits='One finer-grid check; one larger ring, with gap and core not rescaled.'),
]
BARS={122:SER122+GEN,123:SER123+GEN}







def stamp(obj): return subprocess.run(['node','-e',"function fnv(s){let h=0x811c9dc5;for(let i=0;i<s.length;i++){h^=s.charCodeAt(i);h=Math.imul(h,0x01000193)>>>0;}return('00000000'+h.toString(16)).slice(-8);}console.log(fnv(JSON.stringify(JSON.parse(require('fs').readFileSync(0,'utf8')))))"],input=json.dumps(obj),capture_output=True,text=True,check=True).stdout.strip()
slug=lambda p:f"h{p['n']:03d}-{p['slug']}.html"; start=464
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
    prev=slug(P[idx-1]) if idx else 'h121-core-step-by-gap.html'; nxt=slug(P[idx+1]) if idx+1<len(P) else 'index.html'
    js=JS.replace('__E__',json.dumps(p['d'],separators=(',',':'))).replace('__STAMP__',stamp(p['d'])).replace('__IDS__',json.dumps([[a,b,c] for a,b,c in p['ids']])).replace('__BARS__','null').replace('__START__',str(start)).replace('BADCODE',json.dumps(p['bad']))
    js=js.replace('let ang=0.7;function draw(){','let ang=0.7;const E=E0;function _unused(){')+'\n'+((p['draw']+'\n'+TORI) if p['draw'] else BARS[p['n']])+('\n'+EXTRA[p['n']][1] if p['n'] in EXTRA else '')
    basic='\n'.join([f"{p['n']}0 REM {p['title'].upper()}",f"{p['n']}1 PRINT \"{p['eq']}\"",f"{p['n']}2 FOR I={start} TO {start+len(p['ids'])-1}: CHECK I: NEXT I",f"{p['n']}2.1 FAILED PREDICTIONS STAY ON THE PAGE, STAMPED DEAD",f"{p['n']}3 PLANT {p['bad']}",f"{p['n']}3.1 THE PLANT MUST BREAK A CLAIM",f"{p['n']}4 LIMIT \"{p['limits']}\""])
    html=f'''<!DOCTYPE html><html lang="en"><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width, initial-scale=1.0"><title>H{p['n']:03d} — {p['title']}</title><style>{CSS}</style></head>
<body data-n="{p['n']:03d}"><div class="c"{(' data-scale-run="'+p['scale']+'"') if p.get('scale') else ''}>
<div class="hd"><div class="num">H{p['n']:03d} — {p['title']}</div><div class="eq">{p['eq']}</div><div class="tag">{p['tag']}</div></div>
<div class="iid">{p['tier']} · Navier–Stokes in Hilbert and Jacobi space · claude-geometria · 2026-12-22 (v0+54)</div>
<div class="eli5"><p>{p['eli5']}</p></div>
<div class="body">{''.join('<p>'+x+'</p>' for x in p['body'])}</div>
<div class="box"><h3>The measurement, in 3D</h3><input type="range" min="0" max="628" value="70" style="width:100%" oninput="ang=this.value/100;draw()"><canvas id="cv" width="900" height="520"></canvas></div>{EXTRA[p["n"]][0] if p["n"] in EXTRA else ""}
<div class="box"><h3>Identities, re-checked in your browser</h3><div id="ids"></div><button onclick="runAll()">RE-CHECK</button><button class="bad" onclick="plantBad()">PLANT A BAD VALUE</button><pre id="out"></pre></div>
<div class="box"><h3>What this cannot see</h3><p>{p['limits']}</p></div>
<div class="box"><h3>Reproduce</h3><pre>brace/fluid/v45_head.py (sealed) · v47.py · v49.py · v54.py · PREDICTIONS-v0+54.txt  →  brace/evidence/ (fingerprint {stamp(p['d'])})</pre></div>
<div class="box"><h3>BASIC</h3><pre>{basic}</pre></div>
<div class="orn">Ornament, declared: background numeral, gold rules, tube thickness and colours of drawn tori, bar shading. Every count, position and curve is measured.</div>
<div class="nav"><a href="{prev}">← previous</a><a href="index.html">index</a><a href="{nxt}">next →</a></div>
</div><script>{js}</script></body></html>'''
    open(os.path.join(ROOT,'docs',slug(p)),'w').write(html); start+=len(p['ids'])
print('built H122-H123; identities I464-I%03d'%(start-1))
