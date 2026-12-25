# H156-H157 (v0+72). Header kept from the template: H105-H107: the ridge measure sealed and tested blind (gap 17.5), gap 18 re-anchored, what the front ring's pull does to the ridge.
import os, json, subprocess
HERE=os.path.dirname(os.path.abspath(__file__)); BR=os.path.dirname(HERE); ROOT=os.path.dirname(BR); EV=os.path.join(BR,'evidence')
src=open(os.path.join(HERE,'build_pages.py')).read(); CSS=src.split("CSS='''")[1].split("'''")[0]; JS=src.split("JS=r'''")[1].split("'''")[0]
J=lambda n:json.load(open(os.path.join(EV,n)))












V=J('h067-v35.json'); R=V['runs']











V=J('h156-v72.json'); S=lambda b:'LIT' if b else 'DEAD'
e,o,c4,c5=V['e'],V['o'],V['c4'],V['c5']
E156={'e':e['c'],'o':o['c'],'gap':V['T1_gap'],'fgap':V['autofrac_gap'],'axe':e['axis_mean'],'axo':o['axis_mean']}
E157={'c4':c4['c'],'c5':c5['c'],'st':V['steps']}
GEN=r"""function draw(){const cv=$("cv"),g=cv&&cv.getContext?cv.getContext("2d"):null;if(!g)return;const W=cv.width,H=cv.height;g.clearRect(0,0,W,H);const S=SER();
 const P=(x,y,z)=>{x-=.5;z-=.5;let X=x*Math.cos(ang)-z*Math.sin(ang),Z=x*Math.sin(ang)+z*Math.cos(ang);let Y=y*Math.cos(.4)-Z*Math.sin(.4);Z=y*Math.sin(.4)+Z*Math.cos(.4);const s=H*1.3/(Z+2.4);return[W/2+X*s*1.3,H*0.62-Y*s*1.3];};
 g.strokeStyle="rgba(74,80,96,.5)";S.rows.forEach(([lab,pts,z])=>{g.beginPath();let a=P(0,S.Y(S.y0),z),b=P(1,S.Y(S.y0),z);g.moveTo(a[0],a[1]);g.lineTo(b[0],b[1]);g.stroke();const q=P(-0.05,S.Y(S.y0),z);g.fillStyle="#4a5060";g.font="11px JetBrains Mono, monospace";g.fillText(lab,q[0]-60,q[1]);
  pts.forEach(([x,y,c])=>{for(let k=0;k<36;k++){const u=2*Math.PI*k/36,p=P(S.X(x)+0.012*Math.cos(u),S.Y(y),z+0.05*Math.sin(u));g.fillStyle=c;g.fillRect(p[0]-1.2,p[1]-1.2,2.4,2.4);}});});
 (S.marks||[]).forEach(([x,lab,c])=>{const a=P(S.X(x),S.Y(S.y0),0.15),b=P(S.X(x),S.Y(S.y0),0.85);g.strokeStyle=c;g.setLineDash([4,4]);g.beginPath();g.moveTo(a[0],a[1]);g.lineTo(b[0],b[1]);g.stroke();g.setLineDash([]);g.fillStyle=c;g.fillText(lab,b[0]+4,b[1]-4);});
 g.font="11px JetBrains Mono, monospace";g.fillStyle="#4a5060";g.fillText(S.caption,10,H-8);}"""
SER156=r"""SER=()=>{return {X:x=>x,Y:y=>(y-16.15)*2.2,y0:16.15,caption:'radius 25, gap 43.75 · front: even 160 box · back: odd 161 box · four fixed centres rounded (gold), fractional (blue), centred on the measured axis (red)',
 rows:[['even 160',[...[6,7,8,9].map((i,j)=>[0.05+0.07*j,E.e[i],'rgba(196,130,40,.95)']),...[0,1,2,3].map((i,j)=>[0.38+0.07*j,E.e[i],'rgba(26,82,118,.95)']),[0.75,E.e[4],'rgba(192,57,43,.95)'],[0.85,E.e[5],'rgba(130,40,200,.95)']],0.35],
  ['odd 161',[...[6,7,8,9].map((i,j)=>[0.05+0.07*j,E.o[i],'rgba(196,130,40,.95)']),...[0,1,2,3].map((i,j)=>[0.38+0.07*j,E.o[i],'rgba(26,82,118,.95)']),[0.75,E.o[4],'rgba(192,57,43,.95)'],[0.85,E.o[5],'rgba(130,40,200,.95)']],0.65]],marks:[]}};"""
SER157=r"""SER=()=>{return {X:x=>x,Y:y=>(y-0.5)*6,y0:0.5,caption:'128 box, gap 18.5: core 5 minus core 4, read from ten analysers · gold: four fixed centres rounded · blue: fractional · red: centred',
 rows:[['step',[...[6,7,8,9].map((i,j)=>[0.05+0.07*j,E.st[i],'rgba(196,130,40,.95)']),...[0,1,2,3].map((i,j)=>[0.38+0.07*j,E.st[i],'rgba(26,82,118,.95)']),[0.75,E.st[4],'rgba(192,57,43,.95)'],[0.85,E.st[5],'rgba(130,40,200,.95)']],0.5]],marks:[]}};"""
sp=lambda v:max(v)-min(v)
P=[
 dict(n=156,slug='centring',d=E156,title='Centring the Ruler',eq='analyser centred on the measured axis: even %.4f, odd %.4f, apart %.4f (T1 %s, sealed within 0.03) · fractional bins, four fixed centres on the even run: span %.4f (T2 %s, sealed under 0.02; rounded 0.078)'%(e['c'][4],o['c'][4],abs(V['T1_gap']),S(V['T1']),V['T2_span'],S(V['T2'])),tier='[box · id] · two sealed: %s, %s'%(S(V['T1']),S(V['T2'])),
  tag='Centred alone, even and odd stay 0.07 apart. Centred with fractional bins, they come within 0.013, unsealed.',eli5='We tried two fixes for our wobbly ruler. Fix one: find the exact middle of the smoke ring every time and measure from there. Fix two: when a square sits between two distance marks, split it between them instead of rounding to the nearer mark. We bet fix one alone would make the even and odd boxes agree. It did not: they stayed 0.07 apart. We bet fix two alone would stop the answer moving when we move the ruler. It cut the movement roughly in half, not enough to win the bet. But with both fixes together, even and odd came out only 0.013 apart, for the first time inside our bar. We did not bet on that combination beforehand, so it counts as a lead, not a result, until we test it fresh.',body=['Drawer checked and recorded in the seal. Two new analyser options (extra analysers only; the main one is unchanged): auto, centred each step on the rings\' axis from the vorticity-magnitude centroid; cic, each cell\'s swirl split between its two nearest radius bins. Smoke tests: auto finds a ring placed at (24, 24) there and, as the known-bad, one placed at (24.75, 24.5) there too. Each run carried ten analysers: four fixed centres with fractional bins, auto, auto with fractional bins, and the four fixed centres rounded. Controls: the main readings reproduce h155 and h150 bit for bit; the rounded default centre equals the main one.','<b>T1 %s</b>: centred (rounded bins), even %.4f and odd %.4f, apart %.4f. The measured axis is exactly where each ring was placed (%.1f even, %.1f odd), so this centred analyser is the same as v0+69\'s ANA_SHIFT=0.5, and the readings repeat h152 and h154 exactly. That was knowable before sealing: the drawer listed both runs. I sealed it anyway; it is recorded here as my miss.'%(S(V['T1']),e['c'][4],o['c'][4],abs(V['T1_gap']),e['axis_mean'][0],o['axis_mean'][0]),'<b>T2 %s</b>: fractional bins, four fixed centres on the even run: %s, span %.4f against 0.078 rounded. On the odd run: span %.4f against %.4f.'%(S(V['T2']),', '.join('%.4f'%x for x in e['c'][0:4]),V['T2_span'],V['frac_span_o'],V['rounded_span_o']),'<b>Not sealed</b>: centred <i>and</i> fractional, even %.4f and odd %.4f, apart %.4f: the first reading of this ring that puts the two boxes within 0.03. It is one ring at one gap, found after the runs, so it is AMBER until a fresh sealed test repeats it.'%(e['c'][5],o['c'][5],abs(V['autofrac_gap']))],
  draw=None,scale='h156-r25-160-gap-43.75-multi',
  ids=[('T1: centred, even and odd within 0.03',"Math.abs(E.e[4]-E.o[4])<=0.03",V['T1']),('T2: fractional bins, four fixed centres on the even run span under 0.02',"Math.max(...E.e.slice(0,4))-Math.min(...E.e.slice(0,4))<0.02",V['T2']),('fractional bins at least halve the even run\'s four-centre span (0.078)',"Math.max(...E.e.slice(0,4))-Math.min(...E.e.slice(0,4))<=0.039",sp(e['c'][0:4])<=0.039),('centred with fractional bins (not sealed): even and odd within 0.03',"Math.abs(E.e[5]-E.o[5])<=0.03",abs(V['autofrac_gap'])<=0.03),('the measured axis is the ring\'s placed axis (80 even, 80.5 odd) to 0.01 cell',"Math.abs(E.axe[0]-80)<0.01&&Math.abs(E.axo[0]-80.5)<0.01",abs(e['axis_mean'][0]-80)<0.01 and abs(o['axis_mean'][0]-80.5)<0.01)],
  bad="E.axe[0]=80.5",limits='One ring size and gap. Centring is done in x and y from the whole field\'s vorticity, so it assumes both rings share one axis (they do here, by construction).'),
 dict(n=157,slug='the-steps-too',d=E157,title='The Steps Move Too',eq='128 box, gap 18.5, core 5 minus core 4 from four fixed rounded centres: %s, span %.4f (T3 %s, sealed under 0.02) · core 4 moves %.4f, core 5 %.4f · fractional bins: span %.4f'%(', '.join('%.4f'%x for x in V['steps'][6:10]),V['T3_span'],S(V['T3']),V['core4_span'],V['core5_span'],sp(V['steps'][0:4])),tier='[box · id] · one sealed: %s'%S(V['T3']),
  tag='The analyser\'s error does not cancel in a step: core 4 moves six times as much as core 5.',
  eli5='We hoped that when we subtract one ring size\'s answer from another\'s, the ruler\'s wobble would cancel out, because both rings sit in the same spot. It doesn\'t. Moving the ruler changes the thin ring\'s answer by about 0.10 but the fat ring\'s by only 0.015, so the difference between them moves by 0.09. The fat ring is wide enough that the ruler\'s spot hardly matters; the thin ring is not. Splitting cells between bins instead of rounding them cuts that wobble to 0.03.',
  body=['Drawer checked and recorded in the seal: h124 (plain) and h127 (moved in z) for both cores. Two 128³ runs, radius 20, gap 18.5, cores 4 and 5, each carrying ten analysers. Controls: each run\'s main reading reproduces h124 bit for bit (every radius at every step), and the extra analyser at the default centre equals the main one.','<b>T3 %s</b>: the step from the four fixed rounded centres reads %s: span %.4f. Core 4 alone moves %.4f across those centres, core 5 %.4f.'%(S(V['T3']),', '.join('%.4f'%x for x in V['steps'][6:10]),V['T3_span'],V['core4_span'],V['core5_span']),'With fractional bins the step reads %s (span %.4f); centred on the measured axis, %.4f rounded and %.4f fractional. The sealed v0+67 step here (0.527) is the default centre, rounded: the lowest of the ten.'%(', '.join('%.4f'%x for x in V['steps'][0:4]),sp(V['steps'][0:4]),V['steps'][4],V['steps'][5]),'What it shows (AMBER): the steps carry the analyser\'s error too, mostly through the thinner core. The v0+71 band (H155) left the steps out on the guess that the error cancels; it does not, so G1, F1, P3 and Q3 need a band of their own: about ±0.045 (half this span).'],
  draw=None,scale='h156-core4-128-gap-37-multi',
  ids=[('T3: the step from four fixed rounded centres spans under 0.02',"Math.max(...E.st.slice(6,10))-Math.min(...E.st.slice(6,10))<0.02",V['T3']),('core 4 moves over five times as much as core 5 across those centres',"(Math.max(...E.c4.slice(6,10))-Math.min(...E.c4.slice(6,10)))>5*(Math.max(...E.c5.slice(6,10))-Math.min(...E.c5.slice(6,10)))",V['core4_span']>5*V['core5_span']),('the default centre (rounded) gives the lowest step of the ten',"E.st[6]===Math.min(...E.st)",V['steps'][6]==min(V['steps']))],
  bad="E.c5[7]=E.c5[6]+0.09",limits='One core pair at one gap in one box.'),
]
BARS={156:SER156+GEN,157:SER157+GEN}
def stamp(obj): return subprocess.run(['node','-e',"function fnv(s){let h=0x811c9dc5;for(let i=0;i<s.length;i++){h^=s.charCodeAt(i);h=Math.imul(h,0x01000193)>>>0;}return('00000000'+h.toString(16)).slice(-8);}console.log(fnv(JSON.stringify(JSON.parse(require('fs').readFileSync(0,'utf8')))))"],input=json.dumps(obj),capture_output=True,text=True,check=True).stdout.strip()
slug=lambda p:f"h{p['n']:03d}-{p['slug']}.html"; start=594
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
    prev=slug(P[idx-1]) if idx else 'h155-the-band.html'; nxt=slug(P[idx+1]) if idx+1<len(P) else 'index.html'
    js=JS.replace('__E__',json.dumps(p['d'],separators=(',',':'))).replace('__STAMP__',stamp(p['d'])).replace('__IDS__',json.dumps([[a,b,c] for a,b,c in p['ids']])).replace('__BARS__','null').replace('__START__',str(start)).replace('BADCODE',json.dumps(p['bad']))
    js=js.replace('let ang=0.7;function draw(){','let ang=0.7;const E=E0;function _unused(){')+'\n'+((p['draw']+'\n'+TORI) if p['draw'] else BARS[p['n']])+('\n'+EXTRA[p['n']][1] if p['n'] in EXTRA else '')
    basic='\n'.join([f"{p['n']}0 REM {p['title'].upper()}",f"{p['n']}1 PRINT \"{p['eq']}\"",f"{p['n']}2 FOR I={start} TO {start+len(p['ids'])-1}: CHECK I: NEXT I",f"{p['n']}2.1 FAILED PREDICTIONS STAY ON THE PAGE, STAMPED DEAD",f"{p['n']}3 PLANT {p['bad']}",f"{p['n']}3.1 THE PLANT MUST BREAK A CLAIM",f"{p['n']}4 LIMIT \"{p['limits']}\""])
    html=f'''<!DOCTYPE html><html lang="en"><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width, initial-scale=1.0"><title>H{p['n']:03d} — {p['title']}</title><style>{CSS}</style></head>
<body data-n="{p['n']:03d}"><div class="c"{(' data-scale-run="'+p['scale']+'"') if p.get('scale') else ''}>
<div class="hd"><div class="num">H{p['n']:03d} — {p['title']}</div><div class="eq">{p['eq']}</div><div class="tag">{p['tag']}</div></div>
<div class="iid">{p['tier']} · Navier–Stokes in Hilbert and Jacobi space · claude-geometria · 2026-12-24 (v0+72)</div>
<div class="eli5"><p>{p['eli5']}</p></div>
<div class="body">{''.join('<p>'+x+'</p>' for x in p['body'])}</div>
<div class="box"><h3>The measurement, in 3D</h3><input type="range" min="0" max="628" value="70" style="width:100%" oninput="ang=this.value/100;draw()"><canvas id="cv" width="900" height="520"></canvas></div>{EXTRA[p["n"]][0] if p["n"] in EXTRA else ""}
<div class="box"><h3>Identities, re-checked in your browser</h3><div id="ids"></div><button onclick="runAll()">RE-CHECK</button><button class="bad" onclick="plantBad()">PLANT A BAD VALUE</button><pre id="out"></pre></div>
<div class="box"><h3>What this cannot see</h3><p>{p['limits']}</p></div>
<div class="box"><h3>Reproduce</h3><pre>brace/fluid/v45_head.py (sealed) · v47.py · v49.py · onset.py · v57_fit.py · v72.py · bandnote.py · v66_rulers.py · tools/launch.py · tools/drawer.py --seal · PREDICTIONS-v0+72.txt  →  brace/evidence/ (fingerprint {stamp(p['d'])})</pre></div>
<div class="box"><h3>BASIC</h3><pre>{basic}</pre></div>
<div class="orn">Ornament, declared: background numeral, gold rules, tube thickness and colours of drawn tori, bar shading. Every count, position and curve is measured.</div>
<div class="nav"><a href="{prev}">← previous</a><a href="index.html">index</a><a href="{nxt}">next →</a></div>
</div><script>{js}</script></body></html>'''
    open(os.path.join(ROOT,'docs',slug(p)),'w').write(html); start+=len(p['ids'])
print('built H156-H157; identities I594-I%03d'%(start-1))
