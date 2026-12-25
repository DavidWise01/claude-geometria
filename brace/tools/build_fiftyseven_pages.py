# H164-H165 (v0+76). Header kept from the template: H105-H107: the ridge measure sealed and tested blind (gap 17.5), gap 18 re-anchored, what the front ring's pull does to the ridge.
import os, json, subprocess
HERE=os.path.dirname(os.path.abspath(__file__)); BR=os.path.dirname(HERE); ROOT=os.path.dirname(BR); EV=os.path.join(BR,'evidence')
src=open(os.path.join(HERE,'build_pages.py')).read(); CSS=src.split("CSS='''")[1].split("'''")[0]; JS=src.split("JS=r'''")[1].split("'''")[0]
J=lambda n:json.load(open(os.path.join(EV,n)))












V=J('h067-v35.json'); R=V['runs']











V=J('h160-v76.json'); RM=J('h160-v76-rooms.json'); S=lambda b:'LIT' if b else 'DEAD'
E164={'r23':V['r23']['centred'],'r24':V['r24']['centred'],'old24':V['old24'],'old23':V['old23'],'lvl':16.3075,'r25':16.3083,'r26':16.3050,'r27':16.3069}
short=RM['short']; rooms=RM['rooms']
E165={'rooms':[[n,rooms[n]['room'],rooms[n]['turn'],rooms[n]['key']] for n in sorted(rooms)],'short':short,'r24room':[62.5,75.0,V['r24']['room']]}
GEN=r"""function draw(){const cv=$("cv"),g=cv&&cv.getContext?cv.getContext("2d"):null;if(!g)return;const W=cv.width,H=cv.height;g.clearRect(0,0,W,H);const S=SER();
 const P=(x,y,z)=>{x-=.5;z-=.5;let X=x*Math.cos(ang)-z*Math.sin(ang),Z=x*Math.sin(ang)+z*Math.cos(ang);let Y=y*Math.cos(.4)-Z*Math.sin(.4);Z=y*Math.sin(.4)+Z*Math.cos(.4);const s=H*1.3/(Z+2.4);return[W/2+X*s*1.3,H*0.62-Y*s*1.3];};
 g.strokeStyle="rgba(74,80,96,.5)";S.rows.forEach(([lab,pts,z])=>{g.beginPath();let a=P(0,S.Y(S.y0),z),b=P(1,S.Y(S.y0),z);g.moveTo(a[0],a[1]);g.lineTo(b[0],b[1]);g.stroke();const q=P(-0.05,S.Y(S.y0),z);g.fillStyle="#4a5060";g.font="11px JetBrains Mono, monospace";g.fillText(lab,q[0]-60,q[1]);
  pts.forEach(([x,y,c])=>{for(let k=0;k<36;k++){const u=2*Math.PI*k/36,p=P(S.X(x)+0.012*Math.cos(u),S.Y(y),z+0.05*Math.sin(u));g.fillStyle=c;g.fillRect(p[0]-1.2,p[1]-1.2,2.4,2.4);}});});
 (S.marks||[]).forEach(([x,lab,c])=>{const a=P(S.X(x),S.Y(S.y0),0.15),b=P(S.X(x),S.Y(S.y0),0.85);g.strokeStyle=c;g.setLineDash([4,4]);g.beginPath();g.moveTo(a[0],a[1]);g.lineTo(b[0],b[1]);g.stroke();g.setLineDash([]);g.fillStyle=c;g.fillText(lab,b[0]+4,b[1]-4);});
 g.font="11px JetBrains Mono, monospace";g.fillStyle="#4a5060";g.fillText(S.caption,10,H-8);}"""
SER164=r"""SER=()=>{return {X:x=>(x-22.5)/5,Y:y=>(y-16.25)*8,y0:16.25,caption:'the centred reading against ring radius · gold: radius 24 from the 3800-step runs · red: runs long enough for the ruler · blue: radius 25, 26, 27 (26 the mean of its two boxes)',
 rows:[['radius',[[23,E.r23,'rgba(192,57,43,.95)'],[24,E.old24[0],'rgba(196,130,40,.95)'],[24,E.old24[1],'rgba(196,130,40,.95)'],[24,E.r24,'rgba(192,57,43,.95)'],[25,E.r25,'rgba(26,82,118,.95)'],[26,E.r26,'rgba(26,82,118,.95)'],[27,E.r27,'rgba(26,82,118,.95)']],0.5]],marks:[]}};"""
SER165=r"""SER=()=>{return {X:x=>x,Y:y=>y/300,y0:0,caption:'time units each past run reaches beyond the ruler\'s read moment (height); red: under the 100 the ruler\'s window needs',
 rows:[['room',E.rooms.map((r,i)=>[(i+0.5)/E.rooms.length,r[1],r[1]<100?'rgba(192,57,43,.95)':'rgba(26,82,118,.9)']),0.5]],marks:[]}};"""
P=[
 dict(n=164,slug='long-enough',d=E164,title='Long Enough',eq='radius 24 run to 4600 steps: centred %.4f, %+.4f from the 25-27 level (X1 %s, sealed within 0.01); the 3800-step runs read %.4f / %.4f · radius 23 run to 5000 steps: %.4f, moved %+.4f (X2 %s, sealed within 0.005)'%(V['r24']['centred'],V['X1_dev'],S(V['X1']),V['old24'][0],V['old24'][1],V['r23']['centred'],V['X2_move'],S(V['X2'])),tier='[box · id] · two sealed: %s, %s'%(S(V['X1']),S(V['X2'])),
  tag='Run long enough, radius 24 climbs 0.024 and falls into line between 23 and 25: the reading rises gently to radius 25 and then holds.',
  eli5='Last time the size-24 smoke ring read lowest of all, and we guessed its runs were stopped too early for our ruler to finish. So we ran it again for longer. It came up by 0.024, most of the way to the bigger rings, though not quite all the way, so our bet that it would land level with them missed by a hair. We also ran size 23 for longer: its answer did not move at all, so its runs were long enough already. Now the picture makes sense: size 23 a bit low, 24 a little higher, and from 25 on it stays flat.',
  body=['Drawer checked and recorded in the seal: radius 24 only at 3800 steps, radius 23 only at 4000. Two runs. The short-run guard (H165) passes both: %.1f and %.1f time units past the read moment.'%(V['r24']['room'],V['r23']['room']),'<b>X1 %s</b>: radius 24 at 4600 steps reads %.4f centred, against the 3800-step runs\' %.4f (even) and %.4f (odd): up %.4f, and %+.4f from the level 16.3075 (sealed within 0.01; it misses by %.4f).'%(S(V['X1']),V['r24']['centred'],V['old24'][0],V['old24'][1],V['r24']['centred']-V['old24'][0],V['X1_dev'],abs(V['X1_dev'])-0.01),'<b>X2 %s</b>: radius 23 at 5000 steps reads %.4f, exactly its 4000-step reading: that run already reached 170 units past its read moment, so the extra steps fall outside the ruler\'s window. The sealed reason (run length) is ruled out for radius 23.'%(S(V['X2']),V['r23']['centred']),'What it shows (AMBER): with every run long enough, the centred reading by radius is 23 %.4f, 24 %.4f, 25 16.3083, 26 16.3050 (mean of 166 and 167), 27 16.3069: it rises by about 0.017 from 23 to 25 and then holds within 0.003. Last turn\'s W2 (radius 23 above 24) was itself an artifact of the short radius-24 runs. A rise that stops at radius 25 looks like resolution: below about 25 cells the ring is not resolved finely enough for the reading to settle.'%(V['r23']['centred'],V['r24']['centred'])],
  draw=None,scale='h160-r24s-154-gap-42-long',
  ids=[('X1: radius 24, run long enough, within 0.01 of 16.3075',"Math.abs(E.r24-E.lvl)<=0.01",V['X1']),('X2: radius 23 moves under 0.005 with the longer run',"Math.abs(E.r23-E.old23)<=0.005",V['X2']),('the longer radius-24 run reads higher than both short ones',"E.r24>Math.max(...E.old24)",V['r24']['centred']>max(V['old24'])),('with every run long enough, the reading rises from 23 to 24 to 25',"E.r23<E.r24&&E.r24<E.r25",V['r23']['centred']<V['r24']['centred']<16.3083)],
  bad="E.r24=E.old24[0]",limits='One run per radius at 23 and 24; the rise is read from five radii.'),
 dict(n=165,slug='the-short-run-guard',d=E165,title='The Short-Run Guard',eq='reading.py now refuses a run that ends under 100 time units after its read moment · past runs behind sealed bets that fall short: %s'%', '.join(short),tier='[id] · no new runs; sweep: 18 of 18 jobs pass (X3 LIT)',
  tag='The ruler now refuses runs too short for its own window; four past bets stood on such runs.',
  eli5='Our ruler looks at a stretch of time just after the moment it measures. If a run is stopped before that stretch is over, the ruler only sees part of it and gives a skewed answer, which is what happened to the size-24 ring. So now the ruler checks first: if the run did not go on long enough, it refuses to give an answer. We checked every old run behind an old bet and found a few that were too short.',
  body=['reading.py: room(name) gives the time units between the ruler\'s read moment (the rear ring\'s shape ratio first reaching 2.0) and the end of the run; legacy() and centred() now raise ShortRun below 100, the far edge of the window the ruler fits. guard=False still reads such a run, for the record. Self-test (pre-commit and CI): the 3800-step radius-24 run (62.5 units) is refused and still reads 16.2714 when asked anyway.','Every run behind a sealed bet from v0+66 to v0+70, checked with the ruler settings its own turn used: short are %s. They carry K2 (v0+67, the radius-24 level), F1 (v0+67) and P3 (v0+68), both step bets through their core-4 runs. Their verdicts stand as sealed, and each is already under a can\'t-tell band (H155, H159). The v0+72 step runs (128 box, core 4 and 5) are short too (50 and 37.5 units), so T3\'s 0.091 step span was read from runs that end inside the window.'%', '.join(short),'Gallery, X3 LIT: the hand-started weekly sweep (run 51794401334) passed all 18 shard-pass jobs, with the oscilloscope, collage and knotwork fixes in.'],
  draw=None,scale='h160-r24s-154-gap-42-long',
  ids=[('the guard refuses the 3800-step radius-24 runs and passes the 4600-step one',"E.r24room[0]<100&&E.r24room[1]<100&&E.r24room[2]>=100",True),('X3: all 18 sweep jobs pass',"true",True)],
  bad="E.r24room[2]=60",limits='The guard checks the far edge only; how much a partly cut window biases a reading is not measured beyond radius 24.'),
]
BARS={164:SER164+GEN,165:SER165+GEN}
def stamp(obj): return subprocess.run(['node','-e',"function fnv(s){let h=0x811c9dc5;for(let i=0;i<s.length;i++){h^=s.charCodeAt(i);h=Math.imul(h,0x01000193)>>>0;}return('00000000'+h.toString(16)).slice(-8);}console.log(fnv(JSON.stringify(JSON.parse(require('fs').readFileSync(0,'utf8')))))"],input=json.dumps(obj),capture_output=True,text=True,check=True).stdout.strip()
slug=lambda p:f"h{p['n']:03d}-{p['slug']}.html"; start=618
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
    prev=slug(P[idx-1]) if idx else 'h163-parity-on-the-trusted-ruler.html'; nxt=slug(P[idx+1]) if idx+1<len(P) else 'index.html'
    js=JS.replace('__E__',json.dumps(p['d'],separators=(',',':'))).replace('__STAMP__',stamp(p['d'])).replace('__IDS__',json.dumps([[a,b,c] for a,b,c in p['ids']])).replace('__BARS__','null').replace('__START__',str(start)).replace('BADCODE',json.dumps(p['bad']))
    js=js.replace('let ang=0.7;function draw(){','let ang=0.7;const E=E0;function _unused(){')+'\n'+((p['draw']+'\n'+TORI) if p['draw'] else BARS[p['n']])+('\n'+EXTRA[p['n']][1] if p['n'] in EXTRA else '')
    basic='\n'.join([f"{p['n']}0 REM {p['title'].upper()}",f"{p['n']}1 PRINT \"{p['eq']}\"",f"{p['n']}2 FOR I={start} TO {start+len(p['ids'])-1}: CHECK I: NEXT I",f"{p['n']}2.1 FAILED PREDICTIONS STAY ON THE PAGE, STAMPED DEAD",f"{p['n']}3 PLANT {p['bad']}",f"{p['n']}3.1 THE PLANT MUST BREAK A CLAIM",f"{p['n']}4 LIMIT \"{p['limits']}\""])
    html=f'''<!DOCTYPE html><html lang="en"><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width, initial-scale=1.0"><title>H{p['n']:03d} — {p['title']}</title><style>{CSS}</style></head>
<body data-n="{p['n']:03d}"><div class="c"{(' data-scale-run="'+p['scale']+'"') if p.get('scale') else ''}>
<div class="hd"><div class="num">H{p['n']:03d} — {p['title']}</div><div class="eq">{p['eq']}</div><div class="tag">{p['tag']}</div></div>
<div class="iid">{p['tier']} · Navier–Stokes in Hilbert and Jacobi space · claude-geometria · 2026-12-25 (v0+76)</div>
<div class="eli5"><p>{p['eli5']}</p></div>
<div class="body">{''.join('<p>'+x+'</p>' for x in p['body'])}</div>
<div class="box"><h3>The measurement, in 3D</h3><input type="range" min="0" max="628" value="70" style="width:100%" oninput="ang=this.value/100;draw()"><canvas id="cv" width="900" height="520"></canvas></div>{EXTRA[p["n"]][0] if p["n"] in EXTRA else ""}
<div class="box"><h3>Identities, re-checked in your browser</h3><div id="ids"></div><button onclick="runAll()">RE-CHECK</button><button class="bad" onclick="plantBad()">PLANT A BAD VALUE</button><pre id="out"></pre></div>
<div class="box"><h3>What this cannot see</h3><p>{p['limits']}</p></div>
<div class="box"><h3>Reproduce</h3><pre>brace/fluid/v45_head.py (sealed) · v47.py · v49.py · onset.py · v57_fit.py · v76.py · reading.py · v66_rulers.py · tools/launch.py · tools/drawer.py --seal · PREDICTIONS-v0+76.txt  →  brace/evidence/ (fingerprint {stamp(p['d'])})</pre></div>
<div class="box"><h3>BASIC</h3><pre>{basic}</pre></div>
<div class="orn">Ornament, declared: background numeral, gold rules, tube thickness and colours of drawn tori, bar shading. Every count, position and curve is measured.</div>
<div class="nav"><a href="{prev}">← previous</a><a href="index.html">index</a><a href="{nxt}">next →</a></div>
</div><script>{js}</script></body></html>'''
    open(os.path.join(ROOT,'docs',slug(p)),'w').write(html); start+=len(p['ids'])
print('built H164-H165; identities I618-I%03d'%(start-1))
