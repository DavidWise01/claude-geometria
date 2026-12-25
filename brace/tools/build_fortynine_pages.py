# H148-H149 (v0+68). Header kept from the template: H105-H107: the ridge measure sealed and tested blind (gap 17.5), gap 18 re-anchored, what the front ring's pull does to the ridge.
import os, json, subprocess
HERE=os.path.dirname(os.path.abspath(__file__)); BR=os.path.dirname(HERE); ROOT=os.path.dirname(BR); EV=os.path.join(BR,'evidence')
src=open(os.path.join(HERE,'build_pages.py')).read(); CSS=src.split("CSS='''")[1].split("'''")[0]; JS=src.split("JS=r'''")[1].split("'''")[0]
J=lambda n:json.load(open(os.path.join(EV,n)))












V=J('h067-v35.json'); R=V['runs']











V=J('h149-v68.json')
E148={'pairs':[[24.5,157,16.279,158,V['e158']['fit']],[25,160,16.385,161,V['o161']['fit']]],'nyq':[16.385,V['nyq']['fit']],'w2':[V['e158']['w2'],V['o161']['w2'],V['nyq']['w2']]}
E149={'c4':[16.378,V['c4']['fit']],'c5':[16.990,V['c5']['fit']],'s128':0.527}
GEN=r"""function draw(){const cv=$("cv"),g=cv&&cv.getContext?cv.getContext("2d"):null;if(!g)return;const W=cv.width,H=cv.height;g.clearRect(0,0,W,H);const S=SER();
 const P=(x,y,z)=>{x-=.5;z-=.5;let X=x*Math.cos(ang)-z*Math.sin(ang),Z=x*Math.sin(ang)+z*Math.cos(ang);let Y=y*Math.cos(.4)-Z*Math.sin(.4);Z=y*Math.sin(.4)+Z*Math.cos(.4);const s=H*1.3/(Z+2.4);return[W/2+X*s*1.3,H*0.62-Y*s*1.3];};
 g.strokeStyle="rgba(74,80,96,.5)";S.rows.forEach(([lab,pts,z])=>{g.beginPath();let a=P(0,S.Y(S.y0),z),b=P(1,S.Y(S.y0),z);g.moveTo(a[0],a[1]);g.lineTo(b[0],b[1]);g.stroke();const q=P(-0.05,S.Y(S.y0),z);g.fillStyle="#4a5060";g.font="11px JetBrains Mono, monospace";g.fillText(lab,q[0]-60,q[1]);
  pts.forEach(([x,y,c])=>{for(let k=0;k<36;k++){const u=2*Math.PI*k/36,p=P(S.X(x)+0.012*Math.cos(u),S.Y(y),z+0.05*Math.sin(u));g.fillStyle=c;g.fillRect(p[0]-1.2,p[1]-1.2,2.4,2.4);}});});
 (S.marks||[]).forEach(([x,lab,c])=>{const a=P(S.X(x),S.Y(S.y0),0.15),b=P(S.X(x),S.Y(S.y0),0.85);g.strokeStyle=c;g.setLineDash([4,4]);g.beginPath();g.moveTo(a[0],a[1]);g.lineTo(b[0],b[1]);g.stroke();g.setLineDash([]);g.fillStyle=c;g.fillText(lab,b[0]+4,b[1]-4);});
 g.font="11px JetBrains Mono, monospace";g.fillStyle="#4a5060";g.fillText(S.caption,10,H-8);}"""
SER148=r"""SER=()=>{return {X:x=>(x-155.5)/7,Y:y=>(y-16.2)*2.5,y0:16.2,caption:'wide-box onset against box size · gold: even box · blue: odd · pairs at the same radius: 24.5 (157 / 158) and 25 (160 / 161)',
 rows:[['radius 24.5',[[157,E.pairs[0][2],'rgba(26,82,118,.95)'],[158,E.pairs[0][4],'rgba(196,130,40,.95)']],0.35],['radius 25',[[160,E.pairs[1][2],'rgba(196,130,40,.95)'],[161,E.pairs[1][4],'rgba(26,82,118,.95)']],0.65]],marks:[]}};"""
SER149=r"""SER=()=>{return {X:x=>x,Y:y=>y*1.2,y0:0,caption:'gap-18.5 step · gold: 128 box · blue: 154 box · red: 154 box, rings moved a quarter cell',
 rows:[['step',[[0.25,E.s128,'rgba(196,130,40,.95)'],[0.5,E.c5[0]-E.c4[0],'rgba(26,82,118,.95)'],[0.75,E.c5[1]-E.c4[1],'rgba(192,57,43,.95)']],0.5]],marks:[]}};"""
P=[
 dict(n=148,slug='parity-is-the-switch',d=E148,title='Swap the Parity, Swap the Level',eq='radius 24.5: odd 157 %.3f, even 158 %.3f (P1a LIT) · radius 25: even 160 %.3f, odd 161 %.3f (P1b LIT) · even 160 with the Nyquist derivative zeroed %.3f (P2 DEAD)'%(E148['pairs'][0][2],E148['pairs'][0][4],E148['pairs'][1][2],E148['pairs'][1][4],E148['nyq'][1]),tier='[box · id] · three sealed: two LIT, one DEAD',
  tag='Same ring, same resolution, one cell more or less: the level flips. The Nyquist mode is not why.',
  eli5='We had a guess: smoke rings in boxes with an even number of squares across come out high, odd ones low. So we tested it head-on. We took a ring drawn at one size and put it in an even box and an odd box that differ by just one square. Even came out high, odd low, both times, both ways round. So it really is even-versus-odd. Then we tried our best guess at why, a funny edge case in how the computer does its sums on even grids, and turned it off. Nothing changed at all. So the even-odd switch is real, and we still don\'t know what flips it.',
  body=['Drawer checked and recorded in the seal: empty for 158 and 161; 160 matched h109, h140 and h147 (all high). Three runs through the memory guard: the parity pair at nearly the same resolution, and the even 160 box rerun with NYQ0=1 (a new option, default off: the first derivative at the Nyquist wavenumber zeroed in the velocity setup and in the analyser, the Laplacian unchanged).','<b>P1a LIT</b>: radius 24.5 reads %.3f in the even 158 box against %.3f in the odd 157. <b>P1b LIT</b>: radius 25 reads %.3f in the odd 161 box against %.3f in the even 160. The no-cut ruler agrees: %.3f even, %.3f odd.'%(E148['pairs'][0][4],E148['pairs'][0][2],E148['pairs'][1][4],E148['pairs'][1][2],E148['w2'][0],E148['w2'][1]),'<b>P2 DEAD</b>: with the Nyquist derivative zeroed the even 160 box reads %.3f, unchanged to the thousandth (no-cut %.3f). On a smooth ring the option changes the starting velocity by about 1e-17, and the reading not at all.'%(E148['nyq'][1],E148['w2'][2]),'What it shows (AMBER): box parity sets a 0.11 shift in the onset radius at every resolution tested (24 to 26 cells a radius). Remaining candidates: on an even box the ring\'s axis passes through a lattice node, on an odd box between nodes, and the analyser\'s centre the other way round. A half-cell shift of the ring\'s axis in an even box would separate the two.'],
  draw=None,scale='h150-r24.5-158-gap-42.875',
  ids=[('P1a: radius 24.5 in the even 158 box within 0.03 of 16.385',"Math.abs(E.pairs[0][4]-16.385)<=0.03",True),('P1b: radius 25 in the odd 161 box within 0.03 of 16.276',"Math.abs(E.pairs[1][4]-16.276)<=0.03",True),('P2: the Nyquist-zeroed even box drops to the odd level',"Math.abs(E.nyq[1]-16.276)<=0.03",False),('each pair differs by 0.08+ in the parity direction',"E.pairs[0][4]-E.pairs[0][2]>=0.08&&E.pairs[1][2]-E.pairs[1][4]>=0.08",True)],
  bad="E.pairs[1][4]=16.38",limits='Two pairs at two resolutions; one mechanism (Nyquist) excluded, none confirmed.'),
 dict(n=149,slug='the-fork-holds-still',d=E149,title='The Fork, Nudged: the Box Effect Stands',eq='gap 18.5, 154 box, rings moved 0.25 cell: core 4 %.3f (unmoved 16.378), core 5 %.3f (16.990), step %.3f vs 0.612 (P3 LIT, sealed within 0.03)'%(E149['c4'][1],E149['c5'][1],E149['c5'][1]-E149['c4'][1]),tier='[box · id] · one sealed, LIT',
  tag='The wider box moved the step at the fork, and a nudge does not undo it.',
  eli5='Last time, at the touchy spot where our curve splits, a bigger room changed the gap between the thin and fat rings. We wondered if the touchy spot just changes whenever you breathe on it. So we nudged both rings a tiny bit in the bigger room and measured again. The gap stayed where the bigger room had put it, 0.63 against 0.61. So it was the room, not touchiness.',
  body=['Drawer checked and recorded in the seal: matched h148 (the unshifted pair). Two runs: radius 20, core 4 and core 5, gap 18.5, 154 box, Z_SHIFT 0.25, through the memory guard.','<b>P3 LIT</b>: core 4 reads %.3f (moved %.3f by the nudge), core 5 %.3f (%.3f); step %.3f against 0.612.'%(E149['c4'][1],E149['c4'][1]-E149['c4'][0],E149['c5'][1],E149['c5'][1]-E149['c5'][0],E149['c5'][1]-E149['c4'][1]),'What it shows (AMBER): at the fork the wider box moves the step from 0.527 to 0.61-0.63, and a quarter-cell nudge moves it 0.016. The box effect there is real, unlike at gaps 18, 19 and 21. Both boxes (128, 154) are even, so this is not the parity switch.'],
  draw=None,scale='h151-core4-154-gap-37-s25',
  ids=[('P3: the nudged step within 0.03 of 0.612',"Math.abs((E.c5[1]-E.c4[1])-0.612)<=0.03",True),('the nudge moves each core under 0.03',"Math.abs(E.c4[1]-E.c4[0])<0.03&&Math.abs(E.c5[1]-E.c5[0])<0.03",True),('the box effect (vs 0.527) is over 4x the nudge',"Math.abs((E.c5[1]-E.c4[1])-E.s128)>4*Math.abs((E.c5[1]-E.c4[1])-(E.c5[0]-E.c4[0]))",True)],
  bad="E.c5[1]=16.89",limits='One nudge at the fork. Why the fork alone feels the box is not tested.'),
]
BARS={148:SER148+GEN,149:SER149+GEN}







def stamp(obj): return subprocess.run(['node','-e',"function fnv(s){let h=0x811c9dc5;for(let i=0;i<s.length;i++){h^=s.charCodeAt(i);h=Math.imul(h,0x01000193)>>>0;}return('00000000'+h.toString(16)).slice(-8);}console.log(fnv(JSON.stringify(JSON.parse(require('fs').readFileSync(0,'utf8')))))"],input=json.dumps(obj),capture_output=True,text=True,check=True).stdout.strip()
slug=lambda p:f"h{p['n']:03d}-{p['slug']}.html"; start=564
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
    prev=slug(P[idx-1]) if idx else 'h147-the-fork-moves.html'; nxt=slug(P[idx+1]) if idx+1<len(P) else 'index.html'
    js=JS.replace('__E__',json.dumps(p['d'],separators=(',',':'))).replace('__STAMP__',stamp(p['d'])).replace('__IDS__',json.dumps([[a,b,c] for a,b,c in p['ids']])).replace('__BARS__','null').replace('__START__',str(start)).replace('BADCODE',json.dumps(p['bad']))
    js=js.replace('let ang=0.7;function draw(){','let ang=0.7;const E=E0;function _unused(){')+'\n'+((p['draw']+'\n'+TORI) if p['draw'] else BARS[p['n']])+('\n'+EXTRA[p['n']][1] if p['n'] in EXTRA else '')
    basic='\n'.join([f"{p['n']}0 REM {p['title'].upper()}",f"{p['n']}1 PRINT \"{p['eq']}\"",f"{p['n']}2 FOR I={start} TO {start+len(p['ids'])-1}: CHECK I: NEXT I",f"{p['n']}2.1 FAILED PREDICTIONS STAY ON THE PAGE, STAMPED DEAD",f"{p['n']}3 PLANT {p['bad']}",f"{p['n']}3.1 THE PLANT MUST BREAK A CLAIM",f"{p['n']}4 LIMIT \"{p['limits']}\""])
    html=f'''<!DOCTYPE html><html lang="en"><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width, initial-scale=1.0"><title>H{p['n']:03d} — {p['title']}</title><style>{CSS}</style></head>
<body data-n="{p['n']:03d}"><div class="c"{(' data-scale-run="'+p['scale']+'"') if p.get('scale') else ''}>
<div class="hd"><div class="num">H{p['n']:03d} — {p['title']}</div><div class="eq">{p['eq']}</div><div class="tag">{p['tag']}</div></div>
<div class="iid">{p['tier']} · Navier–Stokes in Hilbert and Jacobi space · claude-geometria · 2026-12-24 (v0+68)</div>
<div class="eli5"><p>{p['eli5']}</p></div>
<div class="body">{''.join('<p>'+x+'</p>' for x in p['body'])}</div>
<div class="box"><h3>The measurement, in 3D</h3><input type="range" min="0" max="628" value="70" style="width:100%" oninput="ang=this.value/100;draw()"><canvas id="cv" width="900" height="520"></canvas></div>{EXTRA[p["n"]][0] if p["n"] in EXTRA else ""}
<div class="box"><h3>Identities, re-checked in your browser</h3><div id="ids"></div><button onclick="runAll()">RE-CHECK</button><button class="bad" onclick="plantBad()">PLANT A BAD VALUE</button><pre id="out"></pre></div>
<div class="box"><h3>What this cannot see</h3><p>{p['limits']}</p></div>
<div class="box"><h3>Reproduce</h3><pre>brace/fluid/v45_head.py (sealed) · v47.py · v49.py · onset.py · v57_fit.py · v68.py · v66_rulers.py · tools/launch.py · tools/drawer.py --seal · PREDICTIONS-v0+68.txt  →  brace/evidence/ (fingerprint {stamp(p['d'])})</pre></div>
<div class="box"><h3>BASIC</h3><pre>{basic}</pre></div>
<div class="orn">Ornament, declared: background numeral, gold rules, tube thickness and colours of drawn tori, bar shading. Every count, position and curve is measured.</div>
<div class="nav"><a href="{prev}">← previous</a><a href="index.html">index</a><a href="{nxt}">next →</a></div>
</div><script>{js}</script></body></html>'''
    import sys; sys.path.insert(0,HERE); import bandnote; html=html.replace('<div class="nav">',bandnote.note(p['n'])+'<div class="nav">',1)   # v0+72: appended band note (declared in docs/APPENDED.txt)
    open(os.path.join(ROOT,'docs',slug(p)),'w').write(html); start+=len(p['ids'])
print('built H148-H149; identities I564-I%03d'%(start-1))
