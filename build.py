import json
def load(f):return open(f,encoding='utf-8').read()
kit,rec=load('classroom-kit.html'),load('class-record.html')
def one(s,a,b):
    assert s.count(a)==1,(s.count(a),a);return s.replace(a,b)
HOME='<button class="ico" data-a="home" title="Home" aria-label="Home"><svg viewBox="0 0 24 24"><path d="M4 11 12 4l8 7M6 9.5V20h12V9.5M10 20v-5h4v5"/></svg></button>\n  '
kit=one(kit,'<select id="cls"',HOME+'<select id="cls"')
rec=one(rec,'<select id="course"',HOME+'<select id="course"')
def hook(extra):return '''<script>
A.home=()=>{if(document.fullscreenElement)document.exitFullscreen();parent.postMessage({desk:"home",theme:S.theme},"*")};
addEventListener("message",e=>{if(e.source!==parent||e.data?.desk!=="shown")return;if(S.theme!==e.data.theme){S.theme=e.data.theme;save();render()}'''+extra+'''});
parent.postMessage({desk:"ready"},"*");
</script>
</body>'''
STORE='<script>const DESK=(()=>{try{parent.localStorage.getItem("x");return parent.localStorage}catch{return window.localStorage}})();</script>\n'
def store(s):
    s=s.replace('localStorage','DESK');i=s.index('<script>');return s[:i]+STORE+s[i:]
kit,rec=store(kit),store(rec)
def tail(s,h):
    i=s.rindex('</body>');return s[:i]+h+s[i+7:]
kit=tail(kit,hook(''));rec=tail(rec,hook('autoSync()'))
enc=lambda s:json.dumps(s,ensure_ascii=False).replace('<','\\u003c').replace('\u2028','\\u2028').replace('\u2029','\\u2029')
page='''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Teacher Desk</title>
<link rel="icon" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 32 32'%3E%3Crect width='32' height='32' rx='8' fill='%230d5a70'/%3E%3Crect x='6' y='7' width='20' height='13' rx='2' fill='%23fff'/%3E%3Cpath d='M11 26h10M16 20v6' stroke='%23ffc55f' stroke-width='3' stroke-linecap='round'/%3E%3C/svg%3E">
<style>
:root{--text:#fff;--soft:#d3e0ec;--edge:rgba(255,255,255,.28);--glass:linear-gradient(145deg,rgba(255,255,255,.2),rgba(255,255,255,.06) 45%,rgba(255,255,255,.1)),rgba(9,30,52,.46);--lift:inset 0 1px 0 rgba(255,255,255,.45),0 24px 60px rgba(2,12,26,.42)}
html[data-theme=light]{--text:#0a1c30;--soft:#33475e;--edge:#b9cadb;--glass:linear-gradient(145deg,rgba(255,255,255,.8),rgba(255,255,255,.52) 50%,rgba(255,255,255,.7));--lift:inset 0 1px 0 #fff,0 20px 50px rgba(38,72,112,.2)}
*{box-sizing:border-box}[hidden]{display:none!important}
html{font-size:clamp(15px,min(1.35vw,2.4vh),32px);background:#0a2138;color-scheme:dark}html[data-theme=light]{background:#dbe9f5;color-scheme:light}
body{margin:0;color:var(--text);font:1.1rem/1.45 "Segoe UI Variable Text","Segoe UI",system-ui,sans-serif}
.sky{position:fixed;inset:0;z-index:-1;overflow:hidden;background:linear-gradient(150deg,#0b2c4a,#0a1f38 50%,#0c2f3d)}
.sky i{position:absolute;border-radius:50%;filter:blur(38px)}
.sky i:nth-child(1){width:52vw;height:52vw;left:-14vw;top:-20vw;background:radial-gradient(circle at 65% 70%,#1fa39f,#0d6a80 55%,#0b4a69)}
.sky i:nth-child(2){width:36vw;height:36vw;right:-7vw;top:12vh;background:radial-gradient(circle at 30% 30%,#d9804f,#a8434f 55%,#5e2a52)}
.sky i:nth-child(3){width:44vw;height:44vw;left:24vw;bottom:-31vw;background:radial-gradient(circle at 50% 15%,#3b7be0,#2150aa 50%,#143a80)}
[data-theme=light] .sky{background:linear-gradient(150deg,#d3ecf3,#e6eefa 50%,#d8eaf0)}
[data-theme=light] .sky i:nth-child(1){background:radial-gradient(circle at 65% 70%,#7fd8d2,#a5dfe6 60%,#c4e8f0)}
[data-theme=light] .sky i:nth-child(2){background:radial-gradient(circle at 30% 30%,#ffc79f,#f7adab 60%,#e9b6cd)}
[data-theme=light] .sky i:nth-child(3){background:radial-gradient(circle at 50% 15%,#92bcff,#a9c7f8 55%,#c3d8f8)}
#home{min-height:100vh;display:grid;grid-template-rows:auto 1fr;gap:1.6rem;padding:2.4rem 3rem 3rem}
h1{font:650 2.6rem/1.1 "Segoe UI Variable Display","Segoe UI",system-ui,sans-serif;letter-spacing:-.02em;margin:0}
p{margin:0}.soft{color:var(--soft)}
.apps{display:grid;grid-template-columns:1fr 1fr;gap:1.6rem}
.app{font:inherit;color:inherit;text-align:left;cursor:pointer;display:flex;flex-direction:column;gap:.9rem;padding:2.2rem;border-radius:2rem;border:1px solid var(--edge);background:var(--glass);box-shadow:var(--lift);-webkit-backdrop-filter:blur(26px) saturate(165%);backdrop-filter:blur(26px) saturate(165%);transition:transform .18s}
.app:hover{transform:translateY(-4px)}.app:focus-visible{outline:4px solid #ffd477;outline-offset:3px}[data-theme=light] .app:focus-visible{outline-color:#0d2844}
.app svg{width:6.4rem;height:6.4rem}.app strong{font:650 2.1rem/1.1 "Segoe UI Variable Display","Segoe UI",system-ui,sans-serif;letter-spacing:-.02em}
.app .now{margin-top:auto;font-weight:600}
iframe{position:fixed;inset:0;width:100%;height:100%;border:0;visibility:hidden}iframe.on{visibility:visible}
@media (max-width:700px){#home{padding:1.4rem 1rem;grid-template-rows:auto auto}.apps{grid-template-columns:1fr}.app{padding:1.4rem}.app svg{width:4rem;height:4rem}}
@media (prefers-reduced-motion:reduce){.app{transition:none}}
@media print{#home{display:none}}
</style>
</head>
<body>
<div class="sky" aria-hidden="true"><i></i><i></i><i></i></div>
<div id="home">
  <div><h1>Teacher Desk</h1><p class="soft" id="date"></p></div>
  <div class="apps">
    <button class="app" data-open="kit"><svg viewBox="0 0 64 64" aria-hidden="true"><rect x="4" y="8" width="56" height="38" rx="6" fill="#fff"/><circle cx="20" cy="27" r="8" fill="#1fa39f"/><circle cx="44" cy="27" r="8" fill="#3b7be0"/><circle cx="32" cy="27" r="8" fill="#ffc55f"/><path d="M32 46v9M20 58h24" stroke="#ffc55f" stroke-width="5" stroke-linecap="round"/></svg>
      <strong>Classroom Kit</strong><span class="soft">Attendance, picker, groups, timer, scores and lessons. Made for the projector.</span><span class="now" id="nkit"></span></button>
    <button class="app" data-open="rec"><svg viewBox="0 0 64 64" aria-hidden="true"><rect x="10" y="4" width="44" height="56" rx="6" fill="#fff"/><path d="M20 18h24M20 30h14M20 42h14" stroke="#7f95ab" stroke-width="4" stroke-linecap="round"/><path d="m39 38 5 5 10-13" fill="none" stroke="#e08b1d" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/></svg>
      <strong>Class Record</strong><span class="soft">Scores, DepEd grades and reports. Private, so turn the projector off first.</span><span class="now" id="nrec"></span></button>
  </div>
</div>
<script>
"use strict";
const SRC={kit:@@KIT@@,rec:@@REC@@};
const NAME={kit:"Classroom Kit",rec:"Class Record"},frames={},ready={},$=s=>document.querySelector(s);
const read=k=>{try{return JSON.parse(localStorage.getItem(k))}catch{return null}};
let open=null,theme="dark";
function names(list,empty){const n=(Array.isArray(list)?list:[]).map(c=>c?.name).filter(x=>x&&x!=="Sample class");return n.length?n.slice(0,3).join(", ")+(n.length>3?` and ${n.length-3} more`:""):empty}
function home(){
  const k=read("classroom-kit-v1"),r=read("class-record-v1");
  document.documentElement.dataset.theme=theme;
  $("#nkit").textContent=names(k?.classes,"Start here: add your class");$("#nrec").textContent=names(r?.courses,"Brings in your classes from the kit");
  $("#date").textContent=new Date().toLocaleDateString(undefined,{weekday:"long",month:"long",day:"numeric"});
}
function tell(id){frames[id].contentWindow.postMessage({desk:"shown",theme},"*");frames[id].contentWindow.focus()}
function show(id){
  open=id;
  if(id&&!frames[id]){const f=document.createElement("iframe");f.title=NAME[id];f.allow="fullscreen; screen-wake-lock; autoplay";f.srcdoc=SRC[id];frames[id]=f;document.body.append(f)}
  for(const k in frames)frames[k].classList.toggle("on",k===id);
  $("#home").hidden=!!id;document.title=id?NAME[id]+" | Teacher Desk":"Teacher Desk";
  if(!id){home();$(".app").focus({preventScroll:true})}else if(ready[id])tell(id);
}
addEventListener("message",e=>{
  const id=Object.keys(frames).find(k=>frames[k].contentWindow===e.source);if(!id)return;
  if(e.data?.desk==="ready"){ready[id]=true;if(open===id)tell(id)}
  if(e.data?.desk==="home"&&open===id){theme=e.data.theme==="light"?"light":"dark";show(null)}
});
document.addEventListener("click",e=>{const b=e.target.closest("[data-open]");if(b)show(b.dataset.open)});
theme=(read("classroom-kit-v1")??read("class-record-v1"))?.theme==="light"?"light":"dark";home();
</script>
</body>
</html>
'''
open('teacher-desk.html','w',encoding='utf-8',newline='\n').write(page.replace('@@KIT@@',enc(kit)).replace('@@REC@@',enc(rec)))
