# H124-H125 (v0+55). Header kept from the template: H105-H107: the ridge measure sealed and tested blind (gap 17.5), gap 18 re-anchored, what the front ring's pull does to the ridge.
import os, json, subprocess
HERE=os.path.dirname(os.path.abspath(__file__)); BR=os.path.dirname(HERE); ROOT=os.path.dirname(BR); EV=os.path.join(BR,'evidence')
src=open(os.path.join(HERE,'build_pages.py')).read(); CSS=src.split("CSS='''")[1].split("'''")[0]; JS=src.split("JS=r'''")[1].split("'''")[0]
J=lambda n:json.load(open(os.path.join(EV,n)))












V=J('h067-v35.json'); R=V['runs']











V=J('h124-v55.json'); c4,c5,t3,t1=V['c4'],V['c5'],V['T3'],V['T1']
E124={'st':[[17.5,0.777],[18,0.79],[18.5,t1['step']],[19,0.357],[21,0.308]],'T1':t1['lit'],'c4':c4['Rc_rear'],'c5':c5['Rc_rear'],'ridge':[[17.5,28],[18,29],[19,31],[20,35],[21,38]],
      'dt':[[18,631.0-534.86],[18.5,round(c4['onset']-c5['onset'],2)],[19,711.2-646.01],[21,859.5-799.52]]}
E125={'r':t3['Rc_rear'],'T3':t3['lit'],'on':t3['onset'],'r20':16.35,'on20':598.8}
GEN=r"""function draw(){const cv=$("cv"),g=cv&&cv.getContext?cv.getContext("2d"):null;if(!g)return;const W=cv.width,H=cv.height;g.clearRect(0,0,W,H);const S=SER();
 const P=(x,y,z)=>{x-=.5;z-=.5;let X=x*Math.cos(ang)-z*Math.sin(ang),Z=x*Math.sin(ang)+z*Math.cos(ang);let Y=y*Math.cos(.4)-Z*Math.sin(.4);Z=y*Math.sin(.4)+Z*Math.cos(.4);const s=H*1.3/(Z+2.4);return[W/2+X*s*1.3,H*0.62-Y*s*1.3];};
 g.strokeStyle="rgba(74,80,96,.5)";S.rows.forEach(([lab,pts,z])=>{g.beginPath();let a=P(0,S.Y(S.y0),z),b=P(1,S.Y(S.y0),z);g.moveTo(a[0],a[1]);g.lineTo(b[0],b[1]);g.stroke();const q=P(-0.05,S.Y(S.y0),z);g.fillStyle="#4a5060";g.font="11px JetBrains Mono, monospace";g.fillText(lab,q[0]-60,q[1]);
  pts.forEach(([x,y,c])=>{for(let k=0;k<36;k++){const u=2*Math.PI*k/36,p=P(S.X(x)+0.012*Math.cos(u),S.Y(y),z+0.05*Math.sin(u));g.fillStyle=c;g.fillRect(p[0]-1.2,p[1]-1.2,2.4,2.4);}});});
 (S.marks||[]).forEach(([x,lab,c])=>{const a=P(S.X(x),S.Y(S.y0),0.15),b=P(S.X(x),S.Y(S.y0),0.85);g.strokeStyle=c;g.setLineDash([4,4]);g.beginPath();g.moveTo(a[0],a[1]);g.lineTo(b[0],b[1]);g.stroke();g.setLineDash([]);g.fillStyle=c;g.fillText(lab,b[0]+4,b[1]-4);});
 g.font="11px JetBrains Mono, monospace";g.fillStyle="#4a5060";g.fillText(S.caption,10,H-8);}"""
SER124=r"""SER=()=>{return {X:x=>(x-16.5)/5.5,Y:y=>y*0.9,y0:0,caption:'the core-4-to-5 step in onset radius against gap · gold: measured before · red: gap 18.5, sealed on the gap-18 side (over 0.574), came in on the gap-19 side',
 rows:[['step',E.st.map(q=>[q[0],q[1],q[0]===18.5?'rgba(192,57,43,.95)':'rgba(196,130,40,.95)']),0.4],['ridge/40',E.ridge.map(q=>[q[0],q[1]/40,'rgba(26,82,118,.9)']),0.7]],marks:[[18.25,'cliff 18–18.5','rgba(192,57,43,.7)']]}};"""
SER125=r"""SER=()=>{return {X:x=>x,Y:y=>(y-15)*0.25,y0:15,caption:'rear radius at onset · gold: radius 20 (core 4, gap 35) · grey: the same shape scaled by 1.2 · red: radius 24 with gap 42 and core 4.8',
 rows:[['R=20',[[0.3,E.r20,'rgba(196,130,40,.95)']],0.35],['R=24',[[0.55,E.r20*1.2,'rgba(120,120,120,.8)'],[0.7,E.r,'rgba(192,57,43,.95)']],0.65]],marks:[]}};"""
P=[
 dict(n=124,slug='cliff-located',d=E124,title='The Cliff Is Between Gap 18 and 18.5',eq='core-4-to-5 step · gap 18: 0.790 · gap 18.5: %.3f (core 4 %.3f, core 5 %.3f; sealed over 0.574, DEAD) · gap 19: 0.357 · ridge length at the pass: 28, 29, 31, 35, 38 cells at gaps 17.5–21'%(t1['step'],c4['Rc_rear'],c5['Rc_rear']),tier='[box · id] · one sealed, DEAD',
  tag='Half a cell of gap is enough to lose the step.',
  eli5='Last time we found the fat-middle effect falls off a cliff somewhere between 18 and 19 squares apart. This time we stood at 18½ and guessed we would still be on the high side. We were already at the bottom. So the cliff is between 18 and 18½. We also checked whether the ridge inside the back ring jumps at the same place. It does not: it grows a little at a time.',
  body=['Two new runs: core 4 and core 5 at gap 18.5 (37 cells), 128³, Re 200. Onset: v49.onset, unchanged; rear ring chosen at half a pass of 1297.','<b>T1 DEAD</b>: core 4 at %.3f, core 5 at %.3f; the step is %.3f, under the 0.574 midpoint and even under the gap-19 step (0.357). Both cores reached onset sooner than their gap-19 runs, core 5 first (t = %.1f against %.1f).'%(c4['Rc_rear'],c5['Rc_rear'],t1['step'],c5['onset'],c4['onset']),'Recommendation 2, checked before sealing, no run: the locked ridge measure looks only inside half the front ring\'s radius plus 4 cells, so before onset it cannot see the rear core at all. At the pass, the rear ridge is 28, 29, 31, 35, 38 cells long at gaps 17.5, 18, 19, 20, 21: smooth, no jump between 18 and 19. Nothing on file ties the core-step cliff to the change that broke the detector (AMBER: one measure, five gaps).','Not sealed (AMBER): core 5 leads core 4 to onset by 96, 46, 65, 60 time units at gaps 18, 18.5, 19, 21. The lead is largest on the high side of the cliff.'],
  draw=None,scale='h124-core5-128-gap-37',
  ids=[('T1: the gap-18.5 step behaves like gap 18 (over 0.574)',"E.T1",False),('the step at 18.5 is under half the step at 18',"E.st[2][1]<0.5*E.st[1][1]",True),('the ridge at the pass grows smoothly: no rise between neighbours larger than 4 cells',"E.ridge.every((q,i)=>!i||q[1]-E.ridge[i-1][1]<=4)",True),('core 5 reaches onset first at every gap',"E.dt.every(q=>q[1]>0)",True)],
  bad="E.st[2][1]=0.79",limits='One core pair; the cliff is bracketed to half a gap cell, not located inside it. Single runs, no repeats: the 18.5 step being under the 19 step may be noise.'),
 dict(n=125,slug='scaled-ring',d=E125,title='Scale the Whole Ring, and the Onset Scales With It',eq='radius 24 with gap 42 and core 4.8 (the radius-20 shape × 1.2): onset radius %.3f (sealed 19.7 ± 0.5, LIT) · radius 20 × 1.2 = %.2f · onset time %.1f against 598.8 × 1.44 = 862.3'%(t3['Rc_rear'],16.35*1.2,t3['onset']),tier='[box · id] · one sealed, LIT',
  tag='Same shape, same story, bigger.',
  eli5='Last time we made the ring bigger but kept its middle and its spacing the same, so the shape changed and we could not tell what did what. This time we blew the whole picture up by the same amount, like a photocopy at 120%. The stretch started where the bigger copy predicted, and the time it took grew by the square of the size, the way spreading-out should.',
  body=['One new run: ring radius 24, core 4.8, gap 42 cells, 128³, Re 200: the radius-20 (core 4, gap 35) shape scaled by 1.2 with the circulation unchanged.','<b>T3 LIT</b>: onset radius %.3f, inside 19.2–20.2. The radius-20 shape gives 16.35; scaled by 1.2 that is %.2f, %.2f below this run.'%(t3['Rc_rear'],16.35*1.2,t3['Rc_rear']-16.35*1.2),'Not sealed (AMBER): onset came at t = %.1f; the radius-20 onset was at 598.8, and 598.8 × 1.2² = 862.3. With the circulation fixed, a ring 1.2 times bigger is slower by 1.2² in time, and the onset kept to that within %.1f%%. Last turn\'s unscaled radius-24 run (gap 35, core 4) shrank 5.17 cells; this one shrank %.2f, close to 1.2 × 3.65 = 4.38.'%(t3['onset'],abs(t3['onset']/862.3-1)*100,24-t3['Rc_rear'])],
  draw=None,scale='h125-r24s-128-gap-42',
  ids=[('T3: radius 24 scaled in 19.2–20.2',"E.T3",True),('the onset radius is within 0.5 of radius-20 × 1.2',"Math.abs(E.r-E.r20*1.2)<0.5",True),('onset time within 2% of radius-20 time × 1.44',"Math.abs(E.on/(E.on20*1.44)-1)<0.02",True)],
  bad="E.r=18.83",limits='One scale factor (1.2) at one grid (128³): the bigger ring has fewer cells across its core relative to the grid it lives in, which this run does not separate.'),
]
BARS={124:SER124+GEN,125:SER125+GEN}







def stamp(obj): return subprocess.run(['node','-e',"function fnv(s){let h=0x811c9dc5;for(let i=0;i<s.length;i++){h^=s.charCodeAt(i);h=Math.imul(h,0x01000193)>>>0;}return('00000000'+h.toString(16)).slice(-8);}console.log(fnv(JSON.stringify(JSON.parse(require('fs').readFileSync(0,'utf8')))))"],input=json.dumps(obj),capture_output=True,text=True,check=True).stdout.strip()
slug=lambda p:f"h{p['n']:03d}-{p['slug']}.html"; start=471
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
    prev=slug(P[idx-1]) if idx else 'h123-core8-fine-and-r24.html'; nxt=slug(P[idx+1]) if idx+1<len(P) else 'index.html'
    js=JS.replace('__E__',json.dumps(p['d'],separators=(',',':'))).replace('__STAMP__',stamp(p['d'])).replace('__IDS__',json.dumps([[a,b,c] for a,b,c in p['ids']])).replace('__BARS__','null').replace('__START__',str(start)).replace('BADCODE',json.dumps(p['bad']))
    js=js.replace('let ang=0.7;function draw(){','let ang=0.7;const E=E0;function _unused(){')+'\n'+((p['draw']+'\n'+TORI) if p['draw'] else BARS[p['n']])+('\n'+EXTRA[p['n']][1] if p['n'] in EXTRA else '')
    basic='\n'.join([f"{p['n']}0 REM {p['title'].upper()}",f"{p['n']}1 PRINT \"{p['eq']}\"",f"{p['n']}2 FOR I={start} TO {start+len(p['ids'])-1}: CHECK I: NEXT I",f"{p['n']}2.1 FAILED PREDICTIONS STAY ON THE PAGE, STAMPED DEAD",f"{p['n']}3 PLANT {p['bad']}",f"{p['n']}3.1 THE PLANT MUST BREAK A CLAIM",f"{p['n']}4 LIMIT \"{p['limits']}\""])
    html=f'''<!DOCTYPE html><html lang="en"><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width, initial-scale=1.0"><title>H{p['n']:03d} — {p['title']}</title><style>{CSS}</style></head>
<body data-n="{p['n']:03d}"><div class="c"{(' data-scale-run="'+p['scale']+'"') if p.get('scale') else ''}>
<div class="hd"><div class="num">H{p['n']:03d} — {p['title']}</div><div class="eq">{p['eq']}</div><div class="tag">{p['tag']}</div></div>
<div class="iid">{p['tier']} · Navier–Stokes in Hilbert and Jacobi space · claude-geometria · 2026-12-22 (v0+55)</div>
<div class="eli5"><p>{p['eli5']}</p></div>
<div class="body">{''.join('<p>'+x+'</p>' for x in p['body'])}</div>
<div class="box"><h3>The measurement, in 3D</h3><input type="range" min="0" max="628" value="70" style="width:100%" oninput="ang=this.value/100;draw()"><canvas id="cv" width="900" height="520"></canvas></div>{EXTRA[p["n"]][0] if p["n"] in EXTRA else ""}
<div class="box"><h3>Identities, re-checked in your browser</h3><div id="ids"></div><button onclick="runAll()">RE-CHECK</button><button class="bad" onclick="plantBad()">PLANT A BAD VALUE</button><pre id="out"></pre></div>
<div class="box"><h3>What this cannot see</h3><p>{p['limits']}</p></div>
<div class="box"><h3>Reproduce</h3><pre>brace/fluid/v45_head.py (sealed) · v47.py · v49.py · v55.py · PREDICTIONS-v0+55.txt  →  brace/evidence/ (fingerprint {stamp(p['d'])})</pre></div>
<div class="box"><h3>BASIC</h3><pre>{basic}</pre></div>
<div class="orn">Ornament, declared: background numeral, gold rules, tube thickness and colours of drawn tori, bar shading. Every count, position and curve is measured.</div>
<div class="nav"><a href="{prev}">← previous</a><a href="index.html">index</a><a href="{nxt}">next →</a></div>
</div><script>{js}</script></body></html>'''
    open(os.path.join(ROOT,'docs',slug(p)),'w').write(html); start+=len(p['ids'])
print('built H124-H125; identities I471-I%03d'%(start-1))
