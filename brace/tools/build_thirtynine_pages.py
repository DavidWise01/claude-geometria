# H130-H131 (v0+58). Header kept from the template: H105-H107: the ridge measure sealed and tested blind (gap 17.5), gap 18 re-anchored, what the front ring's pull does to the ridge.
import os, json, subprocess
HERE=os.path.dirname(os.path.abspath(__file__)); BR=os.path.dirname(HERE); ROOT=os.path.dirname(BR); EV=os.path.join(BR,'evidence')
src=open(os.path.join(HERE,'build_pages.py')).read(); CSS=src.split("CSS='''")[1].split("'''")[0]; JS=src.split("JS=r'''")[1].split("'''")[0]
J=lambda n:json.load(open(os.path.join(EV,n)))












V=J('h067-v35.json'); R=V['runs']











V=J('h131-v58.json')
E130={'pos':[0,0.25,0.5],'fit':[16.392,V['n25']['fit'],V['n50']['fit']],'first':[16.435,V['n25']['first_row'],V['n50']['first_row']],'X1':V['X1'],'X2':V['X2']}
CK=['c3','c4','c5','c6','c7','c8']
E131={'core':[3,4,5,6,7,8],'fit':[V[k]['fit'] for k in CK],'first':[V[k]['first_row'] for k in CK],'c8f':[V['c8f']['fit'],V['c8f']['first_row']],
      'r24':[V['r24']['fit'],V['r24']['first_row']],'r24s':[V['r24s']['fit'],V['r24s']['first_row']],'r24sf':[V['r24sf']['fit'],V['r24sf']['first_row']],'X3':V['X3'],'X4':V['X4'],'X5':V['X5'],'X6':V['X6']}
GEN=r"""function draw(){const cv=$("cv"),g=cv&&cv.getContext?cv.getContext("2d"):null;if(!g)return;const W=cv.width,H=cv.height;g.clearRect(0,0,W,H);const S=SER();
 const P=(x,y,z)=>{x-=.5;z-=.5;let X=x*Math.cos(ang)-z*Math.sin(ang),Z=x*Math.sin(ang)+z*Math.cos(ang);let Y=y*Math.cos(.4)-Z*Math.sin(.4);Z=y*Math.sin(.4)+Z*Math.cos(.4);const s=H*1.3/(Z+2.4);return[W/2+X*s*1.3,H*0.62-Y*s*1.3];};
 g.strokeStyle="rgba(74,80,96,.5)";S.rows.forEach(([lab,pts,z])=>{g.beginPath();let a=P(0,S.Y(S.y0),z),b=P(1,S.Y(S.y0),z);g.moveTo(a[0],a[1]);g.lineTo(b[0],b[1]);g.stroke();const q=P(-0.05,S.Y(S.y0),z);g.fillStyle="#4a5060";g.font="11px JetBrains Mono, monospace";g.fillText(lab,q[0]-60,q[1]);
  pts.forEach(([x,y,c])=>{for(let k=0;k<36;k++){const u=2*Math.PI*k/36,p=P(S.X(x)+0.012*Math.cos(u),S.Y(y),z+0.05*Math.sin(u));g.fillStyle=c;g.fillRect(p[0]-1.2,p[1]-1.2,2.4,2.4);}});});
 (S.marks||[]).forEach(([x,lab,c])=>{const a=P(S.X(x),S.Y(S.y0),0.15),b=P(S.X(x),S.Y(S.y0),0.85);g.strokeStyle=c;g.setLineDash([4,4]);g.beginPath();g.moveTo(a[0],a[1]);g.lineTo(b[0],b[1]);g.stroke();g.setLineDash([]);g.fillStyle=c;g.fillText(lab,b[0]+4,b[1]-4);});
 g.font="11px JetBrains Mono, monospace";g.fillStyle="#4a5060";g.fillText(S.caption,10,H-8);}"""
SER130=r"""SER=()=>{return {X:x=>x/0.5*0.9+0.05,Y:y=>(y-16.2)*3,y0:16.2,caption:'core 4, gap 18, rear radius at onset against how far both rings were moved · red: first-row ruler · gold: fitted ruler · sealed band 16.34–16.44',
 rows:[['first row',E.pos.map((s,i)=>[s,E.first[i],'rgba(192,57,43,.95)']),0.35],['fitted',E.pos.map((s,i)=>[s,E.fit[i],'rgba(196,130,40,.95)']),0.65]],marks:[]}};"""
SER131=r"""SER=()=>{return {X:x=>(x-2.5)/6,Y:y=>(y-15.5)*0.4,y0:15.5,caption:'the core line at gap 17.5, rear radius at onset · red: first-row ruler · gold: fitted ruler · blue: core 8 on 160³ (fitted)',
 rows:[['first row',E.core.map((c,i)=>[c,E.first[i],'rgba(192,57,43,.95)']),0.35],['fitted',E.core.map((c,i)=>[c,E.fit[i],'rgba(196,130,40,.95)']).concat([[8.25,E.c8f[0],'rgba(26,82,118,.95)']]),0.65]],marks:[]}};"""
P=[
 dict(n=130,slug='fitted-ruler-holds',d=E130,title='The Fitted Ruler Holds on New Runs, and Becomes the Default',eq='core 4, gap 18, both rings moved 0.25 and 0.5 cells: fitted %.3f and %.3f (sealed 16.39 ± 0.05: X1, X2 LIT) · first-row %.3f and %.3f · the fitted ruler is now onset.onset; v49 retired (tombstone 160)'%(E130['fit'][1],E130['fit'][2],E130['first'][1],E130['first'][2]),tier='[box · id] · two sealed, both LIT',
  tag='A ruler earns its keep on runs it has never seen.',
  eli5='We made a new ruler last time and promised it would give the same answer however we nudged the smoke rings. We nudged a thin-middle ring two new ways and asked first. Both answers landed within a hair of the old one. So the new ruler is now the one we use, and the old one is retired with a gravestone explaining why.',
  body=['Two new runs at 128³, Re 200: core 4, gap 18, both rings moved 0.25 and 0.5 cells. The fitted ruler (v57_fit.py, unchanged) and its band were sealed before the runs.','<b>X1 LIT</b>: %.3f. <b>X2 LIT</b>: %.3f. With the unmoved run (16.392) the three positions lie within %.3f. The first-row ruler gives %.3f, %.3f, %.3f, within %.3f: for core 4, whose ratio climbs through 2 steeply, the old ruler was nearly as steady.'%(E130['fit'][1],E130['fit'][2],max(E130['fit'])-min(E130['fit']),*E130['first'],max(E130['first'])-min(E130['first'])),'From this turn: brace/fluid/onset.py is the one import for onset. onset.onset is the fitted ruler (default), onset.first_row the retired one (kept so old pages re-run exactly), onset.both gives both, and every new page reports both. Tombstones: 160 (the first-row ruler) and 161 (the cliff and the fork readings it produced).'],
  draw=None,scale='h131-core4-128-gap-36-s50',
  ids=[('X1: moved 0.25 in 16.34–16.44',"E.X1",True),('X2: moved 0.5 in 16.34–16.44',"E.X2",True),('three positions within 0.02 by the fitted ruler',"Math.max(...E.fit)-Math.min(...E.fit)<0.02",True)],
  bad="E.fit[2]=16.5",limits='Core 4 at one gap, three positions. Core 4 was never the hard case: its ratio climbs through 2 two to three times faster than core 5\'s.'),
 dict(n=131,slug='second-reading',d=E131,title='The Second Reading: What the Old Ruler Got Right and Wrong',eq='fitted, gap 17.5: cores 3–8 %s · core 8 on 160³ %.3f · radius 24 (gap 35, core 4) %.3f · scaled radius 24: 128³ %.3f, 160³ %.3f (sealed within 0.2 of 19.603: X4 DEAD)'%(', '.join('%.3f'%v for v in E131['fit']),E131['c8f'][0],E131['r24'][0],E131['r24s'][0],E131['r24sf'][0]),tier='[box · id] · four sealed: X3, X5, X6 LIT; X4 DEAD',
  tag='Most of it held. The scaled ring now agrees with itself, and misses its rule.',
  eli5='We measured all our old smoke-ring results again with the better ruler, after writing down what we expected. The pattern from fat middles still climbs, and the fattest middle still dips a tiny bit. The bigger ring measured on two grids now gives almost the same answer on both. But it starts stretching a little later than a "just bigger copy" would, so that guess missed.',
  body=['No new runs: every core-line and radius-24 run on file, scored by both rulers (onset.both), with the passes their own pages used. X3–X6 were sealed before any fitted value was computed.','<b>X3 LIT</b>: core 8 sits under core 7 on both grids (%.3f and %.3f against %.3f), by 0.05 and 0.04: about the fitted ruler\'s own jitter, so the turnover is a whisker, not a feature (AMBER). <b>X5 LIT</b>: the core line rises at every step from core 3 to core 7. <b>X6 LIT</b>: the unscaled radius-24 ring lands at %.3f in 18.74–20.66 (first-row 18.833).'%(E131['fit'][5],E131['c8f'][0],E131['fit'][4],E131['r24'][0]),'<b>X4 DEAD</b>: the scaled radius-24 setup lands at %.3f (128³) and %.3f (160³), not within 0.2 of 1.2 × 16.336 = 19.603: both 0.26–0.30 above. The two grids now agree within 0.04 (the first-row ruler had them 0.19 apart). So the scaled ring is grid-converged and reaches onset about 1.5%% later in radius than exact scaling (AMBER on why: at Re 200 a bigger ring with the same circulation is not the same flow scaled; viscosity does not scale with it).'%(E131['r24s'][0],E131['r24sf'][0])],
  draw=None,scale='h120-core8-128-gap-35',
  ids=[('X3: core 8 under core 7 on 128³ and 160³',"E.X3",True),('X4: scaled ring within 0.2 of 19.603',"E.X4",False),('X5: the core line rises from core 3 to 7',"E.X5",True),('X6: radius 24 unscaled in 18.74–20.66',"E.X6",True),('the scaled ring\'s two grids agree within 0.05 (fitted)',"Math.abs(E.r24s[0]-E.r24sf[0])<0.05",True)],
  bad="E.r24s[0]=19.5",limits='A re-measure of runs on file. Core 8\'s turnover is within the ruler\'s jitter. The radius-20 reference was not rerun on 160³.'),
]
BARS={130:SER130+GEN,131:SER131+GEN}







def stamp(obj): return subprocess.run(['node','-e',"function fnv(s){let h=0x811c9dc5;for(let i=0;i<s.length;i++){h^=s.charCodeAt(i);h=Math.imul(h,0x01000193)>>>0;}return('00000000'+h.toString(16)).slice(-8);}console.log(fnv(JSON.stringify(JSON.parse(require('fs').readFileSync(0,'utf8')))))"],input=json.dumps(obj),capture_output=True,text=True,check=True).stdout.strip()
slug=lambda p:f"h{p['n']:03d}-{p['slug']}.html"; start=496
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
    prev=slug(P[idx-1]) if idx else 'h129-step-curve-refitted.html'; nxt=slug(P[idx+1]) if idx+1<len(P) else 'index.html'
    js=JS.replace('__E__',json.dumps(p['d'],separators=(',',':'))).replace('__STAMP__',stamp(p['d'])).replace('__IDS__',json.dumps([[a,b,c] for a,b,c in p['ids']])).replace('__BARS__','null').replace('__START__',str(start)).replace('BADCODE',json.dumps(p['bad']))
    js=js.replace('let ang=0.7;function draw(){','let ang=0.7;const E=E0;function _unused(){')+'\n'+((p['draw']+'\n'+TORI) if p['draw'] else BARS[p['n']])+('\n'+EXTRA[p['n']][1] if p['n'] in EXTRA else '')
    basic='\n'.join([f"{p['n']}0 REM {p['title'].upper()}",f"{p['n']}1 PRINT \"{p['eq']}\"",f"{p['n']}2 FOR I={start} TO {start+len(p['ids'])-1}: CHECK I: NEXT I",f"{p['n']}2.1 FAILED PREDICTIONS STAY ON THE PAGE, STAMPED DEAD",f"{p['n']}3 PLANT {p['bad']}",f"{p['n']}3.1 THE PLANT MUST BREAK A CLAIM",f"{p['n']}4 LIMIT \"{p['limits']}\""])
    html=f'''<!DOCTYPE html><html lang="en"><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width, initial-scale=1.0"><title>H{p['n']:03d} — {p['title']}</title><style>{CSS}</style></head>
<body data-n="{p['n']:03d}"><div class="c"{(' data-scale-run="'+p['scale']+'"') if p.get('scale') else ''}>
<div class="hd"><div class="num">H{p['n']:03d} — {p['title']}</div><div class="eq">{p['eq']}</div><div class="tag">{p['tag']}</div></div>
<div class="iid">{p['tier']} · Navier–Stokes in Hilbert and Jacobi space · claude-geometria · 2026-12-22 (v0+58)</div>
<div class="eli5"><p>{p['eli5']}</p></div>
<div class="body">{''.join('<p>'+x+'</p>' for x in p['body'])}</div>
<div class="box"><h3>The measurement, in 3D</h3><input type="range" min="0" max="628" value="70" style="width:100%" oninput="ang=this.value/100;draw()"><canvas id="cv" width="900" height="520"></canvas></div>{EXTRA[p["n"]][0] if p["n"] in EXTRA else ""}
<div class="box"><h3>Identities, re-checked in your browser</h3><div id="ids"></div><button onclick="runAll()">RE-CHECK</button><button class="bad" onclick="plantBad()">PLANT A BAD VALUE</button><pre id="out"></pre></div>
<div class="box"><h3>What this cannot see</h3><p>{p['limits']}</p></div>
<div class="box"><h3>Reproduce</h3><pre>brace/fluid/v45_head.py (sealed) · v47.py · v49.py · onset.py · v57_fit.py · v58.py · PREDICTIONS-v0+58.txt  →  brace/evidence/ (fingerprint {stamp(p['d'])})</pre></div>
<div class="box"><h3>BASIC</h3><pre>{basic}</pre></div>
<div class="orn">Ornament, declared: background numeral, gold rules, tube thickness and colours of drawn tori, bar shading. Every count, position and curve is measured.</div>
<div class="nav"><a href="{prev}">← previous</a><a href="index.html">index</a><a href="{nxt}">next →</a></div>
</div><script>{js}</script></body></html>'''
    open(os.path.join(ROOT,'docs',slug(p)),'w').write(html); start+=len(p['ids'])
print('built H130-H131; identities I496-I%03d'%(start-1))
