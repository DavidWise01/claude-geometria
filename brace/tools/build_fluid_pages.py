# Builds H011-H020, the 3D fluid arc of the brace series, in the same form as H001-H010 (build_pages.py): one page
# per instrument, evidence embedded and fingerprinted, identities re-checked in the browser, a planted bad value,
# ELI5, BASIC, limits. Ring pages draw the measured vorticity as a 3D point cloud: the toroidal structure itself.
import os, json, subprocess
HERE=os.path.dirname(os.path.abspath(__file__)); BR=os.path.dirname(HERE); ROOT=os.path.dirname(BR); EV=os.path.join(BR,'evidence')
src=open(os.path.join(HERE,'build_pages.py')).read(); CSS=src.split("CSS='''")[1].split("'''")[0]; JS=src.split("JS=r'''")[1].split("'''")[0]
J=lambda n:json.load(open(os.path.join(EV,n)))
E={k:J(f) for k,f in [('h011','h011-lattice.json'),('h012','h012-viscosity.json'),('h013','h013-negative.json'),('h014','h014-taylor-green.json'),('h015','h015-isotropy.json'),('h016','h016-arrow.json'),('h017','h017-ring.json'),('h018','h018-mirror.json'),('h019','h019-others.json')]}
PTS={k:E[k].pop('points') for k in ('h014','h017','h018','h019')}
PTS_JS=r'''
function drawPoints(){const cv=$("cv"),g=cv&&cv.getContext?cv.getContext("2d"):null;if(!g)return;const W=cv.width,H=cv.height;g.clearRect(0,0,W,H);const N=PTS.N,c=N/2;
  const P=(x,y,z)=>{x-=c;y-=c;z-=c;let X=x*Math.cos(ang)-y*Math.sin(ang),Y0=x*Math.sin(ang)+y*Math.cos(ang);let Y=z*Math.cos(1.05)-Y0*Math.sin(1.05),Z=z*Math.sin(1.05)+Y0*Math.cos(1.05);const s=H*1.9/(Z+N*1.6);return[W/2+X*s*1.3,H/2-Y*s*1.3,Z];};
  g.strokeStyle="rgba(158,126,58,.35)";const C=[[0,0,0],[N,0,0],[N,N,0],[0,N,0],[0,0,N],[N,0,N],[N,N,N],[0,N,N]];[[0,1],[1,2],[2,3],[3,0],[4,5],[5,6],[6,7],[7,4],[0,4],[1,5],[2,6],[3,7]].forEach(([a,b])=>{const u=P(...C[a]),v=P(...C[b]);g.beginPath();g.moveTo(u[0],u[1]);g.lineTo(v[0],v[1]);g.stroke();});
  const q=PTS.p.map(([x,y,z,m])=>[...P(x+.5,y+.5,z+.5),m]).sort((a,b)=>b[2]-a[2]);
  q.forEach(([x,y,z,m])=>{const hot=[Math.round(26+170*m),Math.round(82+80*m*(1-m)*4),Math.round(118+40*(1-m))];g.fillStyle="rgba("+hot.join(",")+","+(0.35+0.6*m)+")";const r=1.2+2.2*m;g.fillRect(x-r,y-r,2*r,2*r);});
  g.font="11px JetBrains Mono, monospace";g.fillStyle="#4a5060";g.fillText("measured vorticity |ω| ≥ "+PTS.frac+" of its maximum, in the 3-torus box (opposite faces glued) · turn with the slider",10,H-8);}
'''
R4=['tau 0.55','0.6','0.8','1.0','1.5','2.0']
P=[
 dict(n=11,slug='nineteen-velocities',tier='{brace · i} · sec 1 define self',title='Nineteen Velocities',eq='Σw = 1 · Σw e = 0 · Σw ee = δ/3 · Σw eeee isotropic',
  tag='The fluid\'s self is a lattice: nineteen directions and their weights.',
  eli5='Imagine every point of space holds 19 little arrows: one standing still, 6 pointing at the faces of a cube, 12 at its edges. Each arrow carries some "stuff". Every tick, the stuff hops along its arrow to the next point. That\'s all the fluid is. We checked, with exact fractions, that the weights on the arrows are balanced the right way, and that no stuff is ever created or lost: after 300 ticks the total moved by less than one part in ten trillion.',
  body=['The 19 velocities of D3Q19 and their weights (1/3, 1/18, 1/36), checked in exact fractions: the weights sum to 1, the first moment vanishes, the second is δ/3 (the sound speed squared), and the fourth is isotropic. Fourth-order isotropy is what lets the averages obey the Navier–Stokes equations rather than a lattice-shaped imitation.','Conservation measured: 300 steps of a random flow on a 16³ torus.','Planted bad: a weight set that still sums to 1 (1/3, 1/12, 1/72) but is not isotropic. Exact arithmetic rejects it.'],
  data='h011',bars=dict(rows=['mass drift (rel)','momentum drift (abs)'],cols=['−log10 of drift'],vals="[[-Math.log10(E.mass_rel_drift)],[-Math.log10(E.momentum_abs_drift)]]"),
  ids=[('the weights sum to exactly 1',"E.sum_w==='1'&&E.moment0",True),('first moment zero, second moment δ/3',"E.moment1_zero&&E.moment2_cs2_third",True),('fourth moment isotropic (exact fractions)',"E.moment4_isotropic",True),('a wrong weight set summing to 1 is NOT isotropic',"E.bad_weights.sum==='1'&&E.bad_weights.isotropic===false",True),('mass conserved to 1e-12 over 300 steps',"E.mass_rel_drift<1e-12",True),('momentum conserved to 1e-12',"E.momentum_abs_drift<1e-12",True)],
  bad="E.moment4_isotropic=false",limits='Low Mach number only (velocities ≲ 0.1 lattice units); compressibility error grows as u².',tool='brace/fluid/measure_fluid.py h011'),
 dict(n=12,slug='viscosity',tier='{brace · i} · sec 2 refine self',title='Viscosity',eq='ν = (τ − ½)/3: within 0.1% up to τ = 1, 0.65% at τ = 2',
  tag='Refine the one number the fluid has, and it obeys.',
  eli5='The fluid has one knob, τ, how lazily the arrows settle down after a bump. Theory says the stickiness of the fluid (its viscosity) should be (τ − ½) ÷ 3. We stirred a gentle wave into the fluid and timed how fast it faded, at six settings of the knob. Up to the middle of the knob\'s range the fade matched the formula to better than one part in a thousand; at the far end it drifts to about six parts in a thousand.',
  body=['A shear wave u_x = A sin(2πz/64) decays as exp(−ν k² t) under the Navier–Stokes equations. Its measured decay rate gives ν, compared to the prediction ν = (τ − ½)/3.'],
  data='h012',bars=dict(rows=R4,cols=['ν theory','ν measured'],vals="E.rows.map(r=>[r.nu_theory,r.nu_measured])"),
  ids=[('six settings of τ measured',"E.rows.length===6",True),('measured ν within 0.1% of (τ−½)/3 for every τ ≤ 1',"E.rows.filter(r=>r.tau<=1).every(r=>Math.abs(r.nu_measured-r.nu_theory)/r.nu_theory<0.001)",True),('within 1% at every τ (0.65% at τ = 2)',"E.rows.every(r=>Math.abs(r.nu_measured-r.nu_theory)/r.nu_theory<0.01)",True),('ν grows with τ',"E.rows.every((r,i)=>i===0||r.nu_measured>E.rows[i-1].nu_measured)",True)],
  bad="E.rows[2].nu_measured*=1.1",limits='One wavelength (64 cells); very short waves feel the lattice.',tool='brace/fluid/measure_fluid.py h012'),
 dict(n=13,slug='negative-viscosity',tier='{brace · i} · sec 3 fine self',title='Negative Viscosity',eq='τ = ½: no decay · τ = 0.45: blow-up by step 70',
  tag='The fence around the self: below τ = ½ there is no fluid.',
  eli5='What if the knob goes too far, below one half? The formula says the stickiness becomes negative: instead of calming down, the wave should grow. We tried it. At exactly one half the wave barely fades at all. Below one half it grew by more than ten times and then the numbers exploded. That explosion is our proof the alarm works.',
  body=['The known-bad of the whole arc. At τ = ½ the predicted viscosity is zero; at τ = 0.45 it is negative, −1/60. A wave must not decay at ½ and must grow below it.'],
  data='h013',bars=dict(rows=['τ = 1','τ = 0.5','τ = 0.45 (peak before blow-up)'],cols=['wave amplitude ×100'],vals="[[100*E.tau_1.amp_last],[100*E.tau_0_5],[100*E.tau_0_45]]".replace('E.tau_0_5','E["tau_0.5"].amp_last').replace('E.tau_0_45','E["tau_0.45"].amp_max_before')),
  ids=[('at τ = ½ the wave keeps over 99.9% of its amplitude',"E['tau_0.5'].amp_last/E['tau_0.5'].amp_first>0.999",True),('at τ = 0.45 the wave grows past 10× before blowing up',"E['tau_0.45'].amp_max_before>10*E['tau_0.45'].amp_first",True),('…and blows up (step recorded)',"E['tau_0.45'].blew_up_at_step!==null",True),('at τ = 1 it decays',"E.tau_1.amp_last<0.01",True)],
  bad="E['tau_0.45'].blew_up_at_step=null",limits='Stability of BGK is also lost at high velocity; only the viscosity edge is tested here.',tool='brace/fluid/measure_fluid.py h013'),
 dict(n=14,slug='taylor-green',tier='[box · id] · sec 1 define time related to self',title='Taylor–Green',eq='energy decays at 6νk², measured in 3D',
  tag='The fluid\'s clock: a 3D vortex lattice running down.',
  eli5='We filled the whole 3D doughnut-box with a neat grid of spinning cells, all turning against their neighbours, like a box of tiny gears. Then we let it go. The spinning slowly dies, and the theory says exactly how fast. The fluid kept time with the theory, and its energy only ever went down.',
  body=['The 3D Taylor–Green vortex (32³, τ = 0.8, ν = 0.1). At low Reynolds number viscosity dominates and kinetic energy decays as exp(−2ν|k|²t) with |k|² = 3k².'],
  data='h014',bars=dict(rows=['decay rate'],cols=['theory 6νk²','measured'],vals="[[E.energy_decay_rate_theory,E.energy_decay_rate_measured]]"),
  ids=[('energy decay rate within 2% of 6νk²',"E.rel_err<0.02",True),('energy never increases',"E.monotone===true",True)],
  bad="E.monotone=false",limits='Low Reynolds number only: this tests viscosity, not turbulence.',tool='brace/fluid/measure_fluid.py h014',pts='h014',frac='0.5'),
 dict(n=15,slug='isotropy',tier='[box · id] · sec 2 {{year,month,day[[hour,minute,second((degree,arcminute,arcsecond))]]}}',title='Isotropy',eq='a wave along an axis and one along a diagonal feel the same ν',
  tag='The innermost (( )) is angle: the fluid must not care which way it points.',
  eli5='The lattice is made of cube directions, so you might worry the fluid secretly prefers going straight along the cube\'s edges. We sent one wave along an edge and one along a diagonal. Both faded at the same speed. The fluid doesn\'t care about direction, which is what a real fluid does.',
  body=['A shear wave along z and one along the x+y diagonal, both at τ = 0.8. If the lattice leaked its cubic shape into the averages, the two would decay at different rates.'],
  data='h015',bars=dict(rows=['axis','diagonal'],cols=['ν measured'],vals="[[E.axis.nu],[E.diagonal.nu]]"),
  ids=[('axis and diagonal agree within 1% of ν',"E.axis_vs_diagonal_rel<0.01",True),('both within 1% of (τ−½)/3',"Math.abs(E.axis.nu-E.nu_theory)/E.nu_theory<0.01&&Math.abs(E.diagonal.nu-E.nu_theory)/E.nu_theory<0.01",True)],
  bad="E.diagonal.nu*=1.2",limits='Two directions tested, not all.',tool='brace/fluid/measure_fluid.py h015'),
 dict(n=16,slug='arrow-of-time',tier='[box · id] · sec 3 past lives, present reads, future writes',title='Arrow of Time',eq='energy only falls · the τ = 0.45 fluid runs time backwards and explodes',
  tag='Future writes, it never un-writes: dissipation has a direction.',
  eli5='In a real fluid, stirring fades and never comes back on its own: time has a direction. We watched the energy at every tenth tick: it only ever went down. Then we tried the broken knob setting from H013, which makes stickiness negative. There energy came back from nowhere and blew up. That\'s what running time backwards looks like.',
  body=['Kinetic energy of the decaying 3D Taylor–Green flow, sampled every 10 steps: non-increasing at every sample. The negative-viscosity fluid is the known-bad: its energy must grow.'],
  data='h016',bars=dict(rows=['Taylor–Green energy','τ = 0.45 wave'],cols=['first','last / peak'],vals="[[1,E.tg_KE_first_last[1]/E.tg_KE_first_last[0]],[1,E['knownbad_tau0.45'].amp_max/E['knownbad_tau0.45'].amp_first]]"),
  ids=[('energy never increases in the decaying flow',"E.tg_energy_monotone_decreasing===true",True),('the negative-viscosity fluid gains energy (the known-bad makes noise)',"E.knownbad_grows===true",True)],
  bad="E.knownbad_grows=false",limits='Energy, not entropy, is tracked.',tool='brace/fluid/measure_fluid.py h016'),
 dict(n=17,slug='vortex-ring',tier='(torroid · sid) · sec 1 self to others',title='Vortex Ring',eq='Kelvin\'s bare formula: 27% too fast · with core growth and backflow: within 1.1%',
  tag='A ring is pushed by its own other side.',
  eli5='A smoke ring is a doughnut of spinning air. Every bit of the ring is pushed along by the spin of all the other bits, especially the far side of the ring, so the whole thing glides forward by itself. We made one in our fluid and timed it. Lord Kelvin\'s famous formula said it should go faster than it did, by about a quarter. Two things the formula leaves out explain the gap: the ring\'s fat core slowly gets fatter (thicker rings are slower), and in a closed box the whole fluid drifts gently backwards to balance the ring. Put those in and the prediction lands within about one percent.',
  body=['A vortex ring (radius 9, Gaussian core 2.5, circulation 1) on a 48³ torus, τ = 0.53 (ν = 0.01, Reynolds number 100). Its centre is tracked by vorticity; its speed is compared with Kelvin\'s formula for a Gaussian core, U = Γ/(4πR)·(ln(8R/a) − 0.558).','The self-propulsion is the "others" of sec 1: each piece of the ring moves only because of the rest of it.','The bare formula missed by 27% (tombstone 103). The two corrections were added after the miss, so their agreement is stamped LIT as arithmetic but AMBER as a method: both are first-principles (viscous core growth; periodic-box backflow), neither was fitted.'],
  data='h017',bars=dict(rows=['ring speed'],cols=['Kelvin','measured'],vals="[[E.speed_kelvin_gaussian,E.speed_measured]]"),
  ids=[('Kelvin\'s thin-ring formula alone predicts the speed within 15% (it does not: 27%)',"Math.abs(E.speed_measured-E.speed_kelvin_gaussian)/E.speed_kelvin_gaussian<0.15",False),('with the core spreading (a²+4νt) and the box backflow (ΓπR²/L³), within 2%',"Math.abs(E.speed_measured-E.speed_kelvin_corrected)/E.speed_kelvin_corrected<0.02",True),('Mach number below 0.15 (measured 0.12)',"E.mach<0.15",True),('momentum conserved to 1e-10',"E.momentum_drift<1e-10",True)],
  bad="E.speed_measured=0",limits='Kelvin\'s formula is for a thin ring (a ≪ R); here a/R ≈ 0.28, and viscosity thickens the core as it moves. The 0.558 core constant assumes a Gaussian core (AMBER).',tool='brace/fluid/measure_fluid.py h017',pts='h017',frac='0.45'),
 dict(n=18,slug='ring-and-mirror',tier='(torroid · sid) · sec 2 receive, deceive (mirror), reflect',title='Ring and Mirror',eq='a ring meets its mirror image and the mirror holds',
  tag='Two rings, each the reflection of the other: the plane between them acts as a wall.',
  eli5='We made two smoke rings flying straight at each other, each one the exact mirror image of the other. Because they\'re mirror twins, the flat plane between them acts like an invisible wall: nothing crosses it. As they get close they slow down and spread out wider, like a ring hitting a wall. And the mirror stays perfect the whole time.',
  body=['Two rings with opposite circulation approaching head-on, symmetric about the mid-plane. The flow must stay mirror-symmetric (u_z odd, u_x and u_y even about the plane) and the total momentum zero. The front ring\'s radius grows as it meets its image.'],
  data='h018',bars=dict(rows=['ring radius'],cols=['start','end'],vals="[[E.front_ring_t_z_R[0][2],E.front_ring_t_z_R[E.front_ring_t_z_R.length-1][2]]]"),
  ids=[('mirror symmetry holds to 1e-9 of the flow\'s size',"E.max_mirror_asymmetry<1e-9",True),('net momentum stays below 1e-10',"E.net_momentum_max<1e-10",True),('the ring spreads as it meets its image',"E.front_ring_t_z_R[E.front_ring_t_z_R.length-1][2]>E.front_ring_t_z_R[0][2]",True)],
  bad="E.max_mirror_asymmetry=0.5",limits='Exact symmetry is tested to rounding error; a real experiment\'s rings are never perfect twins.',tool='brace/fluid/measure_fluid.py h018',pts='h018',frac='0.45'),
 dict(n=19,slug='others-not-self-fluid',tier='(torroid · sid) · sec 3 others != not self',title='Others ≠ Not Self (Fluid)',eq='a twin behind widens and slows the ring; its negation narrows it',
  tag='Another ring and the opposite ring are not the same company.',
  eli5='Same smoke ring, three situations. Alone. With an identical twin ring following behind it. Or with an opposite ring behind it, one spinning the other way. I guessed the twin would push our ring faster. Wrong: the twin makes it spread wider and slow down a little. The opposite ring does the reverse to its size: it squeezes our ring narrower. "Another one like me" and "the opposite of me" pull in opposite directions.',
  body=['A front ring (R 9, core 2.5) alone, with a co-rotating ring 14 cells behind (an other), and with a counter-rotating ring 14 cells behind (its not-self: circulation negated). Front-ring speed and radius over 300 steps, tracked in a ±4-cell window.','A first run with rings 8 apart and a ±7 window let the rear ring leak into the front ring\'s track; it was discarded and the separation widened. My prediction (the twin speeds the front ring up) failed: tombstone 104.'],
  data='h019',bars=dict(rows=['alone','with other (twin)','with not-self (negated)'],cols=['speed ×500','radius'],vals="[[500*E.alone.speed,E.alone.R_last],[500*E.with_other.speed,E.with_other.R_last],[500*E.with_not_self.speed,E.with_not_self.R_last]]"),
  ids=[('a twin behind speeds the front ring up (my prediction; it does not)',"E.with_other.speed>E.alone.speed",False),('a twin behind widens the front ring and slows it',"E.with_other.R_last>E.alone.R_last&&E.with_other.speed<E.alone.speed",True),('its negation behind narrows it',"E.with_not_self.R_last<E.alone.R_last",True),('others ≠ not self: the twin widens, the negation narrows',"(E.with_other.R_last-E.alone.R_last)*(E.with_not_self.R_last-E.alone.R_last)<0",True)],
  bad="E.with_other.R_last=E.alone.R_last",limits='One separation (8 cells), 300 steps: the start of a leapfrog, not a full cycle.',tool='brace/fluid/measure_fluid.py h019',pts='h019',frac='0.45'),
]
def stamp(obj): return subprocess.run(['node','-e',"function fnv(s){let h=0x811c9dc5;for(let i=0;i<s.length;i++){h^=s.charCodeAt(i);h=Math.imul(h,0x01000193)>>>0;}return('00000000'+h.toString(16)).slice(-8);}console.log(fnv(JSON.stringify(JSON.parse(require('fs').readFileSync(0,'utf8')))))"],input=json.dumps(obj),capture_output=True,text=True,check=True).stdout.strip()
def jsval(expr,E):
    code="const E="+json.dumps(E)+",R=[];console.log(JSON.stringify("+expr+"))"
    return json.loads(subprocess.run(['node','-e',code],capture_output=True,text=True,check=True).stdout)
slugname=lambda p:f"h{p['n']:03d}-{p['slug']}.html"
start=40
for idx,p in enumerate(P):
    Ed=E[p['data']]; b=p['bars']; bars={'rows':b['rows'],'cols':b['cols'],'vals':jsval(b['vals'],Ed)}
    prev=slugname(P[idx-1]) if idx>0 else 'h010-the-reckoning.html'; nxt=slugname(P[idx+1]) if idx+1<len(P) else 'h020-the-fluid-reckoning.html'
    basic='\n'.join([f"{(idx+1)*10} REM {p['title'].upper()} · {p['tier']}",f"{(idx+1)*10+1} PRINT \"{p['eq']}\"",f"{(idx+1)*10+2} FOR I={start} TO {start+len(p['ids'])-1}: CHECK I: NEXT I",
        f"{(idx+1)*10+2}.1 A CLAIM THAT BREAKS SAYS BROKEN, NEVER LIT",f"{(idx+1)*10+3} PLANT {p['bad']}",f"{(idx+1)*10+3}.1 THE PLANT MUST BREAK A CLAIM, OR THE PAGE IS BLIND",f"{(idx+1)*10+4} LIMIT \"{p['limits']}\""])
    js=JS.replace('__E__',json.dumps(Ed,separators=(',',':'))).replace('__STAMP__',stamp(Ed)).replace('__IDS__',json.dumps([[t,x,e] for t,x,e in p['ids']])).replace('__BARS__',json.dumps(bars)).replace('__START__',str(start)).replace('BADCODE',json.dumps(p['bad']))
    canv='<canvas id="cv" width="900" height="460"></canvas>'
    extra=''
    if p.get('pts'):
        pts=dict(PTS[p['pts']]); pts['frac']=p['frac']
        js+='\nconst PTS='+json.dumps(pts,separators=(',',':'))+';'+PTS_JS+'\nwindow.addEventListener("load",()=>{drawPoints();});\n'
        extra='<div class="box"><h3>The toroidal structure, measured (3D)</h3><input type="range" min="0" max="628" value="70" style="width:100%" oninput="ang=this.value/100;drawPoints()"><canvas id="cv2" width="900" height="520"></canvas></div>'
        js=js.replace('function drawPoints(){const cv=$("cv")','function drawPoints(){const cv=$("cv2")')
    html=f'''<!DOCTYPE html><html lang="en"><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width, initial-scale=1.0"><title>H{p['n']:03d} — {p['title']}</title><style>{CSS}</style></head>
<body data-n="{p['n']:03d}"><div class="c">
<div class="hd"><div class="num">H{p['n']:03d} — {p['title']}</div><div class="eq">{p['eq']}</div><div class="tag">{p['tag']}</div></div>
<div class="iid">{p['tier']} · the fluid arc · claude-geometria · 2026-12-18</div>
<div class="eli5"><p>{p['eli5']}</p></div>
<div class="body">{''.join('<p>'+x+'</p>' for x in p['body'])}</div>
{extra}
<div class="box"><h3>Identities, re-checked in your browser</h3><div id="ids"></div><button onclick="runAll()">RE-CHECK</button><button class="bad" onclick="plantBad()">PLANT A BAD VALUE</button><pre id="out"></pre></div>
<div class="box"><h3>The measurement, in 3D</h3><input type="range" min="0" max="628" value="70" style="width:100%" oninput="ang=this.value/100;draw()">{canv}</div>
<div class="box"><h3>What this cannot see</h3><p>{p['limits']}</p></div>
<div class="box"><h3>Reproduce</h3><pre>{p['tool']}  →  evidence embedded above (fingerprint {stamp(Ed)})</pre></div>
<div class="box"><h3>BASIC</h3><pre>{basic}</pre></div>
<div class="orn">Ornament, declared: the background numeral, gold rules, bar perspective, point colours and glow. Every number and every point position is measured.</div>
<div class="nav"><a href="{prev}">← previous</a><a href="index.html">index</a><a href="{nxt}">next →</a></div>
</div><script>{js}</script></body></html>'''
    open(os.path.join(ROOT,'docs',slugname(p)),'w').write(html); p['start']=start; p['file']=slugname(p); start+=len(p['ids'])
json.dump([{k:p[k] for k in ('n','slug','title','tier','eq','start','file')}|{'ids':[[t,e] for t,_,e in p['ids']]} for p in P],open(os.path.join(EV,'pages_fluid.json'),'w'),indent=1)
print('built',len(P),'fluid pages; identities I040–I%03d'%(start-1))
