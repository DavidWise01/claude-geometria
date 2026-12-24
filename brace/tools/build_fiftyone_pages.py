# H152-H153 (v0+70). Header kept from the template: H105-H107: the ridge measure sealed and tested blind (gap 17.5), gap 18 re-anchored, what the front ring's pull does to the ridge.
import os, json, subprocess
HERE=os.path.dirname(os.path.abspath(__file__)); BR=os.path.dirname(HERE); ROOT=os.path.dirname(BR); EV=os.path.join(BR,'evidence')
src=open(os.path.join(HERE,'build_pages.py')).read(); CSS=src.split("CSS='''")[1].split("'''")[0]; JS=src.split("JS=r'''")[1].split("'''")[0]
J=lambda n:json.load(open(os.path.join(EV,n)))












V=J('h067-v35.json'); R=V['runs']











V=J('h154-v70.json'); RJ=J('h154-v70-rejudge.json')
f4=lambda k,r='fit':V[k][r]
E152={'e':[f4('e'),f4('e','w2')],'ea':[f4('ea'),f4('ea','w2')],'r1':[f4('r1'),f4('r1','w2')],'eb':[f4('eb'),f4('eb','w2')],'o':[f4('o'),f4('o','w2')],'r2':[f4('r2'),f4('r2','w2')],'add':[V['add_fit'],V['add_w2']]}
R1,R2=V['R1'],V['R2']; S=lambda b:'LIT' if b else 'DEAD'
rows=[r for r in RJ['bets'] if 'bet' in r and 'three' in r]
E153={'bets':[[r['turn'],r['bet'],r['margin3'],r['margin4'],r['stamp3'],r['stamp4']] for r in rows],'near':RJ['near_edge'],'changed':RJ['changed']}
GEN=r"""function draw(){const cv=$("cv"),g=cv&&cv.getContext?cv.getContext("2d"):null;if(!g)return;const W=cv.width,H=cv.height;g.clearRect(0,0,W,H);const S=SER();
 const P=(x,y,z)=>{x-=.5;z-=.5;let X=x*Math.cos(ang)-z*Math.sin(ang),Z=x*Math.sin(ang)+z*Math.cos(ang);let Y=y*Math.cos(.4)-Z*Math.sin(.4);Z=y*Math.sin(.4)+Z*Math.cos(.4);const s=H*1.3/(Z+2.4);return[W/2+X*s*1.3,H*0.62-Y*s*1.3];};
 g.strokeStyle="rgba(74,80,96,.5)";S.rows.forEach(([lab,pts,z])=>{g.beginPath();let a=P(0,S.Y(S.y0),z),b=P(1,S.Y(S.y0),z);g.moveTo(a[0],a[1]);g.lineTo(b[0],b[1]);g.stroke();const q=P(-0.05,S.Y(S.y0),z);g.fillStyle="#4a5060";g.font="11px JetBrains Mono, monospace";g.fillText(lab,q[0]-60,q[1]);
  pts.forEach(([x,y,c])=>{for(let k=0;k<36;k++){const u=2*Math.PI*k/36,p=P(S.X(x)+0.012*Math.cos(u),S.Y(y),z+0.05*Math.sin(u));g.fillStyle=c;g.fillRect(p[0]-1.2,p[1]-1.2,2.4,2.4);}});});
 (S.marks||[]).forEach(([x,lab,c])=>{const a=P(S.X(x),S.Y(S.y0),0.15),b=P(S.X(x),S.Y(S.y0),0.85);g.strokeStyle=c;g.setLineDash([4,4]);g.beginPath();g.moveTo(a[0],a[1]);g.lineTo(b[0],b[1]);g.stroke();g.setLineDash([]);g.fillStyle=c;g.fillText(lab,b[0]+4,b[1]-4);});
 g.font="11px JetBrains Mono, monospace";g.fillStyle="#4a5060";g.fillText(S.caption,10,H-8);}"""
SER152=r"""SER=()=>{return {X:x=>x,Y:y=>(y-16.2)*2.5,y0:16.2,caption:'radius 25, gap 43.75 · front: even 160 box (as built, analyser moved, ring moved, both) · back: odd 161 box (as built, analyser moved) · fitted ruler',
 rows:[['even 160',[[0.12,E.e[0],'rgba(196,130,40,.95)'],[0.37,E.ea[0],'rgba(130,40,200,.95)'],[0.62,E.r1[0],'rgba(46,139,87,.95)'],[0.87,E.eb[0],'rgba(26,82,118,.95)']],0.35],['odd 161',[[0.12,E.o[0],'rgba(26,82,118,.95)'],[0.37,E.r2[0],'rgba(130,40,200,.95)']],0.65]],marks:[]}};"""
SER153=r"""SER=()=>{return {X:x=>x,Y:y=>y*4+0.6,y0:-0.15,caption:'margin to the bar for 14 sealed bets (v0+66 to v0+69), three places (front) and four (back) · red: under 0.002 from the edge',
 rows:[['three places',E.bets.map((b,i)=>[(i+0.5)/E.bets.length,b[2],Math.abs(b[2])<=0.002?'rgba(192,57,43,.95)':'rgba(196,130,40,.9)']),0.35],['four places',E.bets.map((b,i)=>[(i+0.5)/E.bets.length,b[3],Math.abs(b[2])<=0.002?'rgba(192,57,43,.95)':'rgba(26,82,118,.9)']),0.65]],marks:[]}};"""
others=[abs(b[2]) for b in E153['bets'] if b[1]!='Q3']
P=[
 dict(n=152,slug='four-corners',d=E152,title='Four Corners: Do the Halves Add?',eq='even 160: as built %.4f · analyser moved %.4f · ring moved %.4f (R1 %s, sealed 16.344 ± 0.02) · both %.4f · the halves miss adding by %.4f · odd 161: as built %.4f · analyser moved %.4f (R2 %s, sealed 16.315 ± 0.02)'%(E152['e'][0],E152['ea'][0],E152['r1'][0],S(R1),E152['eb'][0],abs(E152['add'][0]),E152['o'][0],E152['r2'][0],S(R2)),tier='[box · id] · two sealed: %s, %s'%(S(R1),S(R2)),
  tag='The halves do not add, and moving the analyser lowers the even box but lifts the odd one past it.',
  eli5='Last time we found that part of the even-versus-odd difference comes from our ruler, not the ring. So we tried the last corner: move only the ring, half a square, and leave the ruler where it was. If the two parts simply added, we knew where it should land. It landed well below that, lower than any reading so far. Then we moved only the ruler in an odd box. In the even box that lowered the reading a little, so we bet it would raise the odd one a little. It raised it a lot, higher than every even box. So the reading is not even-plus-ruler. It depends on exactly where the ring and the ruler each sit on the grid of squares, together. The same ring, placed six ways, reads anywhere from 16.255 to 16.405.',
  body=['Drawer checked and recorded in the seal: 160 matched h109, h140, h147, h149 and both v0+69 runs (with their options shown, a drawer change this turn); 161 matched h150 (plain). Runs now record the options they ran under. Two runs: XY_SHIFT=0.5 in the even 160 box; ANA_SHIFT=0.5 in the odd 161 box. Both read on four places.','<b>R1 DEAD</b>: the ring moved alone reads %.4f (no-cut %.4f), not 16.344. The four corners of the even box (as built %.4f, analyser %.4f, ring %.4f, both %.4f) do not add: the two single moves overshoot the double one by %.4f (no-cut %.4f).'%(E152['r1'][0],E152['r1'][1],E152['e'][0],E152['ea'][0],E152['r1'][0],E152['eb'][0],E152['add'][0],E152['add'][1]),'After R1, before R2 finished, an addendum (PREDICTIONS-v0+70b.txt, pushed at R2 step 1000) fitted a two-term reading to the four corners and predicted R2 would drop to 16.221. <b>R2 DEAD</b> and <b>R2\' DEAD</b>: the odd box with the analyser on the axis reads %.4f (no-cut %.4f), a climb of %.4f, where the same move dropped the even box by %.4f.'%(E152['r2'][0],E152['r2'][1],E152['r2'][0]-E152['o'][0],E152['e'][0]-E152['ea'][0]),'What it shows (AMBER): six placements of one physical ring read from 16.255 to 16.405, a 0.15 spread, larger than every sealed bar since v0+66. Sorted by where the ring\'s axis and the analyser\'s centre sit (on a node or between): ring between, analyser between reads 16.255 one cell off-centre and 16.405 exactly centred. The analyser bins radius on the lattice, so the most likely cause is how its radial bins fall against the ring\'s core. Next: run the analyser at several centres on the same run, which separates its share without any new simulation.'],
  draw=None,scale='h154-r25-160-gap-43.75-ringonly',
  ids=[('R1: the ring moved alone within 0.02 of 16.344',"Math.abs(E.r1[0]-16.344)<=0.02",R1),('R2: the odd box with the analyser moved within 0.02 of 16.315',"Math.abs(E.r2[0]-16.315)<=0.02",R2),('the two single moves add to the double move within 0.02 (fitted ruler)',"Math.abs(E.add[0])<=0.02",abs(E152['add'][0])<=0.02),('R2\' (the v0+70b addendum): the odd box drops to within 0.02 of 16.221',"Math.abs(E.r2[0]-16.221)<=0.02",abs(E152['r2'][0]-16.221)<=0.02),('the odd box climbs when the analyser moves onto the axis',"E.r2[0]>E.o[0]",E152['r2'][0]>E152['o'][0])],
  bad="E.r2[0]=16.20",limits='One ring size; the shift is half a cell in x and y together, never one axis alone. The odd box has no ring-only run.'),
 dict(n=153,slug='four-places',d=E153,title='Four Places: Which Stamps Sat on the Edge',eq='14 sealed bets read through the fitted ruler since v0+66, judged again on four places: within 0.002 of the edge: %s · stamps changed: %s · nearest other bet %.3f from its edge'%(', '.join(E153['near']) or 'none',', '.join(E153['changed']) or 'none',min(others)),tier='[id] · no runs, a re-reading',
  tag='One bet in fourteen sat on its edge, and it was the one already judged on four places.',
  eli5='Our ruler wrote every answer to three decimal places, like a measuring tape that only shows millimetres. Last time one answer landed exactly on the line between pass and fail, and only the next decimal place could decide it. So we went back over every bet we have made with this ruler since it was built, fourteen of them, and measured each one again with the extra decimal place. Only that same one was close enough to the line for the extra place to matter. Every other bet was at least seven thousandths away, so its pass or fail does not change.',
  body=['No runs. v66_rulers.fit gains a places argument (default 3, so every earlier script reads exactly as before). v70_rejudge.py takes each turn\'s own run table from its script (parsed, not copied), reads every sealed bet on three places and on four, and compares the stamps with the same bars the turns used.','Within 0.002 of the edge on three places: <b>%s</b>. Stamps that change on four places: <b>%s</b>. Q3 already was judged on four places when it was sealed (v0+69), and its page says so; on three it lands exactly on 0.030, inside an inclusive bar.'%(', '.join(E153['near']) or 'none',', '.join(E153['changed']) or 'none'),'Every other bet sits at least %.3f from its edge (nearest: J2, v0+66, which missed by 0.007). From v0+70 the fitted ruler is read on four places for sealed bets.'%min(others),'Not covered: bets judged before v0+66, with the earlier fitted ruler (v57_fit) or the basin detector.'],
  draw=None,scale=None,
  ids=[('only one bet lies within 0.002 of its edge, and it is Q3',"E.near.length===1&&E.near[0]==='Q3'",E153['near']==['Q3']),('only Q3\'s stamp depends on the fourth place',"E.changed.length===1&&E.changed[0]==='Q3'",E153['changed']==['Q3']),('every other bet sits 0.005+ from its edge',"E.bets.filter(b=>b[1]!=='Q3').every(b=>Math.abs(b[2])>=0.005)",min(others)>=0.005)],
  bad="E.bets[0][2]=0.001,E.near.push('J1')",limits='Covers v0+66 to v0+69 only: 14 bets read through v66_rulers.'),
]
BARS={152:SER152+GEN,153:SER153+GEN}
def stamp(obj): return subprocess.run(['node','-e',"function fnv(s){let h=0x811c9dc5;for(let i=0;i<s.length;i++){h^=s.charCodeAt(i);h=Math.imul(h,0x01000193)>>>0;}return('00000000'+h.toString(16)).slice(-8);}console.log(fnv(JSON.stringify(JSON.parse(require('fs').readFileSync(0,'utf8')))))"],input=json.dumps(obj),capture_output=True,text=True,check=True).stdout.strip()
slug=lambda p:f"h{p['n']:03d}-{p['slug']}.html"; start=578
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
    prev=slug(P[idx-1]) if idx else 'h151-where-the-fork-starts.html'; nxt=slug(P[idx+1]) if idx+1<len(P) else 'index.html'
    js=JS.replace('__E__',json.dumps(p['d'],separators=(',',':'))).replace('__STAMP__',stamp(p['d'])).replace('__IDS__',json.dumps([[a,b,c] for a,b,c in p['ids']])).replace('__BARS__','null').replace('__START__',str(start)).replace('BADCODE',json.dumps(p['bad']))
    js=js.replace('let ang=0.7;function draw(){','let ang=0.7;const E=E0;function _unused(){')+'\n'+((p['draw']+'\n'+TORI) if p['draw'] else BARS[p['n']])+('\n'+EXTRA[p['n']][1] if p['n'] in EXTRA else '')
    basic='\n'.join([f"{p['n']}0 REM {p['title'].upper()}",f"{p['n']}1 PRINT \"{p['eq']}\"",f"{p['n']}2 FOR I={start} TO {start+len(p['ids'])-1}: CHECK I: NEXT I",f"{p['n']}2.1 FAILED PREDICTIONS STAY ON THE PAGE, STAMPED DEAD",f"{p['n']}3 PLANT {p['bad']}",f"{p['n']}3.1 THE PLANT MUST BREAK A CLAIM",f"{p['n']}4 LIMIT \"{p['limits']}\""])
    html=f'''<!DOCTYPE html><html lang="en"><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width, initial-scale=1.0"><title>H{p['n']:03d} — {p['title']}</title><style>{CSS}</style></head>
<body data-n="{p['n']:03d}"><div class="c"{(' data-scale-run="'+p['scale']+'"') if p.get('scale') else ''}>
<div class="hd"><div class="num">H{p['n']:03d} — {p['title']}</div><div class="eq">{p['eq']}</div><div class="tag">{p['tag']}</div></div>
<div class="iid">{p['tier']} · Navier–Stokes in Hilbert and Jacobi space · claude-geometria · 2026-12-24 (v0+70)</div>
<div class="eli5"><p>{p['eli5']}</p></div>
<div class="body">{''.join('<p>'+x+'</p>' for x in p['body'])}</div>
<div class="box"><h3>The measurement, in 3D</h3><input type="range" min="0" max="628" value="70" style="width:100%" oninput="ang=this.value/100;draw()"><canvas id="cv" width="900" height="520"></canvas></div>{EXTRA[p["n"]][0] if p["n"] in EXTRA else ""}
<div class="box"><h3>Identities, re-checked in your browser</h3><div id="ids"></div><button onclick="runAll()">RE-CHECK</button><button class="bad" onclick="plantBad()">PLANT A BAD VALUE</button><pre id="out"></pre></div>
<div class="box"><h3>What this cannot see</h3><p>{p['limits']}</p></div>
<div class="box"><h3>Reproduce</h3><pre>brace/fluid/v45_head.py (sealed) · v47.py · v49.py · onset.py · v57_fit.py · v70.py · v70_rejudge.py · v66_rulers.py · tools/launch.py · tools/drawer.py --seal · PREDICTIONS-v0+70.txt  →  brace/evidence/ (fingerprint {stamp(p['d'])})</pre></div>
<div class="box"><h3>BASIC</h3><pre>{basic}</pre></div>
<div class="orn">Ornament, declared: background numeral, gold rules, tube thickness and colours of drawn tori, bar shading. Every count, position and curve is measured.</div>
<div class="nav"><a href="{prev}">← previous</a><a href="index.html">index</a><a href="{nxt}">next →</a></div>
</div><script>{js}</script></body></html>'''
    import sys; sys.path.insert(0,HERE); import bandnote; html=html.replace('<div class="nav">',bandnote.note(p['n'])+'<div class="nav">',1)   # v0+72: appended band note (declared in docs/APPENDED.txt)
    open(os.path.join(ROOT,'docs',slug(p)),'w').write(html); start+=len(p['ids'])
print('built H152-H153; identities I578-I%03d'%(start-1))
