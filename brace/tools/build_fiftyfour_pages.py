# H158-H159 (v0+73). Header kept from the template: H105-H107: the ridge measure sealed and tested blind (gap 17.5), gap 18 re-anchored, what the front ring's pull does to the ridge.
import os, json, subprocess
HERE=os.path.dirname(os.path.abspath(__file__)); BR=os.path.dirname(HERE); ROOT=os.path.dirname(BR); EV=os.path.join(BR,'evidence')
src=open(os.path.join(HERE,'build_pages.py')).read(); CSS=src.split("CSS='''")[1].split("'''")[0]; JS=src.split("JS=r'''")[1].split("'''")[0]
J=lambda n:json.load(open(os.path.join(EV,n)))












V=J('h067-v35.json'); R=V['runs']











V=J('h157-v73.json'); SB=J('h157-v73-stepband.json'); S=lambda b:'LIT' if b else 'DEAD'
rr=V['reread']; e,o=V['e'],V['o']
E158={'e':[e['legacy'],e['centred']],'o':[o['legacy'],o['centred']],'p25':[rr['h156-r25-160-gap-43.75-multi']['legacy'],rr['h156-r25-161-gap-43.75-multi']['legacy'],rr['h156-r25-160-gap-43.75-multi']['centred'],rr['h156-r25-161-gap-43.75-multi']['centred']],'band':V['band_centred']}
E159={'bets':[[b['turn'],b['bet'],b['miss'],b['bar'],b['was'],b['now']] for b in SB['bets']],'u':SB['u'],'step_c':V['step_centred'],'step_l':V['step_legacy']}
GEN=r"""function draw(){const cv=$("cv"),g=cv&&cv.getContext?cv.getContext("2d"):null;if(!g)return;const W=cv.width,H=cv.height;g.clearRect(0,0,W,H);const S=SER();
 const P=(x,y,z)=>{x-=.5;z-=.5;let X=x*Math.cos(ang)-z*Math.sin(ang),Z=x*Math.sin(ang)+z*Math.cos(ang);let Y=y*Math.cos(.4)-Z*Math.sin(.4);Z=y*Math.sin(.4)+Z*Math.cos(.4);const s=H*1.3/(Z+2.4);return[W/2+X*s*1.3,H*0.62-Y*s*1.3];};
 g.strokeStyle="rgba(74,80,96,.5)";S.rows.forEach(([lab,pts,z])=>{g.beginPath();let a=P(0,S.Y(S.y0),z),b=P(1,S.Y(S.y0),z);g.moveTo(a[0],a[1]);g.lineTo(b[0],b[1]);g.stroke();const q=P(-0.05,S.Y(S.y0),z);g.fillStyle="#4a5060";g.font="11px JetBrains Mono, monospace";g.fillText(lab,q[0]-60,q[1]);
  pts.forEach(([x,y,c])=>{for(let k=0;k<36;k++){const u=2*Math.PI*k/36,p=P(S.X(x)+0.012*Math.cos(u),S.Y(y),z+0.05*Math.sin(u));g.fillStyle=c;g.fillRect(p[0]-1.2,p[1]-1.2,2.4,2.4);}});});
 (S.marks||[]).forEach(([x,lab,c])=>{const a=P(S.X(x),S.Y(S.y0),0.15),b=P(S.X(x),S.Y(S.y0),0.85);g.strokeStyle=c;g.setLineDash([4,4]);g.beginPath();g.moveTo(a[0],a[1]);g.lineTo(b[0],b[1]);g.stroke();g.setLineDash([]);g.fillStyle=c;g.fillText(lab,b[0]+4,b[1]-4);});
 g.font="11px JetBrains Mono, monospace";g.fillStyle="#4a5060";g.fillText(S.caption,10,H-8);}"""
SER158=r"""SER=()=>{return {X:x=>x,Y:y=>(y-16.2)*3,y0:16.2,caption:'front: radius 24 (154 even, 155 odd) · back: radius 25 (160 even, 161 odd) · gold: the legacy reading · red: centred with fractional bins',
 rows:[['radius 24',[[0.15,E.e[0],'rgba(196,130,40,.95)'],[0.3,E.o[0],'rgba(196,130,40,.95)'],[0.6,E.e[1],'rgba(192,57,43,.95)'],[0.75,E.o[1],'rgba(192,57,43,.95)']],0.35],['radius 25',[[0.15,E.p25[0],'rgba(196,130,40,.95)'],[0.3,E.p25[1],'rgba(196,130,40,.95)'],[0.6,E.p25[2],'rgba(192,57,43,.95)'],[0.75,E.p25[3],'rgba(192,57,43,.95)']],0.65]],marks:[]}};"""
SER159=r"""SER=()=>{return {X:x=>x,Y:y=>y*8+0.1,y0:-0.0125,caption:'the four step bets: how far each step missed its target (front) against its bar (back) · gold: sealed LIT · blue: sealed DEAD · a band of 0.045 now round each',
 rows:[['miss',E.bets.map((b,i)=>[(i+0.5)/4,b[2],b[4]==='LIT'?'rgba(196,130,40,.95)':'rgba(26,82,118,.95)']),0.35],['bar',E.bets.map((b,i)=>[(i+0.5)/4,b[3],'rgba(74,80,96,.8)']),0.65]],marks:[]}};"""
P=[
 dict(n=158,slug='a-ring-it-had-not-seen',d=E158,title='A Ring It Had Not Seen',eq='radius 24, centred with fractional bins: even 154 %.4f, odd 155 %.4f, apart %.4f (U1 %s, sealed within 0.03) · legacy reading: %.4f and %.4f, apart %.4f (U2 %s, sealed 0.08+)'%(e['centred'],o['centred'],abs(V['U1_gap']),S(V['U1']),e['legacy'],o['legacy'],abs(V['U2_gap']),S(V['U2'])),tier='[box · id] · two sealed: %s, %s'%(S(V['U1']),S(V['U2'])),
  tag='Sealed first and tried on a new ring, the centred reading with fractional bins closes the even-odd gap: 0.150 becomes 0.008.',
  eli5='Last time, two fixes to our ruler together made the even and odd boxes agree, but we had not bet on it first, so it was only a lead. This time we bet first and tried it on a smoke ring of a different size, in two boxes it had never been measured in. With the old ruler the two boxes disagreed by 0.150, the biggest gap yet. With the fixed ruler they came out 0.008 apart. The even-versus-odd difference we chased for six rounds was the ruler, not the smoke.',
  body=['Drawer checked and recorded in the seal: 154 matched h135 and h147 (default analyser only); 155 empty. Before sealing I checked that neither box had any run with the centred or fractional analysers (v0+72\'s T1 had been answerable from runs on file; this one was not). Two runs, radius 24, core 4.8, gap 42, 3800 steps, ten analysers each. Control: the 154 run reproduces h147 bit for bit.','<b>U2 %s</b>: the legacy reading (fixed centre, rounded bins) puts even 154 at %.4f and odd 155 at %.4f: %.4f apart, the widest parity gap measured. <b>U1 %s</b>: centred on the measured axis with fractional bins, %.4f and %.4f: %.4f apart.'%(S(V['U2']),e['legacy'],o['legacy'],abs(V['U2_gap']),S(V['U1']),e['centred'],o['centred'],abs(V['U1_gap'])),'Recommendation 2: reading.py now gives the reading under fixed names, legacy() and centred(), with a self-test in the pre-commit hook. Every run on file with the centred analyser, read both ways: %s. Even-odd gap, legacy then centred: radius 25 %.4f then %.4f; radius 24 %.4f then %.4f.'%('; '.join('%s %.4f / %.4f'%(n.replace('-multi',''),v['legacy'],v['centred']) for n,v in rr.items()),V['pairs'][0]['legacy_gap'],V['pairs'][0]['centred_gap'],V['pairs'][1]['legacy_gap'],V['pairs'][1]['centred_gap']),'What it shows (AMBER): the even-odd split (H148, \"parity is the switch\") was almost all in the analyser. The old bets cannot be re-judged on the new reading (they predicted legacy values, and most of their runs have no centred analyser); what carries over is the band. The legacy parity gaps give ±0.075 again (half of 0.150); the centred reading\'s even-odd gaps give ±%.4f, a lower bound, since its spread over shifted placements is not yet measured. Also changed by the new reading: radius 25 and radius 24, the same level on the legacy reading (16.385 / 16.386, v0+67), sit 0.03 apart centred (about 16.308 against 16.276).'%V['band_centred']],
  draw=None,scale='h157-r24s-154-gap-42-multi',
  ids=[('U1: centred + fractional, even and odd within 0.03',"Math.abs(E.e[1]-E.o[1])<=0.03",V['U1']),('U2: legacy reading, even and odd apart by 0.08 or more',"Math.abs(E.e[0]-E.o[0])>=0.08",V['U2']),('the radius-25 pair (v0+72) also sits within 0.03 centred',"Math.abs(E.p25[2]-E.p25[3])<=0.03",abs(E158['p25'][2]-E158['p25'][3])<=0.03),('centred shrinks the gap over five times at both radii',"Math.abs(E.e[1]-E.o[1])*5<Math.abs(E.e[0]-E.o[0])&&Math.abs(E.p25[2]-E.p25[3])*5<Math.abs(E.p25[0]-E.p25[1])",True)],
  bad="E.o[1]=E.o[0]",limits='Two ring sizes, one gap each; the centred reading\'s spread over shifted ring placements is not measured.'),
 dict(n=159,slug='the-step-band',d=E159,title='The Step Band',eq='the four step bets since v0+66 with a ±%.3f band: LIT to can\'t tell: %s · DEAD to can\'t tell: %s · still DEAD: %s'%(SB['u'],', '.join(SB['lit_to_cant']),', '.join(SB['dead_to_cant']),', '.join(SB['dead_stays'])),tier='[id] · no runs, a re-reading',
  tag='Two step passes and one step fail become can\'t tell; F1 still fails.',
  eli5='We also measure the gap between a thin ring and a fat ring. Last time we found that our ruler\'s wobble gets into that gap too, by up to 0.09. So we put a wobble band of 0.045 round each of the four old bets about these gaps. Two passes and one fail are now "we can\'t tell". One fail, F1, missed by so much that it still fails.',
  body=['No runs. v73_stepband.py puts ±0.045 (half the 0.0912 span one step showed across four analyser centres, H157) round each sealed step since v0+66, read on four places; LIT only if the whole band sits inside the bar, DEAD only if it sits outside.','LIT to can\'t tell: <b>%s</b>. DEAD to can\'t tell: <b>%s</b>. Still DEAD: <b>%s</b>.'%(', '.join(SB['lit_to_cant']),', '.join(SB['dead_to_cant']),', '.join(SB['dead_stays'])),'Each of the four pages (h145, h147, h149, h151) now ends with a dated v0+73 note giving its bet\'s verdict under the band, declared in docs/APPENDED.txt; with the note removed each page equals main.','On the centred reading the 128-box step at gap 18.5 is %.4f, against %.4f on the legacy one.'%(V['step_centred'],V['step_legacy'])],
  draw=None,scale='h156-core4-128-gap-37-multi',
  ids=[('no step bet stays LIT under the band',"E.bets.every(b=>b[5]!=='LIT')",all(b['now']!='LIT' for b in SB['bets'])),('F1 alone stays DEAD',"E.bets.filter(b=>b[5]==='DEAD').length===1&&E.bets.find(b=>b[5]==='DEAD')[1]==='F1'",SB['dead_stays']==['F1'])],
  bad="E.bets[0][5]='LIT'",limits='Four step bets since v0+66; one band from one core pair.'),
]
BARS={158:SER158+GEN,159:SER159+GEN}
def stamp(obj): return subprocess.run(['node','-e',"function fnv(s){let h=0x811c9dc5;for(let i=0;i<s.length;i++){h^=s.charCodeAt(i);h=Math.imul(h,0x01000193)>>>0;}return('00000000'+h.toString(16)).slice(-8);}console.log(fnv(JSON.stringify(JSON.parse(require('fs').readFileSync(0,'utf8')))))"],input=json.dumps(obj),capture_output=True,text=True,check=True).stdout.strip()
slug=lambda p:f"h{p['n']:03d}-{p['slug']}.html"; start=602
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
    prev=slug(P[idx-1]) if idx else 'h157-the-steps-too.html'; nxt=slug(P[idx+1]) if idx+1<len(P) else 'index.html'
    js=JS.replace('__E__',json.dumps(p['d'],separators=(',',':'))).replace('__STAMP__',stamp(p['d'])).replace('__IDS__',json.dumps([[a,b,c] for a,b,c in p['ids']])).replace('__BARS__','null').replace('__START__',str(start)).replace('BADCODE',json.dumps(p['bad']))
    js=js.replace('let ang=0.7;function draw(){','let ang=0.7;const E=E0;function _unused(){')+'\n'+((p['draw']+'\n'+TORI) if p['draw'] else BARS[p['n']])+('\n'+EXTRA[p['n']][1] if p['n'] in EXTRA else '')
    basic='\n'.join([f"{p['n']}0 REM {p['title'].upper()}",f"{p['n']}1 PRINT \"{p['eq']}\"",f"{p['n']}2 FOR I={start} TO {start+len(p['ids'])-1}: CHECK I: NEXT I",f"{p['n']}2.1 FAILED PREDICTIONS STAY ON THE PAGE, STAMPED DEAD",f"{p['n']}3 PLANT {p['bad']}",f"{p['n']}3.1 THE PLANT MUST BREAK A CLAIM",f"{p['n']}4 LIMIT \"{p['limits']}\""])
    html=f'''<!DOCTYPE html><html lang="en"><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width, initial-scale=1.0"><title>H{p['n']:03d} — {p['title']}</title><style>{CSS}</style></head>
<body data-n="{p['n']:03d}"><div class="c"{(' data-scale-run="'+p['scale']+'"') if p.get('scale') else ''}>
<div class="hd"><div class="num">H{p['n']:03d} — {p['title']}</div><div class="eq">{p['eq']}</div><div class="tag">{p['tag']}</div></div>
<div class="iid">{p['tier']} · Navier–Stokes in Hilbert and Jacobi space · claude-geometria · 2026-12-25 (v0+73)</div>
<div class="eli5"><p>{p['eli5']}</p></div>
<div class="body">{''.join('<p>'+x+'</p>' for x in p['body'])}</div>
<div class="box"><h3>The measurement, in 3D</h3><input type="range" min="0" max="628" value="70" style="width:100%" oninput="ang=this.value/100;draw()"><canvas id="cv" width="900" height="520"></canvas></div>{EXTRA[p["n"]][0] if p["n"] in EXTRA else ""}
<div class="box"><h3>Identities, re-checked in your browser</h3><div id="ids"></div><button onclick="runAll()">RE-CHECK</button><button class="bad" onclick="plantBad()">PLANT A BAD VALUE</button><pre id="out"></pre></div>
<div class="box"><h3>What this cannot see</h3><p>{p['limits']}</p></div>
<div class="box"><h3>Reproduce</h3><pre>brace/fluid/v45_head.py (sealed) · v47.py · v49.py · onset.py · v57_fit.py · v73.py · reading.py · v73_stepband.py · bandnote.py · v66_rulers.py · tools/launch.py · tools/drawer.py --seal · PREDICTIONS-v0+73.txt  →  brace/evidence/ (fingerprint {stamp(p['d'])})</pre></div>
<div class="box"><h3>BASIC</h3><pre>{basic}</pre></div>
<div class="orn">Ornament, declared: background numeral, gold rules, tube thickness and colours of drawn tori, bar shading. Every count, position and curve is measured.</div>
<div class="nav"><a href="{prev}">← previous</a><a href="index.html">index</a><a href="{nxt}">next →</a></div>
</div><script>{js}</script></body></html>'''
    open(os.path.join(ROOT,'docs',slug(p)),'w').write(html); start+=len(p['ids'])
print('built H158-H159; identities I602-I%03d'%(start-1))
