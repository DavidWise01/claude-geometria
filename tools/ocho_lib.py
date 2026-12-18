"""Shared ocho parts: one source for every turn's ocho page (modular source, standalone deliverable).
seat() builds a seat with its trigram bars, ELI5, controls, output box and ONE disclosed planted void.
css() returns the shell geometry (one --cell, three equal columns, pinned cells, scrolling bodies)."""
import json, os
HERE=os.path.dirname(os.path.abspath(__file__))
SHELL_CSS = """
:root{%(ground)s
  --kun:#c9a227; --gen:#8d8474; --zhen:#57c96b; --xun:#6fbfae; --qian:#e6e6e6; --dui:#8fb4cc; --li:#e2622f; --kan:#4a72c4; --cc:#b08b4f;
  --cell:75vh;}
*{box-sizing:border-box;margin:0;padding:0}
body{background:radial-gradient(ellipse at 50%% -10%%,%(glow)s 0%%,var(--ground) 55%%);color:var(--ink);font-family:"JetBrains Mono","IBM Plex Mono","DejaVu Sans Mono",Consolas,monospace;font-size:12.5px;line-height:1.5;padding:14px}
h1{font-size:.95rem;font-weight:500;color:var(--kun);letter-spacing:.06em}
.masthead{border-bottom:1px solid var(--line);padding-bottom:10px;margin-bottom:12px}.masthead .sub{color:var(--dim);font-size:.74rem;margin-top:6px;white-space:pre-wrap}
.ocho{display:grid;grid-template-columns:1fr 1fr 1fr;grid-template-rows:var(--cell) var(--cell) var(--cell);gap:10px}
.seat{height:var(--cell);overflow:hidden;display:flex;flex-direction:column;background:var(--panel);border:1px solid var(--line);border-radius:2px;position:relative}
.body{flex:1;overflow:auto;padding:10px 12px}
.head{position:relative;padding:10px 12px 0;flex:0 0 auto}.idx{position:absolute;right:8px;top:0;font-size:4.2rem;line-height:1;opacity:.075;font-weight:700}
.trig{display:flex;flex-direction:column;gap:5px;width:104px}.bar{height:11px;display:flex;gap:9px}.bar i{flex:1;display:block;background:currentColor;border-radius:1px}
.elem{font-size:.66rem;letter-spacing:.42em;text-transform:uppercase;color:var(--dim);margin-top:9px}.title{font-size:1.15rem;font-weight:600;letter-spacing:.02em;margin-top:2px}
.node{font-size:.7rem;color:var(--dim)}.band{height:5px;margin-top:8px;background:currentColor}
.eli5{color:var(--ink);opacity:.8;font-size:.73rem;border-left:2px solid var(--line);padding-left:8px;margin:8px 0}
button{font:inherit;font-size:.72rem;background:#000;color:inherit;border:1px solid currentColor;padding:4px 10px;border-radius:2px;cursor:pointer;letter-spacing:.06em}
select{font:inherit;font-size:.7rem;background:#000;color:inherit;border:1px solid currentColor}
pre.out{white-space:pre-wrap;font-size:.7rem;color:var(--ink);background:#0a0906;border:1px solid var(--line);padding:8px;margin-top:8px;min-height:2.2em;max-height:30vh;overflow:auto}
.void{border:1px dashed var(--li);padding:5px 7px;margin-top:8px;font-size:.68rem;color:var(--dim);position:relative;z-index:2;background:var(--panel)}.void b{color:var(--li)}
.lookalike{border:1px dashed var(--dui);padding:5px 7px;margin-top:6px;font-size:.68rem;color:var(--dim);position:relative;z-index:2;background:var(--panel)}.lookalike b{color:var(--dui)}
.ctl{font-size:.7rem;margin:4px 0;color:var(--ink)}.ctl input[type=range]{vertical-align:middle;width:110px}
.orn-note{font-size:.6rem;color:var(--dim);margin-top:4px}
.big5{border:2px solid var(--kun);background:linear-gradient(90deg,#1d1808,var(--panel));padding:14px 16px;margin:10px 0 14px;font-size:.95rem;line-height:1.6;color:var(--ink)}.big5 h2{font-size:1.1rem;color:var(--kun);margin-bottom:6px;letter-spacing:.08em}
#ccwrap{position:relative;overflow:hidden}#ccfx{position:absolute;inset:0;width:100%%;height:100%%;pointer-events:none;opacity:.5}#ccwrap .body,#ccwrap .head{position:relative;z-index:2}
@keyframes ccpulse{0%%{opacity:.15}50%%{opacity:.75}100%%{opacity:.15}}
.ornament{position:absolute;left:8px;bottom:6px;font-size:.6rem;color:var(--dim);letter-spacing:.2em;z-index:3}
.boards{display:flex;gap:8px}.boards>div{flex:1}.bh{font-size:.7rem}
@media(max-width:1180px){.ocho{grid-template-columns:1fr;grid-template-rows:auto}.seat{height:auto;min-height:60vh}}
"""
TRIG={'kun':[0,0,0],'qian':[1,1,1],'zhen':[0,0,1],'xun':[1,1,0],'kan':[0,1,0],'gen':[1,0,0],'li':[1,0,1],'dui':[0,1,1]}  # top line first
ORDER=['kun','qian','zhen','xun','cc','kan','gen','li','dui']   # row-major; Earth top-left (command position)
def css(ground,panel,ink,dim,line,glow):
    return SHELL_CSS % {'ground':f'--ground:{ground}; --panel:{panel}; --ink:{ink}; --dim:{dim}; --line:{line};','glow':glow}
def bars(k): return ''.join('<div class="bar">'+('<i style="flex:none;width:100%"></i>' if b else '<i></i><i></i>')+'</div>' for b in TRIG[k])
def seat(key,idx,elem,title,node,eli5,controls,plant,extra=''):
    return f'''<div class="seat" data-seat="{key}" style="color:var(--{key})">
  <div class="head"><div class="idx">{idx}</div><div class="trig">{bars(key)}</div><div class="elem">{elem}</div><div class="title">{title}</div><div class="node">{node}</div><div class="band"></div></div>
  <div class="body"><div class="eli5"><b>Like you're five:</b> {eli5}</div>{controls}<pre class="out" id="o-{key}">not run · press the button</pre>{extra}
    <div class="void" data-void="{key}" data-claim="plant-{key}" data-src=""><b>PLANT:{key}</b> · disclosed planted void, unsourced on purpose: “{plant}” · the centre's detector MUST-HIT this.</div></div></div>'''
def core_js(): return open(os.path.join(HERE,'ocho_core.js')).read().split("if(typeof module!=='undefined')")[0]
# the centre's shared machinery: router, 56, detector, verdict-refusal, chaotic ornament
CENTRE_JS = r"""
const SEATS=["kun","gen","zhen","xun","qian","dui","li","kan"];
const METHOD={kun:"provenance",gen:"perturbation",zhen:"execution",xun:"the null",qian:"scope",dui:"the rows",li:"depiction",kan:"the clock"};
const ran={}; function $(id){return document.getElementById(id);} function f(x,n){return Number(x).toFixed(n===undefined?4:n);}
const traffic=[]; const inbox={}; SEATS.forEach(s=>inbox[s]=[]);
function route(from,to,msg){ if(from===to) throw new Error("no self-attacks"); const m={from:from,to:to,via:"cc",msg:msg,t:performance.now()}; traffic.push(m); if(inbox[to]) inbox[to].push(m); return m; }
function report(seat,line){ran[seat]=true; route(seat,"kun",line);}
function sendOne(){const a=$("fromSeat").value,b=$("toSeat").value;if(a===b){$("o-cc").textContent="refused: self-attack. That edge does not exist.";return;}
  const m=route(a,b,METHOD[a]+" applied to "+b+"'s claims");$("o-cc").textContent="ROUTED  "+a.toUpperCase()+"  →  [ cc ]  →  "+b.toUpperCase()+"\n  carried: "+m.msg+"\n  traffic "+traffic.length;}
function claimsOf(s){const el=document.querySelector('[data-seat="'+s+'"]');return el?[...el.querySelectorAll("[data-claim]")]:[];}
function runAll56(){let n=0,landed=0;const pairs=new Set();
  for(const a of SEATS)for(const b of SEATS){if(a===b)continue;route(a,b,METHOD[a]);n++;pairs.add(a+">"+b);claimsOf(b).forEach(c=>{if(!c.getAttribute("data-src"))landed++;});}
  const expect=SEATS.length*(SEATS.length-1);
  $("o-cc").textContent="edges computed: SEATS.length*(SEATS.length-1) = "+expect+"\nmessages routed: "+n+" · distinct ordered pairs: "+pairs.size+" → "+(n===expect&&pairs.size===expect?"PASS":"FAIL")+"\nattacks landing on a void: "+landed+"\nA hub would carry "+SEATS.length+"; the other "+(expect-SEATS.length)+" are paths it lacks.";
  if(typeof boards==="function")boards();}
function runDetector(){const all=[...document.querySelectorAll("[data-claim]")];const flagged=all.filter(e=>!e.getAttribute("data-src"));
  const plants=[...document.querySelectorAll("[data-void]")];const hit=plants.filter(p=>flagged.includes(p)).map(p=>p.getAttribute("data-void"));
  const fp=flagged.filter(e=>!e.hasAttribute("data-void"));const look=[...document.querySelectorAll("[data-lookalike]")].filter(e=>flagged.includes(e));
  $("o-void").textContent="claims scanned: "+all.length+(all.length===0?"  ← SCRAPED NOTHING: a failure, not a pass":"")+"\nMUST-HIT plants hit: "+hit.length+" / "+SEATS.length+"\nfalse positives: "+fp.length+"\nMUST-MISS look-alike flagged: "+look.length+" (must be 0)\n→ "+(all.length>0&&hit.length===8&&fp.length===0&&look.length===0?"DETECTOR WORKS  LIT":"DETECTOR FAULT  DEAD");
  return {scanned:all.length,hit:hit.length,fp:fp.length,look:look.length};}
function refuseUnlessAll(){const missing=SEATS.filter(s=>!ran[s]);if(missing.length){$("o-cc").textContent="VERDICT REFUSED: "+missing.length+" of 8 seats have not run ["+missing.join(", ")+"].\nA verdict over a partial board would say 'no contradiction' and mean nothing.";return false;}return true;}
(function(){const fs=$("fromSeat"),ts=$("toSeat");SEATS.forEach(s=>{const a=document.createElement("option");a.value=s;a.textContent=s.toUpperCase();fs.appendChild(a);ts.appendChild(a.cloneNode(true));});ts.selectedIndex=4;
  const cv=$("ccfx");const g=cv&&cv.getContext?cv.getContext("2d"):null;if(!g)return;const rnd=mulberry(((performance.now()*1000)^(Math.random()*1e9))|0);const n=60+Math.floor(rnd()*80);const P=[];
  for(let i=0;i<n;i++)P.push({u:rnd()*6.283,v:rnd()*6.283,du:(rnd()-.5)*.02,dv:.01+rnd()*.03,h:rnd()});
  (function frame(){const w=cv.width=cv.clientWidth,h=cv.height=cv.clientHeight;g.clearRect(0,0,w,h);const R=Math.min(w,h)*.28,r=R*.38,cx=w/2,cy=h*.55;
    P.forEach(p=>{p.u+=p.du;p.v+=p.dv;const x=(R+r*Math.cos(p.v))*Math.cos(p.u),y=r*Math.sin(p.v),z=(R+r*Math.cos(p.v))*Math.sin(p.u);g.fillStyle="hsla("+(30+p.h*200)+",70%,60%,"+(.25+.35*(z/R+1)/2)+")";g.beginPath();g.arc(cx+x,cy+y*.9+z*.3,1.2+1.4*(z/R+1),0,7);g.fill();});
    requestAnimationFrame(frame);})();})();
"""
def centre(eli5,lookalike_text,lookalike_src,extra=''):
    return f'''<div class="seat" data-seat="cc" id="ccwrap" style="color:var(--cc)"><canvas id="ccfx"></canvas>
  <div class="ornament">ORNAMENT · drifting particles, chaotic at runtime, measure nothing</div>
  <div class="head"><div class="idx">0</div><div class="elem">Centre · Cross-connect</div><div class="title">CC PLANE</div><div class="node">a switchboard: any seat reaches any other through here, both ways</div><div class="band"></div></div>
  <div class="body"><div class="eli5"><b>Like you're five:</b> {eli5}</div>
    <div class="ctl">from <select id="fromSeat"></select> to <select id="toSeat"></select> <button onclick="sendOne()">SEND</button> <button onclick="runAll56()">RUN · all 56</button> <button onclick="runDetector()">RUN · void detector</button> <button onclick="verdict()">VERDICT</button></div>
    <pre class="out" id="o-cc">not run</pre>{extra}
    <div class="boards"><div><b class="bh">VOID BOARD</b><pre class="out" id="o-void">—</pre></div><div><b class="bh">DISAGREEMENT BOARD</b><pre class="out" id="o-dis">—</pre></div></div>
    <div class="lookalike" data-lookalike="cc" data-claim="lookalike" data-src="{lookalike_src}"><b>MUST-MISS</b> · {lookalike_text}</div></div></div>'''
