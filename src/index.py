import json
from pathlib import Path
from series import shots

pts = json.loads(Path("logs/map-points.json").read_text())
spots = [
    ("CPU_12V_1", "Two EPS feeds", 28, 29, 0, 0),
    ("CPU_FAN", "Cooler fan", 0, 19, 0, 0),
    ("CPU_OPT", "Second cooler fan", 4, 20, 0, 0),
    ("CHA_FAN1", "Upper case fan", 64, 44, 0, 0),
    ("ATX_PWR", "Main power", 32, 30, 0, 0),
    ("PCIE_8PIN_PWR", "Auxiliary power", 48, 34, 0, 0),
    ("U20G_C9", "Front USB-C", 44, 33, 0, 0),
    ("F_PANEL", "Power and lights", 12, 25, 0, 0),
    ("U5G_E34", "Front USB-A", 40, 32, 0, 0),
    ("CHA_FAN2", "Lower case fan", 68, 45, 0, 0),
    ("F_AUDIO", "Headset jacks", 8, 24, 0, 0),
]
for i, (n, label, t, shot, x, y) in enumerate(spots):
    u, v = pts[n]
    if i == 0:
        u = round((u + pts["CPU_12V_2"][0]) / 2)
    spots[i] = [n, label, t, shots[shot - 1]["body"], round(u / 25.6, 4), round(v / 32, 4)]
Path("index.html").write_text(
    """<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Bench PC / Z890 Hero cable guide</title>
<style>
*{box-sizing:border-box}body{margin:0;background:#0b111b;color:#f1f5f9;font:16px "Avenir Next",system-ui,sans-serif}main{width:min(1300px,94%);margin:auto;padding:26px 0}header,footer{display:flex;align-items:center;justify-content:space-between;gap:16px;flex-wrap:wrap}header{border-bottom:1px solid #293645;padding-bottom:20px;margin-bottom:24px}a{color:#8bf0d6;text-underline-offset:4px}h1,h2,p{margin:0}h1{font-size:clamp(21px,2.15vw,33px);letter-spacing:-.6px}h2{font-size:24px;line-height:1.25}small,.mono{font:600 12px ui-monospace,monospace;letter-spacing:1px;color:#84ecd5}section{display:grid;grid-template-columns:40% 1fr;gap:3%}figure{position:relative;margin:0;align-self:start;background:radial-gradient(#354253,#151e2b 75%);border-radius:18px}figure img{width:100%;display:block}button{cursor:pointer;font:inherit;color:inherit;border:0}figure button{position:absolute;transform:translate(-50%,-50%);border-radius:50%;background:#15202b;color:#aeffeb;font:bold 14px ui-monospace,monospace;border:2px solid currentColor;width:30px;height:30px;padding:0;box-shadow:0 0 0 3px #02101ca6}button[aria-pressed=true]{color:#112128;background:#8df6dd;border-color:#e4fff7}button:focus-visible{outline:3px solid #ffc165;outline-offset:3px}video{display:block;width:100%;background:black;aspect-ratio:16/9;border-radius:15px}article{padding-top:16px}article p{font-size:17px;color:#b3c5d8;margin:6px 0 15px}nav{display:grid;grid-template-columns:repeat(3,1fr);gap:7px}nav button{display:flex;align-items:center;gap:10px;text-align:left;border-radius:8px;padding:12px;background:#1a2635;font-size:14px;font-weight:600}nav b{font:12px ui-monospace,monospace;opacity:.78}button:hover{filter:brightness(1.22)}footer{color:#a4b6ca;font-size:14px;margin:24px 0}aside{display:flex;gap:20px}#time{display:inline-block;margin-bottom:7px}
@media(max-width:850px){section{display:flex;flex-direction:column;gap:20px}article{display:contents}figure{width:min(100%,520px);margin:auto;order:2}video{order:0}#note{order:1}#note p{margin:0}nav{order:3;grid-template-columns:repeat(2,1fr)}figure button{width:25px;height:25px;font-size:12px}main{padding:15px 0}}
</style><main><header><div><small>BENCH PC &nbsp; / &nbsp; CABLE GUIDE</small><h1>ROG Maximus Z890 Hero</h1></div><aside><a href="Bench-PC.mp4">Full build</a><a href="Cables.mp4">Cable film</a></aside></header>
<section><figure><img alt="ASUS ATX motherboard, rear ports on the left. Select a numbered point to play that connection." src="portraits/05-Z890-HERO.png"></figure><article><video preload="metadata" controls playsinline src="Cables.mp4" poster="proofs/usb.jpg"></video><div id="note" aria-live="polite"><span id="time" class="mono">76 SECONDS &nbsp; / &nbsp; 11 VIEWS</span><h2>Select a connector</h2><p>Use the numbered board or choose a lead below to jump to the close-up.</p></div><nav aria-label="Cable scenes"></nav></article></section>
<footer>Independent 3D reconstruction. Cable bends and internal details are illustrative.<a href="portraits/07-Headers.png">Inspect the plugs</a><span>@rollerdill</span></footer></main>
<script>
const spots="""
    + json.dumps(spots)
    + """;
const film=document.querySelector('video'),pins=document.querySelector('figure'),list=document.querySelector('nav');
function focusSpot(i){
 const [header,label,t,description]=spots[i];
 document.querySelectorAll('button').forEach(b=>b.setAttribute('aria-pressed',String(Number(b.dataset.id)===i)));
 document.querySelector('#time').textContent=Math.floor(t/60)+':'+String(t%60).padStart(2,'0')+'   /   '+(i===0?'CPU_12V_1 + CPU_12V_2':header);
 document.querySelector('h2').textContent=label;document.querySelector('article p').textContent=description;
}
let current=-1;
film.addEventListener('timeupdate',()=>{
 if(film.seeking || (!film.currentTime && film.paused))return;
 const bin=Math.min(18,Math.floor(film.currentTime/4));
 const i=[1,2,10,7,-1,-1,-1,0,4,7,8,6,5,-1,-1,-1,3,9,-1][bin];
 if(current===bin)return;
 current=bin;
 if(i>=0)focusSpot(i);
 else{
   document.querySelectorAll('button').forEach(b=>b.setAttribute('aria-pressed','false'));
   document.querySelector('#time').textContent='CABLE GUIDE   /   DETAIL';
   document.querySelector('h2').textContent=bin<=6?'Modular power supply':bin===13?'12V lighting':bin===18?'Power switch':'Graphics power';
   document.querySelector('article p').textContent=bin<=6?'Follow the plug on the power supply side.':bin===13?'This lighting lead stays unplugged.':bin===18?'The front switch lights up.':'The graphics cable runs from the supply to the card.';
 }
 if(bin===9){document.querySelector('h2').textContent='Drive LED and reset';document.querySelector('article p').textContent='The lower row starts at pin 1. Leave the end pin free.';document.querySelector('#time').textContent='0:36   /   F_PANEL';}
});
function choose(i){
 const [header,label,t,description]=spots[i];
 current=Math.floor(t/4);
 focusSpot(i);
 film.currentTime=t;film.play().catch(()=>document.querySelector('article p').textContent=description+' Press Play to continue.');
 if(innerWidth<=850)film.scrollIntoView({block:'start'});
}
spots.forEach(([header,label,t,description,x,y],i)=>{
 for(const area of [pins,list]){
  const b=document.createElement('button');b.dataset.id=i;b.title=header+' · '+label;b.setAttribute('aria-label',b.title);b.setAttribute('aria-pressed','false');
  if(area===pins){b.style.left=x+'%';b.style.top=y+'%';b.textContent=i+1;if(i===1)b.style.transform='translate(-80%,-50%)';if(i===2)b.style.transform='translate(-22%,-50%)';if(i===3)b.style.transform='translate(0%,-50%)';if(i===6)b.style.transform='translate(-50%,-32%)';}
  else b.innerHTML='<b>'+String(i+1).padStart(2,'0')+'</b>'+label;
  b.onclick=()=>choose(i);area.appendChild(b);
 }
});
</script></html>"""
)
