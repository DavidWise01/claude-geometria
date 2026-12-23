# H140-H141 (v0+64). Header kept from the template: H105-H107: the ridge measure sealed and tested blind (gap 17.5), gap 18 re-anchored, what the front ring's pull does to the ridge.
import os, json, subprocess
HERE=os.path.dirname(os.path.abspath(__file__)); BR=os.path.dirname(HERE); ROOT=os.path.dirname(BR); EV=os.path.join(BR,'evidence')
src=open(os.path.join(HERE,'build_pages.py')).read(); CSS=src.split("CSS='''")[1].split("'''")[0]; JS=src.split("JS=r'''")[1].split("'''")[0]
J=lambda n:json.load(open(os.path.join(EV,n)))












V=J('h067-v35.json'); R=V['runs']











V=J('h140-v64.json')
E140={'wide':[V['w109']['fit'],V['w140']['fit']],'first_row':[V['w109']['first_row'],V['w140']['first_row']],'tight5':16.488,'push48':[0.201,0.209]}
E141={'c4':[16.392,16.304,16.271],'c5':[17.083,17.006,V['c5x']['fit']],'radii':[6.4,7.7,9.0]}
GEN=r"""function draw(){const cv=$("cv"),g=cv&&cv.getContext?cv.getContext("2d"):null;if(!g)return;const W=cv.width,H=cv.height;g.clearRect(0,0,W,H);const S=SER();
 const P=(x,y,z)=>{x-=.5;z-=.5;let X=x*Math.cos(ang)-z*Math.sin(ang),Z=x*Math.sin(ang)+z*Math.cos(ang);let Y=y*Math.cos(.4)-Z*Math.sin(.4);Z=y*Math.sin(.4)+Z*Math.cos(.4);const s=H*1.3/(Z+2.4);return[W/2+X*s*1.3,H*0.62-Y*s*1.3];};
 g.strokeStyle="rgba(74,80,96,.5)";S.rows.forEach(([lab,pts,z])=>{g.beginPath();let a=P(0,S.Y(S.y0),z),b=P(1,S.Y(S.y0),z);g.moveTo(a[0],a[1]);g.lineTo(b[0],b[1]);g.stroke();const q=P(-0.05,S.Y(S.y0),z);g.fillStyle="#4a5060";g.font="11px JetBrains Mono, monospace";g.fillText(lab,q[0]-60,q[1]);
  pts.forEach(([x,y,c])=>{for(let k=0;k<36;k++){const u=2*Math.PI*k/36,p=P(S.X(x)+0.012*Math.cos(u),S.Y(y),z+0.05*Math.sin(u));g.fillStyle=c;g.fillRect(p[0]-1.2,p[1]-1.2,2.4,2.4);}});});
 (S.marks||[]).forEach(([x,lab,c])=>{const a=P(S.X(x),S.Y(S.y0),0.15),b=P(S.X(x),S.Y(S.y0),0.85);g.strokeStyle=c;g.setLineDash([4,4]);g.beginPath();g.moveTo(a[0],a[1]);g.lineTo(b[0],b[1]);g.stroke();g.setLineDash([]);g.fillStyle=c;g.fillText(lab,b[0]+4,b[1]-4);});
 g.font="11px JetBrains Mono, monospace";g.fillStyle="#4a5060";g.fillText(S.caption,10,H-8);}"""
SER140=r"""SER=()=>{return {X:x=>x,Y:y=>(y-16.3)*3.0,y0:16.3,caption:'5-cell setup, fitted onset (radius-20 cells) · gold: the wide reference h109 · red: moved 0.25 cell (h140) · blue: the tight box h137',
 rows:[['wide 160³',[[0.3,E.wide[0],'rgba(196,130,40,.95)'],[0.6,E.wide[1],'rgba(192,57,43,.95)']],0.4],['tight 133',[[0.45,E.tight5,'rgba(26,82,118,.95)']],0.7]],marks:[]}};"""
SER141=r"""SER=()=>{return {X:x=>(x-6)/3.5,Y:y=>(y-16.2)*1.0,y0:16.2,caption:'gap 18, fitted onset against box width (radii) · blue: core 4 · gold: core 5 · the gap between them is the step',
 rows:[['core 4',E.radii.map((r,i)=>[r,E.c4[i],'rgba(26,82,118,.95)']),0.35],['core 5',E.radii.map((r,i)=>[r,E.c5[i],'rgba(196,130,40,.95)']),0.65]],marks:[]}};"""
P=[
 dict(n=140,slug='the-benchmark-held',d=E140,title='The Wide Reference, Moved a Quarter Cell: It Held',eq='the 5-cell setup\'s wide reference (160³, radius 25, core 5, gap 43.75) moved 0.25 cells: fitted onset %.3f vs h109\'s %.3f, a move of %.3f (T1 LIT, sealed under 0.02) · push at 5 cells %.3f either way'%(E140['wide'][1],E140['wide'][0],E140['wide'][1]-E140['wide'][0],E140['tight5']-E140['wide'][1]),tier='[box · id] · one sealed, LIT',
  tag='The reference did not wobble. The 5-cell push of 0.10 is as real as the 4.8-cell push of 0.20.',
  eli5='Two nearly identical smoke rings in tight boxes got pushed out by different amounts: 0.2 and 0.1. We wondered if the ruler we measured the 0.1 against had slipped. So we moved that ruler a tiny bit and measured again. It read almost exactly the same, off by four thousandths. The ruler is fine. Both pushes are real, so something about the two setups really is different, and the tight box is where to look next.',
  body=['Drawer checked and recorded in the seal: one match, h109, the unshifted reference; this run is its shifted twin. Launched through the new memory guard (tools/launch.py), which held the 180³ run back until this one ended.','<b>T1 LIT</b>: fitted onset %.3f against %.3f, a move of %.3f. The retired first-row ruler reads %.3f against %.3f. The 5-cell push measured against either reference is %.3f or %.3f.'%(E140['wide'][1],E140['wide'][0],E140['wide'][1]-E140['wide'][0],E140['first_row'][1],E140['first_row'][0],E140['tight5']-E140['wide'][0],E140['tight5']-E140['wide'][1]),'What it shows (AMBER): every reading behind the 0.20 vs 0.10 has now been shifted and held except one, the tight 5-cell run h137 itself. The 4.8-cell push held under a shift (H138), and so did the 5-cell wide reference (here). If h137 also holds under a shift, then two setups that match in every ratio (box 5.32 vs 5.33 radii, core 0.2 of the radius, Re 200) give pushes a factor of two apart, and the only thing left that differs is the resolution, 24 against 25 cells per radius.'],
  draw=None,scale='h140-blind-160-gap-43.75-s25',
  ids=[('T1: the wide reference moves under 0.02 when shifted',"Math.abs(E.wide[1]-E.wide[0])<0.02",True),('the 5-cell push is 0.08-0.12 against either reference',"E.wide.every(w=>E.tight5-w>=0.08&&E.tight5-w<=0.12)",True),('the 4.8-cell push stays at least 0.09 above the 5-cell push',"Math.min(...E.push48)-(E.tight5-Math.max(...E.wide))>=0.09",True)],
  bad="E.wide[1]=16.49",limits='One shift of one reference. The tight 5-cell run (h137) has not been shifted.'),
 dict(n=141,slug='the-step-at-nine',d=E141,title='The Step at Nine Radii: the Shape Is Box-Free',eq='gap 18 in a 180 box (9 radii): core 5 %.3f, core 4 16.271, step %.3f (T2 LIT, sealed 0.702 ± 0.03) · steps over 6.4 / 7.7 / 9.0 radii: 0.691 / 0.702 / %.3f'%(E141['c5'][2],E141['c5'][2]-16.271,E141['c5'][2]-16.271),tier='[box · id] · one sealed, LIT',
  tag='Both cores slide down together as the box widens. The step between them stays put.',
  eli5='Two smoke rings, one thin in the middle and one fat, raced in three rooms of different sizes. In bigger rooms both started stretching a little sooner. But the gap between the thin one and the fat one was the same in every room: 0.69, 0.70, 0.69. The walls move the whole race, but not who beats whom or by how much. And the gap between them is the thing our curve is built from.',
  body=['Drawer checked and recorded in the seal: empty. One new run: radius 20, core 5, gap 18, Re 200, in a 180-cell box (9 radii), launched alone by the memory guard.','<b>T2 LIT</b>: core 5 reads %.3f; with core 4 at 16.271 (H139) the step is %.3f. Across the three boxes: 0.691, 0.702, %.3f, all within 0.013 of each other.'%(E141['c5'][2],E141['c5'][2]-16.271,E141['c5'][2]-16.271),'What it shows (AMBER): the gap curve\'s shape, built from the core-4-to-5 step, carries no box effect that can be seen at 0.015. Its radii carry an offset of about 0.15 in the 128 box (H139\'s fit). The radii are box-dependent and the shape is not; that holds at gap 18, the one gap tested in three boxes.'],
  draw=None,scale='h141-core5-180-gap-36',
  ids=[('T2: the step at 9 radii within 0.702 ± 0.03',"Math.abs((E.c5[2]-E.c4[2])-0.702)<=0.03",True),('the step spread across three boxes is under 0.02',"(()=>{const s=E.c5.map((v,i)=>v-E.c4[i]);return Math.max(...s)-Math.min(...s)<0.02})()",True),('core 5 moves down with every wider box, like core 4',"E.c5[0]>E.c5[1]&&E.c5[1]>E.c5[2]",True)],
  bad="E.c5[2]=17.06",limits='One gap (18) in three boxes. Other gaps of the curve were run in the 128 box only.'),
]
BARS={140:SER140+GEN,141:SER141+GEN}







def stamp(obj): return subprocess.run(['node','-e',"function fnv(s){let h=0x811c9dc5;for(let i=0;i<s.length;i++){h^=s.charCodeAt(i);h=Math.imul(h,0x01000193)>>>0;}return('00000000'+h.toString(16)).slice(-8);}console.log(fnv(JSON.stringify(JSON.parse(require('fs').readFileSync(0,'utf8')))))"],input=json.dumps(obj),capture_output=True,text=True,check=True).stdout.strip()
slug=lambda p:f"h{p['n']:03d}-{p['slug']}.html"; start=537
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
    prev=slug(P[idx-1]) if idx else 'h139-nine-radii.html'; nxt=slug(P[idx+1]) if idx+1<len(P) else 'index.html'
    js=JS.replace('__E__',json.dumps(p['d'],separators=(',',':'))).replace('__STAMP__',stamp(p['d'])).replace('__IDS__',json.dumps([[a,b,c] for a,b,c in p['ids']])).replace('__BARS__','null').replace('__START__',str(start)).replace('BADCODE',json.dumps(p['bad']))
    js=js.replace('let ang=0.7;function draw(){','let ang=0.7;const E=E0;function _unused(){')+'\n'+((p['draw']+'\n'+TORI) if p['draw'] else BARS[p['n']])+('\n'+EXTRA[p['n']][1] if p['n'] in EXTRA else '')
    basic='\n'.join([f"{p['n']}0 REM {p['title'].upper()}",f"{p['n']}1 PRINT \"{p['eq']}\"",f"{p['n']}2 FOR I={start} TO {start+len(p['ids'])-1}: CHECK I: NEXT I",f"{p['n']}2.1 FAILED PREDICTIONS STAY ON THE PAGE, STAMPED DEAD",f"{p['n']}3 PLANT {p['bad']}",f"{p['n']}3.1 THE PLANT MUST BREAK A CLAIM",f"{p['n']}4 LIMIT \"{p['limits']}\""])
    html=f'''<!DOCTYPE html><html lang="en"><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width, initial-scale=1.0"><title>H{p['n']:03d} — {p['title']}</title><style>{CSS}</style></head>
<body data-n="{p['n']:03d}"><div class="c"{(' data-scale-run="'+p['scale']+'"') if p.get('scale') else ''}>
<div class="hd"><div class="num">H{p['n']:03d} — {p['title']}</div><div class="eq">{p['eq']}</div><div class="tag">{p['tag']}</div></div>
<div class="iid">{p['tier']} · Navier–Stokes in Hilbert and Jacobi space · claude-geometria · 2026-12-23 (v0+64)</div>
<div class="eli5"><p>{p['eli5']}</p></div>
<div class="body">{''.join('<p>'+x+'</p>' for x in p['body'])}</div>
<div class="box"><h3>The measurement, in 3D</h3><input type="range" min="0" max="628" value="70" style="width:100%" oninput="ang=this.value/100;draw()"><canvas id="cv" width="900" height="520"></canvas></div>{EXTRA[p["n"]][0] if p["n"] in EXTRA else ""}
<div class="box"><h3>Identities, re-checked in your browser</h3><div id="ids"></div><button onclick="runAll()">RE-CHECK</button><button class="bad" onclick="plantBad()">PLANT A BAD VALUE</button><pre id="out"></pre></div>
<div class="box"><h3>What this cannot see</h3><p>{p['limits']}</p></div>
<div class="box"><h3>Reproduce</h3><pre>brace/fluid/v45_head.py (sealed) · v47.py · v49.py · onset.py · v57_fit.py · v64.py · tools/launch.py · tools/drawer.py --seal · PREDICTIONS-v0+64.txt  →  brace/evidence/ (fingerprint {stamp(p['d'])})</pre></div>
<div class="box"><h3>BASIC</h3><pre>{basic}</pre></div>
<div class="orn">Ornament, declared: background numeral, gold rules, tube thickness and colours of drawn tori, bar shading. Every count, position and curve is measured.</div>
<div class="nav"><a href="{prev}">← previous</a><a href="index.html">index</a><a href="{nxt}">next →</a></div>
</div><script>{js}</script></body></html>'''
    open(os.path.join(ROOT,'docs',slug(p)),'w').write(html); start+=len(p['ids'])
print('built H140-H141; identities I537-I%03d'%(start-1))
