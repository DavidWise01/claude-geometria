# H136-H137 (v0+62). Header kept from the template: H105-H107: the ridge measure sealed and tested blind (gap 17.5), gap 18 re-anchored, what the front ring's pull does to the ridge.
import os, json, subprocess
HERE=os.path.dirname(os.path.abspath(__file__)); BR=os.path.dirname(HERE); ROOT=os.path.dirname(BR); EV=os.path.join(BR,'evidence')
src=open(os.path.join(HERE,'build_pages.py')).read(); CSS=src.split("CSS='''")[1].split("'''")[0]; JS=src.split("JS=r'''")[1].split("'''")[0]
J=lambda n:json.load(open(os.path.join(EV,n)))












V=J('h067-v35.json'); R=V['runs']











V=J('h136-v62.json')
E136={'n':[16.392,17.083],'w':[V['c4w']['fit'],V['c5w']['fit']],'V1':V['V1'],'V1b':V['V1b']}
E137={'t':V['t25']['fit'],'wide':16.385,'V2':V['V2'],'push':[[4,16.355-16.336],[4.8,16.587-16.386],[5,round(V['t25']['fit']-16.385,3)]]}
GEN=r"""function draw(){const cv=$("cv"),g=cv&&cv.getContext?cv.getContext("2d"):null;if(!g)return;const W=cv.width,H=cv.height;g.clearRect(0,0,W,H);const S=SER();
 const P=(x,y,z)=>{x-=.5;z-=.5;let X=x*Math.cos(ang)-z*Math.sin(ang),Z=x*Math.sin(ang)+z*Math.cos(ang);let Y=y*Math.cos(.4)-Z*Math.sin(.4);Z=y*Math.sin(.4)+Z*Math.cos(.4);const s=H*1.3/(Z+2.4);return[W/2+X*s*1.3,H*0.62-Y*s*1.3];};
 g.strokeStyle="rgba(74,80,96,.5)";S.rows.forEach(([lab,pts,z])=>{g.beginPath();let a=P(0,S.Y(S.y0),z),b=P(1,S.Y(S.y0),z);g.moveTo(a[0],a[1]);g.lineTo(b[0],b[1]);g.stroke();const q=P(-0.05,S.Y(S.y0),z);g.fillStyle="#4a5060";g.font="11px JetBrains Mono, monospace";g.fillText(lab,q[0]-60,q[1]);
  pts.forEach(([x,y,c])=>{for(let k=0;k<36;k++){const u=2*Math.PI*k/36,p=P(S.X(x)+0.012*Math.cos(u),S.Y(y),z+0.05*Math.sin(u));g.fillStyle=c;g.fillRect(p[0]-1.2,p[1]-1.2,2.4,2.4);}});});
 (S.marks||[]).forEach(([x,lab,c])=>{const a=P(S.X(x),S.Y(S.y0),0.15),b=P(S.X(x),S.Y(S.y0),0.85);g.strokeStyle=c;g.setLineDash([4,4]);g.beginPath();g.moveTo(a[0],a[1]);g.lineTo(b[0],b[1]);g.stroke();g.setLineDash([]);g.fillStyle=c;g.fillText(lab,b[0]+4,b[1]-4);});
 g.font="11px JetBrains Mono, monospace";g.fillStyle="#4a5060";g.fillText(S.caption,10,H-8);}"""
SER136=r"""SER=()=>{return {X:x=>x,Y:y=>(y-16.1)*1.0,y0:16.1,caption:'gap 18, fitted onset radius · gold: 128 box (6.4 radii) · blue: 154 box (7.7 radii)',
 rows:[['core 4',[[0.3,E.n[0],'rgba(196,130,40,.95)'],[0.6,E.w[0],'rgba(26,82,118,.95)']],0.35],['core 5',[[0.3,E.n[1],'rgba(196,130,40,.95)'],[0.6,E.w[1],'rgba(26,82,118,.95)']],0.65]],marks:[]}};"""
SER137=r"""SER=()=>{return {X:x=>(x-3.5)/2.5,Y:y=>y*2.5,y0:0,caption:'the push of the tight box (tight minus wide, radius-20 cells) against core size in cells · red: this turn (5 cells)',
 rows:[['push',E.push.map(q=>[q[0],q[1],q[0]===5?'rgba(192,57,43,.95)':'rgba(196,130,40,.95)']),0.5]],marks:[]}};"""
P=[
 dict(n=136,slug='both-feet-down',d=E136,title='The Gap Curve in a Wider Box: Both Cores Move, the Step Holds',eq='gap 18, 154 box (7.7 radii) against 128 box (6.4 radii), fitted: core 4 %.3f vs 16.392 (V1 DEAD), core 5 %.3f vs 17.083 (V1b DEAD) · step %.3f vs 0.691'%(E136['w'][0],E136['w'][1],E136['w'][1]-E136['w'][0]),tier='[box · id] · two sealed, both DEAD',
  tag='The box nudged both rings the same way. The difference between them never moved.',
  eli5='We gave two smoke rings, one with a thin middle and one with a fat middle, a roomier box. Both started stretching a tiny bit sooner. We had guessed they wouldn\'t change at all, so our guess was wrong. But they both moved by the same amount, so the difference between them, which is what our whole curve is about, stayed the same.',
  body=['Drawer checked and recorded in the seal: empty. Two new runs: radius 20, core 4 and core 5, gap 18, Re 200, in a 154-cell box.','<b>V1 DEAD</b>: core 4 reads %.3f, %.3f below the 128 box. <b>V1b DEAD</b>: core 5 reads %.3f, %.3f below. The 128 box was not box-free: going from 6.4 to 7.7 radii moves both onsets by about 0.08 cells (0.5%%).'%(E136['w'][0],16.392-E136['w'][0],E136['w'][1],17.083-E136['w'][1]),'What it shows (AMBER): the step, core 5 minus core 4, is %.3f in the wide box and 0.691 in the 128 box: the gap curve (H129) is a curve of steps, and the box moved the two cores together. Its shape stands; its absolute radii carry about a 0.5%% box offset.'%(E136['w'][1]-E136['w'][0])],
  draw=None,scale='h136-core5-154-gap-36',
  ids=[('V1: core 4 within 0.05 in the wider box',"E.V1",False),('V1b: core 5 within 0.05',"E.V1b",False),('both cores move down by 0.05-0.12',"[0,1].every(i=>E.n[i]-E.w[i]>=0.05&&E.n[i]-E.w[i]<=0.12)",True),('the step holds within 0.03',"Math.abs((E.w[1]-E.w[0])-(E.n[1]-E.n[0]))<=0.03",True)],
  bad="E.w[1]=17.083",limits='One gap, two cores, two box sizes. Whether 7.7 radii is box-free is not tested.'),
 dict(n=137,slug='push-at-five-cells',d=E137,title='The Tight Box at Five Cells: a Push, Smaller Than Sealed',eq='radius 25, core 5, gap 43.75 in a 133 box (5.32 radii, the radius-20 setup at 1.25×): fitted onset %.3f in radius-20 cells (sealed 16.535 or more: V2 DEAD) · wide box at the same resolution 16.385 · push %.3f'%(E137['t'],E137['t']-16.385),tier='[box · id] · one sealed, DEAD',
  tag='The push is there, and it does not grow cleanly with resolution.',
  eli5='Last time a squeezed smoke ring drawn sharply was pushed out by about 0.2, and one drawn blurrily was not pushed at all. We drew one in between and guessed it would be pushed at least 0.15. It was pushed 0.10. So the push is real but not a neat staircase: some of it may be wobble in how much each run pushes.',
  body=['Drawer checked and recorded in the seal: empty. One new run: radius 25, core 5, gap 43.75, Re 200 in a 133-cell box (5.32 radii).','<b>V2 DEAD</b>: %.3f, a push of %.3f over the wide box at the same resolution (h109), under the sealed 0.15.'%(E137['t'],E137['t']-16.385),'What it shows (AMBER): the tight box\'s push in radius-20 cells is 0.019 at a 4-cell core, 0.201 at 4.8, %.3f at 5. It is real past 4 cells and not monotone in resolution: 4.8 and 5 cells, near-identical geometry, differ by 0.10. That is two runs\' worth of spread, about twice the fitted ruler\'s own jitter; the size of the push is not pinned down. With H136, the box effect is continuous: 7.7 → 6.4 radii already moves onset 0.08, 6.4 → 5.33 another 0.1–0.2.'%(E137['t']-16.385)],
  draw=None,scale='h137-r25-133-gap-43.75',
  ids=[('V2: the push at 5 cells is 0.15 or more',"E.V2",False),('a push of at least 0.05 at 5 cells',"E.push[2][1]>=0.05",True),('no push at 4 cells (under 0.05)',"E.push[0][1]<0.05",True),('the push is not monotone in core size',"E.push[2][1]<E.push[1][1]",True)],
  bad="E.push[2][1]=0.01",limits='One run per point; the spread between near-identical geometries (0.10) is as large as the effect at 5 cells.'),
]
BARS={136:SER136+GEN,137:SER137+GEN}







def stamp(obj): return subprocess.run(['node','-e',"function fnv(s){let h=0x811c9dc5;for(let i=0;i<s.length;i++){h^=s.charCodeAt(i);h=Math.imul(h,0x01000193)>>>0;}return('00000000'+h.toString(16)).slice(-8);}console.log(fnv(JSON.stringify(JSON.parse(require('fs').readFileSync(0,'utf8')))))"],input=json.dumps(obj),capture_output=True,text=True,check=True).stdout.strip()
slug=lambda p:f"h{p['n']:03d}-{p['slug']}.html"; start=521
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
    prev=slug(P[idx-1]) if idx else 'h135-the-box-after-all.html'; nxt=slug(P[idx+1]) if idx+1<len(P) else 'index.html'
    js=JS.replace('__E__',json.dumps(p['d'],separators=(',',':'))).replace('__STAMP__',stamp(p['d'])).replace('__IDS__',json.dumps([[a,b,c] for a,b,c in p['ids']])).replace('__BARS__','null').replace('__START__',str(start)).replace('BADCODE',json.dumps(p['bad']))
    js=js.replace('let ang=0.7;function draw(){','let ang=0.7;const E=E0;function _unused(){')+'\n'+((p['draw']+'\n'+TORI) if p['draw'] else BARS[p['n']])+('\n'+EXTRA[p['n']][1] if p['n'] in EXTRA else '')
    basic='\n'.join([f"{p['n']}0 REM {p['title'].upper()}",f"{p['n']}1 PRINT \"{p['eq']}\"",f"{p['n']}2 FOR I={start} TO {start+len(p['ids'])-1}: CHECK I: NEXT I",f"{p['n']}2.1 FAILED PREDICTIONS STAY ON THE PAGE, STAMPED DEAD",f"{p['n']}3 PLANT {p['bad']}",f"{p['n']}3.1 THE PLANT MUST BREAK A CLAIM",f"{p['n']}4 LIMIT \"{p['limits']}\""])
    html=f'''<!DOCTYPE html><html lang="en"><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width, initial-scale=1.0"><title>H{p['n']:03d} — {p['title']}</title><style>{CSS}</style></head>
<body data-n="{p['n']:03d}"><div class="c"{(' data-scale-run="'+p['scale']+'"') if p.get('scale') else ''}>
<div class="hd"><div class="num">H{p['n']:03d} — {p['title']}</div><div class="eq">{p['eq']}</div><div class="tag">{p['tag']}</div></div>
<div class="iid">{p['tier']} · Navier–Stokes in Hilbert and Jacobi space · claude-geometria · 2026-12-23 (v0+62)</div>
<div class="eli5"><p>{p['eli5']}</p></div>
<div class="body">{''.join('<p>'+x+'</p>' for x in p['body'])}</div>
<div class="box"><h3>The measurement, in 3D</h3><input type="range" min="0" max="628" value="70" style="width:100%" oninput="ang=this.value/100;draw()"><canvas id="cv" width="900" height="520"></canvas></div>{EXTRA[p["n"]][0] if p["n"] in EXTRA else ""}
<div class="box"><h3>Identities, re-checked in your browser</h3><div id="ids"></div><button onclick="runAll()">RE-CHECK</button><button class="bad" onclick="plantBad()">PLANT A BAD VALUE</button><pre id="out"></pre></div>
<div class="box"><h3>What this cannot see</h3><p>{p['limits']}</p></div>
<div class="box"><h3>Reproduce</h3><pre>brace/fluid/v45_head.py (sealed) · v47.py · v49.py · onset.py · v57_fit.py · v62.py · tools/drawer.py --seal · PREDICTIONS-v0+62.txt  →  brace/evidence/ (fingerprint {stamp(p['d'])})</pre></div>
<div class="box"><h3>BASIC</h3><pre>{basic}</pre></div>
<div class="orn">Ornament, declared: background numeral, gold rules, tube thickness and colours of drawn tori, bar shading. Every count, position and curve is measured.</div>
<div class="nav"><a href="{prev}">← previous</a><a href="index.html">index</a><a href="{nxt}">next →</a></div>
</div><script>{js}</script></body></html>'''
    open(os.path.join(ROOT,'docs',slug(p)),'w').write(html); start+=len(p['ids'])
print('built H136-H137; identities I521-I%03d'%(start-1))
