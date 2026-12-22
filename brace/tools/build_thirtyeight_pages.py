# H128-H129 (v0+57). Header kept from the template: H105-H107: the ridge measure sealed and tested blind (gap 17.5), gap 18 re-anchored, what the front ring's pull does to the ridge.
import os, json, subprocess
HERE=os.path.dirname(os.path.abspath(__file__)); BR=os.path.dirname(HERE); ROOT=os.path.dirname(BR); EV=os.path.join(BR,'evidence')
src=open(os.path.join(HERE,'build_pages.py')).read(); CSS=src.split("CSS='''")[1].split("'''")[0]; JS=src.split("JS=r'''")[1].split("'''")[0]
J=lambda n:json.load(open(os.path.join(EV,n)))












V=J('h067-v35.json'); R=V['runs']











V=J('h129-v57.json'); CV=J('h129-curve.json'); TP=J('h129-tip.json')
SH=[0,0.12,0.25,0.37,0.5]; KS=['s0','s12','s25','s37','s50']
E128={'sh':SH,'first':[V[k]['first_row']['Rc_rear'] for k in KS],'fit':[V[k]['fit']['Rc_rear_128'] for k in KS],'V1':V['V1'],'V2':V['V2'],'V3':V['V3']['lit'],'W1':V['W1'],'W2':V['W2'],
      'g18':[V['g18_0']['step'],V['g18']['step']],'g19':[V['g19_0']['step'],V['g19']['step']],'f18':[V['g18_0']['fit']['Rc_rear_128'],V['g18']['fit']['Rc_rear_128']],'f19':[V['g19_0']['fit']['Rc_rear_128'],V['g19']['fit']['Rc_rear_128']]}
GS=['17.5','18','18.25','18.5','19','21']
E129={'g':[float(g) for g in GS],'first':[CV[g]['first_row'] for g in GS],'fit':[CV[g]['fit'] for g in GS],'c5':[CV[g]['c5_fit'] for g in GS],'c4':[CV[g]['c4_fit'] for g in GS],
      'slope4':[TP[k]['slope_per_100t'] for k in ('g18 c4','g18.5 c4','g18.5 c4 shift','g18.25 c4')],'slope5':[TP[k]['slope_per_100t'] for k in ('g18 c5 high','g18.5 c5 low','g18.5 c5 high (shift .37)','g18.25 c5','g19 c5','g21 c5')]}
GEN=r"""function draw(){const cv=$("cv"),g=cv&&cv.getContext?cv.getContext("2d"):null;if(!g)return;const W=cv.width,H=cv.height;g.clearRect(0,0,W,H);const S=SER();
 const P=(x,y,z)=>{x-=.5;z-=.5;let X=x*Math.cos(ang)-z*Math.sin(ang),Z=x*Math.sin(ang)+z*Math.cos(ang);let Y=y*Math.cos(.4)-Z*Math.sin(.4);Z=y*Math.sin(.4)+Z*Math.cos(.4);const s=H*1.3/(Z+2.4);return[W/2+X*s*1.3,H*0.62-Y*s*1.3];};
 g.strokeStyle="rgba(74,80,96,.5)";S.rows.forEach(([lab,pts,z])=>{g.beginPath();let a=P(0,S.Y(S.y0),z),b=P(1,S.Y(S.y0),z);g.moveTo(a[0],a[1]);g.lineTo(b[0],b[1]);g.stroke();const q=P(-0.05,S.Y(S.y0),z);g.fillStyle="#4a5060";g.font="11px JetBrains Mono, monospace";g.fillText(lab,q[0]-60,q[1]);
  pts.forEach(([x,y,c])=>{for(let k=0;k<36;k++){const u=2*Math.PI*k/36,p=P(S.X(x)+0.012*Math.cos(u),S.Y(y),z+0.05*Math.sin(u));g.fillStyle=c;g.fillRect(p[0]-1.2,p[1]-1.2,2.4,2.4);}});});
 (S.marks||[]).forEach(([x,lab,c])=>{const a=P(S.X(x),S.Y(S.y0),0.15),b=P(S.X(x),S.Y(S.y0),0.85);g.strokeStyle=c;g.setLineDash([4,4]);g.beginPath();g.moveTo(a[0],a[1]);g.lineTo(b[0],b[1]);g.stroke();g.setLineDash([]);g.fillStyle=c;g.fillText(lab,b[0]+4,b[1]-4);});
 g.font="11px JetBrains Mono, monospace";g.fillStyle="#4a5060";g.fillText(S.caption,10,H-8);}"""
SER128=r"""SER=()=>{return {X:x=>x/0.5*0.9+0.05,Y:y=>(y-16.6)*1.4,y0:16.6,caption:'core 5 rear radius at onset, gap 18.5, against how far both rings were moved · red: first row to reach 2 (v49) · gold: the fitted ruler (v57_fit)',
 rows:[['first row',E.sh.map((s,i)=>[s,E.first[i],'rgba(192,57,43,.95)']),0.35],['fitted',E.sh.map((s,i)=>[s,E.fit[i],'rgba(196,130,40,.95)']),0.65]],marks:[]}};"""
SER129=r"""SER=()=>{return {X:x=>(x-16.5)/5.5,Y:y=>y*0.9,y0:0,caption:'the core-4-to-5 step against gap · red: first-row ruler (as published H110–H126) · gold: fitted ruler, same runs',
 rows:[['first row',E.g.map((g,i)=>[g,E.first[i],'rgba(192,57,43,.95)']),0.35],['fitted',E.g.map((g,i)=>[g,E.fit[i],'rgba(196,130,40,.95)']),0.65]],marks:[]}};"""
P=[
 dict(n=128,slug='the-ruler-forked',d=E128,title='The Fork Was in the Ruler',eq='core 5, gap 18.5, rings moved 0, 0.12, 0.25, 0.37, 0.5 cells · first-row onset radius %s (spread %.2f) · fitted %s (spread %.3f) · gap 18 moved: first-row step %.2f → %.3f (V1 DEAD) · gap 19: %.3f → %.3f (V2 LIT)'%('/'.join('%.2f'%v for v in E128['first']),max(E128['first'])-min(E128['first']),'/'.join('%.3f'%v for v in E128['fit']),max(E128['fit'])-min(E128['fit']),*E128['g18'],*E128['g19']),tier='[box · id] · five sealed: V2, W1, W2 LIT; V1, V3 DEAD',
  tag='The river was steady. The ruler jumped.',
  eli5='We moved the smoke rings by tiny amounts and measured again. With our old ruler ("the first moment a number touches 2") the answer jumped around: low, low, low, high, in between. With a ruler that draws a line through the wobbly points first, all five answers came out almost the same. So the fork, and the cliff before it, were wobbles in how we measured, not in the smoke rings.',
  body=['Five new core-5 runs at 128³, Re 200: gap 18 and gap 19 with both rings moved 0.37 cells; gap 18.5 with moves of 0.12, 0.25, 0.5. Steps use the unshifted core-4 onset at each gap (core 4 moved 0.016 under the 0.37 shift).','Sealed before the runs (first-row ruler, v49): <b>V1 DEAD</b>, gap 18 moved flips from high (0.790) to low (%.3f). <b>V2 LIT</b>, gap 19 stays low (%.3f). <b>V3 DEAD</b>: over moves 0, 0.12, 0.25, 0.37, 0.5 the step reads 0.296, 0.296, 0.282, 0.760, 0.494: not one switch, and 0.494 sits between the two "branches" of H126. There are no two branches either.'%(E128['g18'][1],E128['g19'][1]),'Sealed after the fork was seen, before any v0+57 run output was read (fitted ruler, v57_fit.py, sha256 in the seal): <b>W1 LIT</b>, every new gap-18.5 fitted radius in 16.93–17.09 (%s). <b>W2 LIT</b>, gap 18 and 19 moved stay within 0.1 of unmoved (%.3f vs %.3f; %.3f vs %.3f).'%(', '.join('%.3f'%v for v in E128['fit'][1:3]+[E128['fit'][4]]),E128['f18'][1],E128['f18'][0],E128['f19'][1],E128['f19'][0]),'Recommendation 3 (no runs): the moved and unmoved gap-18.5 runs track each other row by row (rear radius within 0.07 to t = 600). The rear ring\'s σz/σr climbs to 2 slowly and jitters about ±0.03 between stored rows; for core 5 it climbs 0.11–0.27 per 100 time units, for core 4 0.30–0.35. A jitter decides which row is first over 2, and with the rear ring shrinking about 0.8 cells per 100, that moves the onset radius by up to half a cell. Nothing tips a branch, because there is no branch.'],
  draw=None,scale='h130-core5-128-gap-37-s50',
  ids=[('V1: gap 18 moved stays high (first-row)',"E.V1",False),('V2: gap 19 moved stays low (first-row)',"E.V2",True),('V3: one switch from 0 to 0.5 (first-row)',"E.V3",False),('W1: fitted gap-18.5 radii in 16.93–17.09',"E.W1",True),('W2: fitted gap 18 and 19 within 0.1 when moved',"E.W2",True),('the fitted spread is under a fifth of the first-row spread',"(Math.max(...E.fit)-Math.min(...E.fit))<0.2*(Math.max(...E.first)-Math.min(...E.first))",True)],
  bad="E.fit[3]=17.25",limits='Five lattice positions at one gap, two at gaps 18 and 19. The fitted ruler was chosen after the fork was seen; W1 and W2 are its first sealed tests.'),
 dict(n=129,slug='step-curve-refitted',d=E129,title='The Step Curve, Re-measured: No Cliff',eq='core-4-to-5 step by the fitted ruler · gaps 17.5, 18, 18.25, 18.5, 19, 21: %s · by the first-row ruler: %s'%(', '.join('%.3f'%v for v in E129['fit']),', '.join('%.3f'%v for v in E129['first'])),tier='[box · id] · unsealed re-measure (AMBER)',
  tag='The step fades; it never fell.',
  eli5='We went back over all the old smoke-ring runs with the better ruler. The fat-middle effect now shrinks a little at a time as the rings start further apart, no cliff anywhere. The fat-middle ring starts stretching at almost the same size every time; it is the thin-middle ring that changes.',
  body=['No new runs: the same core-4 and core-5 runs at 128³, Re 200, that H110, H119–H126 used, each scored by both rulers with the same pass times.','Fitted step: %s. Neighbouring changes are all under 0.17; the first-row ruler\'s largest is %.2f (18 to 18.25).'%(', '.join('%.3f'%v for v in E129['fit']),max(abs(E129['first'][i+1]-E129['first'][i]) for i in range(5))),'What it shows (AMBER): core 5\'s fitted onset radius stays within 16.98–17.11 from gap 17.5 to 19, and 17.28 at 21; core 4\'s rises from 16.34 to 16.92. The step shrinks because core 4 waits longer, not because core 5 changes. Retracted readings, kept on their pages (append-only): H122\'s "holds to 18, then falls", H124\'s "cliff between 18 and 18.5", H126\'s "two answers". Their sealed stamps stand as scored by the first-row ruler; the physics read from them does not.'],
  draw=None,scale='h124-core5-128-gap-37',
  ids=[('no neighbouring fitted change over 0.2',"E.fit.slice(1).every((v,i)=>Math.abs(v-E.fit[i])<0.2)",True),('the first-row ruler has a neighbouring change over 0.4',"E.first.slice(1).some((v,i)=>Math.abs(v-E.first[i])>0.4)",True),('fitted core 5 stays in a 0.15 band from 17.5 to 19',"Math.max(...E.c5.slice(0,5))-Math.min(...E.c5.slice(0,5))<0.15",True),('core 5 climbs through 2 more slowly than core 4 in every run measured',"Math.max(...E.slope5)<Math.min(...E.slope4)",True)],
  bad="E.fit[2]=0.2",limits='A re-measure of runs on file with a ruler chosen after the fork; only W1 and W2 (H128) test it sealed. Core 8 and the radius-24 results (H120, H123, H125, H127) still use the first-row ruler.'),
]
BARS={128:SER128+GEN,129:SER129+GEN}







def stamp(obj): return subprocess.run(['node','-e',"function fnv(s){let h=0x811c9dc5;for(let i=0;i<s.length;i++){h^=s.charCodeAt(i);h=Math.imul(h,0x01000193)>>>0;}return('00000000'+h.toString(16)).slice(-8);}console.log(fnv(JSON.stringify(JSON.parse(require('fs').readFileSync(0,'utf8')))))"],input=json.dumps(obj),capture_output=True,text=True,check=True).stdout.strip()
slug=lambda p:f"h{p['n']:03d}-{p['slug']}.html"; start=486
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
    prev=slug(P[idx-1]) if idx else 'h127-scaled-ring-fine.html'; nxt=slug(P[idx+1]) if idx+1<len(P) else 'index.html'
    js=JS.replace('__E__',json.dumps(p['d'],separators=(',',':'))).replace('__STAMP__',stamp(p['d'])).replace('__IDS__',json.dumps([[a,b,c] for a,b,c in p['ids']])).replace('__BARS__','null').replace('__START__',str(start)).replace('BADCODE',json.dumps(p['bad']))
    js=js.replace('let ang=0.7;function draw(){','let ang=0.7;const E=E0;function _unused(){')+'\n'+((p['draw']+'\n'+TORI) if p['draw'] else BARS[p['n']])+('\n'+EXTRA[p['n']][1] if p['n'] in EXTRA else '')
    basic='\n'.join([f"{p['n']}0 REM {p['title'].upper()}",f"{p['n']}1 PRINT \"{p['eq']}\"",f"{p['n']}2 FOR I={start} TO {start+len(p['ids'])-1}: CHECK I: NEXT I",f"{p['n']}2.1 FAILED PREDICTIONS STAY ON THE PAGE, STAMPED DEAD",f"{p['n']}3 PLANT {p['bad']}",f"{p['n']}3.1 THE PLANT MUST BREAK A CLAIM",f"{p['n']}4 LIMIT \"{p['limits']}\""])
    html=f'''<!DOCTYPE html><html lang="en"><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width, initial-scale=1.0"><title>H{p['n']:03d} — {p['title']}</title><style>{CSS}</style></head>
<body data-n="{p['n']:03d}"><div class="c"{(' data-scale-run="'+p['scale']+'"') if p.get('scale') else ''}>
<div class="hd"><div class="num">H{p['n']:03d} — {p['title']}</div><div class="eq">{p['eq']}</div><div class="tag">{p['tag']}</div></div>
<div class="iid">{p['tier']} · Navier–Stokes in Hilbert and Jacobi space · claude-geometria · 2026-12-22 (v0+57)</div>
<div class="eli5"><p>{p['eli5']}</p></div>
<div class="body">{''.join('<p>'+x+'</p>' for x in p['body'])}</div>
<div class="box"><h3>The measurement, in 3D</h3><input type="range" min="0" max="628" value="70" style="width:100%" oninput="ang=this.value/100;draw()"><canvas id="cv" width="900" height="520"></canvas></div>{EXTRA[p["n"]][0] if p["n"] in EXTRA else ""}
<div class="box"><h3>Identities, re-checked in your browser</h3><div id="ids"></div><button onclick="runAll()">RE-CHECK</button><button class="bad" onclick="plantBad()">PLANT A BAD VALUE</button><pre id="out"></pre></div>
<div class="box"><h3>What this cannot see</h3><p>{p['limits']}</p></div>
<div class="box"><h3>Reproduce</h3><pre>brace/fluid/v45_head.py (sealed) · v47.py · v49.py · v57.py · v57_fit.py · v57_curve.py · v57_tip.py · PREDICTIONS-v0+57.txt  →  brace/evidence/ (fingerprint {stamp(p['d'])})</pre></div>
<div class="box"><h3>BASIC</h3><pre>{basic}</pre></div>
<div class="orn">Ornament, declared: background numeral, gold rules, tube thickness and colours of drawn tori, bar shading. Every count, position and curve is measured.</div>
<div class="nav"><a href="{prev}">← previous</a><a href="index.html">index</a><a href="{nxt}">next →</a></div>
</div><script>{js}</script></body></html>'''
    open(os.path.join(ROOT,'docs',slug(p)),'w').write(html); start+=len(p['ids'])
print('built H128-H129; identities I486-I%03d'%(start-1))
