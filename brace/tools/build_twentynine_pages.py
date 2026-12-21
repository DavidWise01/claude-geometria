# H105-H107: the ridge measure sealed and tested blind (gap 17.5), gap 18 re-anchored, what the front ring's pull does to the ridge.
import os, json, subprocess
HERE=os.path.dirname(os.path.abspath(__file__)); BR=os.path.dirname(HERE); ROOT=os.path.dirname(BR); EV=os.path.join(BR,'evidence')
src=open(os.path.join(HERE,'build_pages.py')).read(); CSS=src.split("CSS='''")[1].split("'''")[0]; JS=src.split("JS=r'''")[1].split("'''")[0]
J=lambda n:json.load(open(os.path.join(EV,n)))












V=J('h067-v35.json'); R=V['runs']











V=J('h110-v48.json'); Gs=V['gaps']
E110={'g':{g:{'a':Gs[g]['L1a_len_per_r'],'b':Gs[g]['L1b_dsz_dR'],'on80':Gs[g]['onset80'],'A':Gs[g]['L3_h093_at_onset80'],'on1':Gs[g]['onset_one_ruler']} for g in ('16','17.5','19')},
      'tc':{'16':947.27,'17.5':1135.6,'19':1378.3},'L1a':V['L1a']['lit'],'L1b':V['L1b']['lit'],'L3':V['L3']['lit']}
E111={'x96':V['L2']['crossing'],'err':V['L2']['err_pct'],'x128':1135.6,'x160':1137.41,'ok':V['L2']['lit'],'sha':V['ridge_measure_sha256_prefix']}
GEN=r"""function draw(){const cv=$("cv"),g=cv&&cv.getContext?cv.getContext("2d"):null;if(!g)return;const W=cv.width,H=cv.height;g.clearRect(0,0,W,H);const S=SER();
 const P=(x,y,z)=>{x-=.5;z-=.5;let X=x*Math.cos(ang)-z*Math.sin(ang),Z=x*Math.sin(ang)+z*Math.cos(ang);let Y=y*Math.cos(.4)-Z*Math.sin(.4);Z=y*Math.sin(.4)+Z*Math.cos(.4);const s=H*1.3/(Z+2.4);return[W/2+X*s*1.3,H*0.62-Y*s*1.3];};
 g.strokeStyle="rgba(74,80,96,.5)";S.rows.forEach(([lab,pts,z])=>{g.beginPath();let a=P(0,S.Y(S.y0),z),b=P(1,S.Y(S.y0),z);g.moveTo(a[0],a[1]);g.lineTo(b[0],b[1]);g.stroke();const q=P(-0.05,S.Y(S.y0),z);g.fillStyle="#4a5060";g.font="11px JetBrains Mono, monospace";g.fillText(lab,q[0]-60,q[1]);
  pts.forEach(([x,y,c])=>{for(let k=0;k<36;k++){const u=2*Math.PI*k/36,p=P(S.X(x)+0.012*Math.cos(u),S.Y(y),z+0.05*Math.sin(u));g.fillStyle=c;g.fillRect(p[0]-1.2,p[1]-1.2,2.4,2.4);}});});
 (S.marks||[]).forEach(([x,lab,c])=>{const a=P(S.X(x),S.Y(S.y0),0.15),b=P(S.X(x),S.Y(S.y0),0.85);g.strokeStyle=c;g.setLineDash([4,4]);g.beginPath();g.moveTo(a[0],a[1]);g.lineTo(b[0],b[1]);g.stroke();g.setLineDash([]);g.fillStyle=c;g.fillText(lab,b[0]+4,b[1]-4);});
 g.font="11px JetBrains Mono, monospace";g.fillStyle="#4a5060";g.fillText(S.caption,10,H-8);}"""
SER110=r"""SER=()=>{const G=['16','17.5','19'];return {X:x=>x/3,Y:y=>(y-0.5)*0.45,y0:0.5,caption:'gaps 16 · 17.5 · 19 (128³) · gold: length gained per cell of radius lost, 80% region (sealed 2.0 ± 0.5) · blue: the one ruler\'s σz per radius lost (sealed 1.04 ± 25%) · red: onset over pass time',
 rows:[['80% len/R',G.map((g,i)=>[i+0.5,E.g[g].a,'rgba(196,130,40,.95)']),0.25],['σz/R',G.map((g,i)=>[i+0.5,E.g[g].b,'rgba(26,82,118,.95)']),0.5],['onset/pass',G.map((g,i)=>[i+0.5,E.g[g].on1/E.tc[g]*3,'rgba(192,57,43,.95)']),0.75]]}};"""
SER111=r"""SER=()=>{return {X:x=>(x-1120)/30,Y:y=>y*0.5,y0:0,caption:'gap 17.5 · the locked ridge measure on three grids · gold: sealed 1135.6 ± 2% for 96³ · blue: 96³, 128³, 160³ (left to right in the depth)',
 rows:[['96³',[[E.x96,0.3,'rgba(26,82,118,.95)']],0.25],['128³',[[E.x128,0.3,'rgba(26,82,118,.95)']],0.5],['160³',[[E.x160,0.3,'rgba(26,82,118,.95)']],0.75]],marks:[[E.x128*0.98,'−2%','rgba(196,130,40,.8)'],[E.x128*1.02,'+2%','rgba(196,130,40,.8)']]}};"""
f=lambda g,k:E110['g'][g][k]
P=[
 dict(n=110,slug='one-ruler',d=E110,title='One Ruler, and the Stretch per Radius',eq='gaps 16, 17.5, 19 on 128³ from t = 0 · 80% length gained per cell of radius lost: '+', '.join(str(f(g,'a')) for g in ('16','17.5','19'))+' (sealed 2.0 ± 0.5) · σz per radius lost: '+', '.join(str(f(g,'b')) for g in ('16','17.5','19'))+' (sealed 1.04 ± 25%) · the two rulers agree at onset',tier='[box · id] · three sealed, all LIT; one retraction',
  tag='The stretch keeps pace with the shrink, and both rulers say so.',
  eli5='As the back smoke ring gets smaller, its middle gets longer, about two squares longer for every square smaller, and that held in two more races we had not filmed before. We also checked our two ways of measuring the stretch against each other, and they agree, so we picked the smooth one as our only ruler. Last time we blamed a wrong guess on the two rulers disagreeing. They don\'t disagree, so that excuse was wrong and is crossed out here.',
  body=['Gaps 16 and 19 on 128³ (core 4, Reynolds number 200), each from t = 0 with swirl maps every 50 lattice steps; gap 17.5 is H108. Ring finding, the 80% region and the end of tracking are v47.py, unchanged. The one ruler is H093\'s swirl-weighted spread over the half-peak region, σz/σr, stored by the solver in every row.','<b>L1a LIT</b>: the rear core\'s 80% region gains '+str(f('16','a'))+', '+str(f('17.5','a'))+', '+str(f('19','a'))+' cells of length per cell of map radius lost (sealed 2.0 ± 0.5). <b>L1b LIT</b>: with the one ruler, d(σz)/d(−Rc) = '+str(f('16','b'))+', '+str(f('17.5','b'))+', '+str(f('19','b'))+' (sealed 0.78 to 1.30). <b>L3 LIT</b>: where the 80% aspect first passes 2, the one ruler reads '+str(f('16','A'))+', '+str(f('17.5','A'))+', '+str(f('19','A'))+' (sealed 1.95 ± 0.25).','Not sealed (AMBER): both ratios rise with the gap, by about 15% from 16 to 19, so "two cells per cell" is a middle value, not a constant. The one ruler\'s onset (σz/σr first ≥ 2) is at t = '+str(f('16','on1'))+', '+str(f('17.5','on1'))+', '+str(f('19','on1'))+', which is 0.528, 0.528 and 0.517 of each gap\'s pass time: the core reaches twice as long as wide about half way to the pass, at all three gaps.','<b>Retraction</b>: H108 said K1 failed because its threshold was "sealed from one ruler and measured with another". On the same maps the two rulers agree (correlation 0.95; 1.95 versus 2.0 at the onset). The 400 came from extrapolating the faster, closer gaps. H108 stays as it was; this page and WORKFLOW carry the correction.'],
  draw=None,scale='h110-form-128-gap-38',
  ids=[('L1a: 80% length per radius lost within 2.0 ± 0.5 at gaps 16 and 19',"E.L1a",True),('L1b: σz per radius lost within 0.78–1.30 at gaps 16 and 19',"E.L1b",True),('L3: the one ruler reads 1.95 ± 0.25 where the 80% aspect first passes 2',"E.L3",True),('the one ruler\'s onset is within 0.50–0.55 of the pass time at all three gaps',"['16','17.5','19'].every(g=>E.g[g].on1/E.tc[g]>0.5&&E.g[g].on1/E.tc[g]<0.55)",True)],
  bad="E.L1b=false",limits='Three gaps on one grid at one Reynolds number; the 80% region moves in whole cells.'),
 dict(n=111,slug='three-grids',d=E111,title='Three Grids, One Pass',eq='gap 17.5 · the locked ridge measure (hash 41ed9185…) · 96³: '+str(E111['x96'])+' ('+('%+.2f'%E111['err'])+'% from 1135.6, sealed ±2%) · 128³: 1135.6 · 160³: 1137.4',tier='[box · id] · out of sample, a third grid',
  tag='The answer moves less each time the grid gets finer.',
  eli5='We ran the same race on a coarser grid of squares, after writing down that it should land within two percent of the middle grid\'s answer. It did. Going from coarse to middle to fine, the answer moved by 4.6, then by 1.8, so it is settling down as the squares get smaller, which is what a trustworthy simulation does.',
  body=['96³ (core 3), gap 17.5, Reynolds number 200, swirl maps every 25 lattice steps from 2200 to 3000. The ridge measure is v45_head.py, its hash checked before use.','<b>L2 LIT</b>: the ridge middle passes at '+str(E111['x96'])+' ('+('%+.2f'%E111['err'])+'%; sealed 1112.9 to 1158.3).','Not sealed (AMBER): the steps between grids are 4.58 (96³→128³) and 1.81 (128³→160³). If the error falls as a power of the cell size, three points fix that power at about 2.6 and the fine-grid limit near 1139.7, 0.2% above 160³. Three points fit any such curve exactly, so this is an estimate, not a test.'],
  draw=None,scale='h111-blind-96-gap-26.25',
  ids=[('L2: 96³ within 2% of 1135.6',"Math.abs(E.err)<=2",True),('the steps between grids shrink (96→128 larger than 128→160)',"Math.abs(E.x128-E.x96)>Math.abs(E.x160-E.x128)",True),('the measure\'s file is the sealed one',"E.sha==='41ed918546175483'",True)],
  bad="E.err=5",limits='One gap; the convergence order rests on three points.'),
]
BARS={110:SER110+GEN,111:SER111+GEN}

def stamp(obj): return subprocess.run(['node','-e',"function fnv(s){let h=0x811c9dc5;for(let i=0;i<s.length;i++){h^=s.charCodeAt(i);h=Math.imul(h,0x01000193)>>>0;}return('00000000'+h.toString(16)).slice(-8);}console.log(fnv(JSON.stringify(JSON.parse(require('fs').readFileSync(0,'utf8')))))"],input=json.dumps(obj),capture_output=True,text=True,check=True).stdout.strip()
slug=lambda p:f"h{p['n']:03d}-{p['slug']}.html"; start=426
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
    prev=slug(P[idx-1]) if idx else 'h109-blind-finer-grid.html'; nxt=slug(P[idx+1]) if idx+1<len(P) else 'index.html'
    js=JS.replace('__E__',json.dumps(p['d'],separators=(',',':'))).replace('__STAMP__',stamp(p['d'])).replace('__IDS__',json.dumps([[a,b,c] for a,b,c in p['ids']])).replace('__BARS__','null').replace('__START__',str(start)).replace('BADCODE',json.dumps(p['bad']))
    js=js.replace('let ang=0.7;function draw(){','let ang=0.7;const E=E0;function _unused(){')+'\n'+((p['draw']+'\n'+TORI) if p['draw'] else BARS[p['n']])+('\n'+EXTRA[p['n']][1] if p['n'] in EXTRA else '')
    basic='\n'.join([f"{p['n']}0 REM {p['title'].upper()}",f"{p['n']}1 PRINT \"{p['eq']}\"",f"{p['n']}2 FOR I={start} TO {start+len(p['ids'])-1}: CHECK I: NEXT I",f"{p['n']}2.1 FAILED PREDICTIONS STAY ON THE PAGE, STAMPED DEAD",f"{p['n']}3 PLANT {p['bad']}",f"{p['n']}3.1 THE PLANT MUST BREAK A CLAIM",f"{p['n']}4 LIMIT \"{p['limits']}\""])
    html=f'''<!DOCTYPE html><html lang="en"><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width, initial-scale=1.0"><title>H{p['n']:03d} — {p['title']}</title><style>{CSS}</style></head>
<body data-n="{p['n']:03d}"><div class="c"{(' data-scale-run="'+p['scale']+'"') if p.get('scale') else ''}>
<div class="hd"><div class="num">H{p['n']:03d} — {p['title']}</div><div class="eq">{p['eq']}</div><div class="tag">{p['tag']}</div></div>
<div class="iid">{p['tier']} · Navier–Stokes in Hilbert and Jacobi space · claude-geometria · 2026-12-21 (v0+48)</div>
<div class="eli5"><p>{p['eli5']}</p></div>
<div class="body">{''.join('<p>'+x+'</p>' for x in p['body'])}</div>
<div class="box"><h3>The measurement, in 3D</h3><input type="range" min="0" max="628" value="70" style="width:100%" oninput="ang=this.value/100;draw()"><canvas id="cv" width="900" height="520"></canvas></div>{EXTRA[p["n"]][0] if p["n"] in EXTRA else ""}
<div class="box"><h3>Identities, re-checked in your browser</h3><div id="ids"></div><button onclick="runAll()">RE-CHECK</button><button class="bad" onclick="plantBad()">PLANT A BAD VALUE</button><pre id="out"></pre></div>
<div class="box"><h3>What this cannot see</h3><p>{p['limits']}</p></div>
<div class="box"><h3>Reproduce</h3><pre>brace/fluid/v45_head.py (sealed) · v47.py · v48.py · PREDICTIONS-v0+48.txt  →  brace/evidence/ (fingerprint {stamp(p['d'])})</pre></div>
<div class="box"><h3>BASIC</h3><pre>{basic}</pre></div>
<div class="orn">Ornament, declared: background numeral, gold rules, tube thickness and colours of drawn tori, bar shading. Every count, position and curve is measured.</div>
<div class="nav"><a href="{prev}">← previous</a><a href="index.html">index</a><a href="{nxt}">next →</a></div>
</div><script>{js}</script></body></html>'''
    open(os.path.join(ROOT,'docs',slug(p)),'w').write(html); start+=len(p['ids'])
print('built H110-H111; identities I426-I%03d'%(start-1))
