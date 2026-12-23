# H142-H143 (v0+65). Header kept from the template: H105-H107: the ridge measure sealed and tested blind (gap 17.5), gap 18 re-anchored, what the front ring's pull does to the ridge.
import os, json, subprocess
HERE=os.path.dirname(os.path.abspath(__file__)); BR=os.path.dirname(HERE); ROOT=os.path.dirname(BR); EV=os.path.join(BR,'evidence')
src=open(os.path.join(HERE,'build_pages.py')).read(); CSS=src.split("CSS='''")[1].split("'''")[0]; JS=src.split("JS=r'''")[1].split("'''")[0]
J=lambda n:json.load(open(os.path.join(EV,n)))












V=J('h067-v35.json'); R=V['runs']











V=J('h142-v65.json')
E142={'tight':[16.587,V['t137']['fit'],V['t26']['fit']],'wide':[16.386,16.385,V['w26']['fit']],'cpr':[24,25,26],'shifted5':V['t142']['fit'],'moves':[0.008,0.004,abs(V['S1_move'])]}
E143={'c4':[16.580,V['c4']['fit']],'c5':[17.108,V['c5']['fit']],'step18':[0.691,0.702,0.689]}
GEN=r"""function draw(){const cv=$("cv"),g=cv&&cv.getContext?cv.getContext("2d"):null;if(!g)return;const W=cv.width,H=cv.height;g.clearRect(0,0,W,H);const S=SER();
 const P=(x,y,z)=>{x-=.5;z-=.5;let X=x*Math.cos(ang)-z*Math.sin(ang),Z=x*Math.sin(ang)+z*Math.cos(ang);let Y=y*Math.cos(.4)-Z*Math.sin(.4);Z=y*Math.sin(.4)+Z*Math.cos(.4);const s=H*1.3/(Z+2.4);return[W/2+X*s*1.3,H*0.62-Y*s*1.3];};
 g.strokeStyle="rgba(74,80,96,.5)";S.rows.forEach(([lab,pts,z])=>{g.beginPath();let a=P(0,S.Y(S.y0),z),b=P(1,S.Y(S.y0),z);g.moveTo(a[0],a[1]);g.lineTo(b[0],b[1]);g.stroke();const q=P(-0.05,S.Y(S.y0),z);g.fillStyle="#4a5060";g.font="11px JetBrains Mono, monospace";g.fillText(lab,q[0]-60,q[1]);
  pts.forEach(([x,y,c])=>{for(let k=0;k<36;k++){const u=2*Math.PI*k/36,p=P(S.X(x)+0.012*Math.cos(u),S.Y(y),z+0.05*Math.sin(u));g.fillStyle=c;g.fillRect(p[0]-1.2,p[1]-1.2,2.4,2.4);}});});
 (S.marks||[]).forEach(([x,lab,c])=>{const a=P(S.X(x),S.Y(S.y0),0.15),b=P(S.X(x),S.Y(S.y0),0.85);g.strokeStyle=c;g.setLineDash([4,4]);g.beginPath();g.moveTo(a[0],a[1]);g.lineTo(b[0],b[1]);g.stroke();g.setLineDash([]);g.fillStyle=c;g.fillText(lab,b[0]+4,b[1]-4);});
 g.font="11px JetBrains Mono, monospace";g.fillStyle="#4a5060";g.fillText(S.caption,10,H-8);}"""
SER142=r"""SER=()=>{return {X:x=>(x-23.5)/3,Y:y=>(y-16.2)*1.6,y0:16.2,caption:'fitted onset (radius-20 cells) against cells per radius · red: tight box (5.33 radii) · blue: wide box (6.4 radii) · the gap is the push',
 rows:[['tight',E.cpr.map((c,i)=>[c,E.tight[i],'rgba(192,57,43,.95)']),0.35],['wide',E.cpr.map((c,i)=>[c,E.wide[i],'rgba(26,82,118,.95)']),0.65]],marks:[]}};"""
SER143=r"""SER=()=>{return {X:x=>x===128?0.3:0.65,Y:y=>(y-16.2)*0.9,y0:16.2,caption:'gap 19, fitted onset · blue: core 4 · gold: core 5 · left: 128 box (6.4 radii) · right: 154 box (7.7 radii)',
 rows:[['core 4',[[128,E.c4[0],'rgba(26,82,118,.95)'],[154,E.c4[1],'rgba(26,82,118,.95)']],0.35],['core 5',[[128,E.c5[0],'rgba(196,130,40,.95)'],[154,E.c5[1],'rgba(196,130,40,.95)']],0.65]],marks:[]}};"""
pu=lambda i:E142['tight'][i]-E142['wide'][i]
P=[
 dict(n=142,slug='the-last-suspect',d=E142,title='The Last Suspect: Resolution Jitter, Not a Trend',eq='tight 5-cell run moved 0.25 cell: %.3f vs %.3f (S1 LIT) · 26 cells a radius: tight %.3f, wide %.3f, push %.3f (S2 LIT) · pushes at 24 / 25 / 26 cells a radius: %.3f / %.3f / %.3f'%(E142['shifted5'],E142['tight'][1],E142['tight'][2],E142['wide'][2],pu(2),pu(0),pu(1),pu(2)),tier='[box · id] · two sealed, both LIT',
  tag='Every reading holds under a shift. Change the resolution by 4% and they jump by a tenth.',
  eli5='Two nearly identical smoke rings got pushed out by 0.2 and 0.1. We checked every measurement by nudging it, and every one held still. So we made the rings a little bigger on the grid, 26 squares across instead of 24 or 25, and measured again. The push came out 0.19, close to the first one. So the 0.1 ring is the odd one. But look closer: the readings themselves jump around by about a tenth whenever the grid size changes a little, even though they barely move when you nudge them. So comparing rings drawn at different grid sizes has a wobble of about 0.1 built in, and the 0.2 vs 0.1 difference is that wobble.',
  body=['Drawer checked and recorded in the seal: h137 for S1 (this run is its shifted twin); empty for the 26-cell pair. All launches went through the memory guard, which ran two small runs side by side and the rest one at a time.','<b>S1 LIT</b>: the tight 5-cell run moved a quarter cell reads %.3f against %.3f, a move of %.3f. All three readings behind the 0.20 vs 0.10 now hold under a shift (0.008, 0.004, 0.010).'%(E142['shifted5'],E142['tight'][1],E142['shifted5']-E142['tight'][1]),'<b>S2 LIT</b>: at 26 cells a radius the tight box reads %.3f and the wide %.3f: push %.3f, inside 0.10-0.20.'%(E142['tight'][2],E142['wide'][2],pu(2)),'What it shows (AMBER): against cells per radius (24, 25, 26) the tight readings run %.3f, %.3f, %.3f and the wide ones %.3f, %.3f, %.3f. Neither is smooth: steps of up to %.3f between neighbours 4%% apart in resolution, against shift moves of 0.010 or less. The fitted ruler compared across resolutions carries a jitter of about 0.1, the size of the 0.20 vs 0.10 difference. The tight-box push is positive at every resolution (0.10 to 0.21); its size is not pinned below that jitter.'%(*E142['tight'],*E142['wide'],max(abs(E142['wide'][2]-E142['wide'][1]),abs(E142['tight'][1]-E142['tight'][0])))],
  draw=None,scale='h143-r26-139-gap-45.5',
  ids=[('S1: the tight 5-cell run moves under 0.02 when shifted',"Math.abs(E.shifted5-E.tight[1])<0.02",True),('S2: the 26-cell push lies within 0.10-0.20',"(E.tight[2]-E.wide[2])>=0.10&&(E.tight[2]-E.wide[2])<=0.20",True),('the push is positive at all three resolutions',"[0,1,2].every(i=>E.tight[i]-E.wide[i]>0.05)",True),('the resolution jitter (largest neighbour step) is over 5x the largest shift move (AMBER)',"Math.max(...[0,1].flatMap(i=>[Math.abs(E.tight[i+1]-E.tight[i]),Math.abs(E.wide[i+1]-E.wide[i])]))>5*Math.max(...E.moves)",True)],
  bad="E.shifted5=16.40",limits='Three resolutions, one setup each; the jitter is read from neighbour differences, not from repeated runs at one resolution.'),
 dict(n=143,slug='the-step-at-nineteen',d=E143,title='Gap 19 in a Wider Box: the Step Holds Again',eq='gap 19, 154 box (7.7 radii): core 4 %.3f, core 5 %.3f, step %.3f vs 0.528 in the 128 box (S3 LIT, sealed within 0.03)'%(E143['c4'][1],E143['c5'][1],E143['c5'][1]-E143['c4'][1]),tier='[box · id] · one sealed, LIT',
  tag='A second gap, the same pattern: both cores drop, the step between them stays.',
  eli5='Last time we found that a bigger room makes both smoke rings start stretching sooner, by the same amount, so the gap between them stays the same. That was at one distance between the rings. Now we tried a second distance. Same thing: both moved down by about 0.14, and the gap between thin and fat stayed 0.53 to 0.54. So the shape of our curve doesn\'t depend on the room at two places now, not just one.',
  body=['Drawer checked and recorded in the seal: empty for both. Two new runs: radius 20, core 4 and core 5, gap 19 (d0 38), Re 200, in a 154 box, one at a time under the memory guard (the guard\'s process parser crashed once on its own peak logger\'s pgrep line, killing the queued core-4 launch; fixed, known-bad added, relaunched).','<b>S3 LIT</b>: core 4 reads %.3f (128 box: 16.580), core 5 %.3f (17.108); step %.3f against 0.528.'%(E143['c4'][1],E143['c5'][1],E143['c5'][1]-E143['c4'][1]),'What it shows (AMBER): at gap 19 the wider box moves both cores by %.3f and %.3f, more than at gap 18 (0.088 and 0.077), and the step moves %.3f. With gap 18 (0.691 / 0.702 / 0.689 over three boxes), the step is box-free at two gaps.'%(16.580-E143['c4'][1],17.108-E143['c5'][1],(E143['c5'][1]-E143['c4'][1])-0.528)],
  draw=None,scale='h144-core4-154-gap-38',
  ids=[('S3: the step at gap 19 in the 154 box within 0.03 of 0.528',"Math.abs((E.c5[1]-E.c4[1])-0.528)<=0.03",True),('both cores move down in the wider box',"E.c4[1]<E.c4[0]&&E.c5[1]<E.c5[0]",True),('the two cores move within 0.03 of each other',"Math.abs((E.c4[0]-E.c4[1])-(E.c5[0]-E.c5[1]))<0.03",True)],
  bad="E.c5[1]=17.10",limits='Two box widths at gap 19 (gap 18 has three). Gaps 17.5, 18.25, 18.5 and 21 were run in the 128 box only.'),
]
BARS={142:SER142+GEN,143:SER143+GEN}







def stamp(obj): return subprocess.run(['node','-e',"function fnv(s){let h=0x811c9dc5;for(let i=0;i<s.length;i++){h^=s.charCodeAt(i);h=Math.imul(h,0x01000193)>>>0;}return('00000000'+h.toString(16)).slice(-8);}console.log(fnv(JSON.stringify(JSON.parse(require('fs').readFileSync(0,'utf8')))))"],input=json.dumps(obj),capture_output=True,text=True,check=True).stdout.strip()
slug=lambda p:f"h{p['n']:03d}-{p['slug']}.html"; start=543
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
    prev=slug(P[idx-1]) if idx else 'h141-the-step-at-nine.html'; nxt=slug(P[idx+1]) if idx+1<len(P) else 'index.html'
    js=JS.replace('__E__',json.dumps(p['d'],separators=(',',':'))).replace('__STAMP__',stamp(p['d'])).replace('__IDS__',json.dumps([[a,b,c] for a,b,c in p['ids']])).replace('__BARS__','null').replace('__START__',str(start)).replace('BADCODE',json.dumps(p['bad']))
    js=js.replace('let ang=0.7;function draw(){','let ang=0.7;const E=E0;function _unused(){')+'\n'+((p['draw']+'\n'+TORI) if p['draw'] else BARS[p['n']])+('\n'+EXTRA[p['n']][1] if p['n'] in EXTRA else '')
    basic='\n'.join([f"{p['n']}0 REM {p['title'].upper()}",f"{p['n']}1 PRINT \"{p['eq']}\"",f"{p['n']}2 FOR I={start} TO {start+len(p['ids'])-1}: CHECK I: NEXT I",f"{p['n']}2.1 FAILED PREDICTIONS STAY ON THE PAGE, STAMPED DEAD",f"{p['n']}3 PLANT {p['bad']}",f"{p['n']}3.1 THE PLANT MUST BREAK A CLAIM",f"{p['n']}4 LIMIT \"{p['limits']}\""])
    html=f'''<!DOCTYPE html><html lang="en"><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width, initial-scale=1.0"><title>H{p['n']:03d} — {p['title']}</title><style>{CSS}</style></head>
<body data-n="{p['n']:03d}"><div class="c"{(' data-scale-run="'+p['scale']+'"') if p.get('scale') else ''}>
<div class="hd"><div class="num">H{p['n']:03d} — {p['title']}</div><div class="eq">{p['eq']}</div><div class="tag">{p['tag']}</div></div>
<div class="iid">{p['tier']} · Navier–Stokes in Hilbert and Jacobi space · claude-geometria · 2026-12-23 (v0+65)</div>
<div class="eli5"><p>{p['eli5']}</p></div>
<div class="body">{''.join('<p>'+x+'</p>' for x in p['body'])}</div>
<div class="box"><h3>The measurement, in 3D</h3><input type="range" min="0" max="628" value="70" style="width:100%" oninput="ang=this.value/100;draw()"><canvas id="cv" width="900" height="520"></canvas></div>{EXTRA[p["n"]][0] if p["n"] in EXTRA else ""}
<div class="box"><h3>Identities, re-checked in your browser</h3><div id="ids"></div><button onclick="runAll()">RE-CHECK</button><button class="bad" onclick="plantBad()">PLANT A BAD VALUE</button><pre id="out"></pre></div>
<div class="box"><h3>What this cannot see</h3><p>{p['limits']}</p></div>
<div class="box"><h3>Reproduce</h3><pre>brace/fluid/v45_head.py (sealed) · v47.py · v49.py · onset.py · v57_fit.py · v65.py · tools/launch.py · tools/drawer.py --seal · PREDICTIONS-v0+65.txt  →  brace/evidence/ (fingerprint {stamp(p['d'])})</pre></div>
<div class="box"><h3>BASIC</h3><pre>{basic}</pre></div>
<div class="orn">Ornament, declared: background numeral, gold rules, tube thickness and colours of drawn tori, bar shading. Every count, position and curve is measured.</div>
<div class="nav"><a href="{prev}">← previous</a><a href="index.html">index</a><a href="{nxt}">next →</a></div>
</div><script>{js}</script></body></html>'''
    open(os.path.join(ROOT,'docs',slug(p)),'w').write(html); start+=len(p['ids'])
print('built H142-H143; identities I543-I%03d'%(start-1))
