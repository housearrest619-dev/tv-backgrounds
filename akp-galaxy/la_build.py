import json, html, sys
cards = json.load(open(sys.argv[1]))
imgs = json.load(open(sys.argv[2])) if len(sys.argv) > 2 else {}
data = json.dumps({"cards": cards, "imgs": imgs}, ensure_ascii=False).replace("</", "<\\/")
page = r'''<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>Look-alike cards</title>
<style>
:root{color-scheme:dark;--bg:#060a17;--panel:#0e1426;--line:#1f2a44;--ink:#e8ecf7;--mut:#93a0bd;--hi:#ffd27a;--ok:#7be0a8;--blue:#a8d8ff}
*{box-sizing:border-box}
body{margin:0;background:var(--bg);color:var(--ink);font:16px/1.5 system-ui,-apple-system,"Segoe UI",sans-serif}
.wrap{max-width:980px;margin:0 auto;padding:12px}
.chips{display:flex;flex-wrap:wrap;gap:6px;margin-bottom:10px}
button{font:inherit;color:var(--ink);background:var(--panel);border:1px solid var(--line);border-radius:999px;padding:6px 12px;cursor:pointer;min-height:36px}
button.on{background:var(--hi);color:#1a1300;border-color:var(--hi);font-weight:600}
button:focus-visible{outline:2px solid var(--blue);outline-offset:2px}
h2{margin:6px 0 4px;font-size:22px}
.lab{display:inline-block;font-size:12px;color:var(--mut);border:1px solid var(--line);border-radius:6px;padding:1px 6px}
.rule{background:#1b2440;border-left:4px solid var(--hi);border-radius:8px;padding:10px 12px;margin:10px 0;font-size:17px}
.modes{display:flex;gap:6px;flex-wrap:wrap;margin:8px 0}
.tw{overflow-x:auto}
table{border-collapse:collapse;width:100%;min-width:560px;background:var(--panel);border-radius:10px;overflow:hidden}
th,td{border-bottom:1px solid var(--line);padding:9px 10px;text-align:left;vertical-align:top}
th{color:var(--mut);font-weight:600;font-size:13px;text-transform:uppercase;letter-spacing:.04em}
td:first-child{font-weight:600;color:var(--blue);width:22%}
td.hid{cursor:pointer;color:transparent;background:repeating-linear-gradient(45deg,#18213a 0 8px,#141c33 8px 16px);position:relative}
td.hid::after{content:"tap to reveal";position:absolute;left:10px;top:9px;color:var(--mut);font-size:13px;font-weight:400}
.trap{margin:10px 0;padding:9px 12px;border:1px dashed #ff6b5b;border-radius:8px}
.trap b{color:#ff8f82}
.figs{display:flex;gap:10px;flex-wrap:wrap;margin:10px 0}
figure{margin:0;flex:1 1 220px;max-width:320px;background:var(--panel);border:1px solid var(--line);border-radius:10px;padding:6px}
figure img{width:100%;height:auto;border-radius:6px;background:#fff}
figcaption{font-size:13px;color:var(--mut)}
.src{font-size:13px;color:var(--mut);margin-top:12px}
.score{color:var(--ok);font-size:14px;margin-left:6px}
@media (prefers-reduced-motion:no-preference){td.shown{animation:f .25s}@keyframes f{from{background:#2a3558}to{background:transparent}}}
</style></head><body><div class="wrap">
<div class="chips" id="chips" role="tablist" aria-label="Look-alike cards"></div>
<div id="card"></div>
</div>
<script>
const D=__DATA__;const C=D.cards;const $=s=>document.querySelector(s);
const esc=s=>String(s).replace(/[&<>"]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]));
let cur=0,mode='learn';try{cur=Math.min(C.length-1,+localStorage.getItem('la_cur')||0)}catch(e){}
function chips(){$('#chips').innerHTML=C.map((c,i)=>`<button role="tab" aria-selected="${i===cur}" class="${i===cur?'on':''}" data-i="${i}">${i+1}. ${esc(c.title)}</button>`).join('')}
function render(){const c=C[cur];const hideCol=mode==='test'?1:mode==='name'?0:-1;
 const figs=(D.imgs[c.id]||[]).map(f=>`<figure><img src="${esc(f.src)}" alt="${esc(f.alt)}" loading="lazy"><figcaption>${esc(f.cap)}<br>Image: ${f.link?`<a href="${esc(f.link)}" target="_blank" rel="noopener" style="color:#a8d8ff">${esc(f.by)}</a>`:esc(f.by)}, ${esc(f.lic)}, via ${esc(f.via)}</figcaption></figure>`).join('');
 $('#card').innerHTML=`<h2>${esc(c.title)}</h2><span class="lab">Claude explanation, board-checked · ${esc(c.topic)}</span>
 <div class="modes" role="group" aria-label="Mode">${[['learn','Learn'],['test','Test me: hide the clincher'],['name','Name it: hide the condition']].map(m=>`<button data-m="${m[0]}" class="${mode===m[0]?'on':''}" aria-pressed="${mode===m[0]}">${m[1]}</button>`).join('')}<span class="score" id="sc"></span></div>
 ${mode==='learn'?`<div class="rule"><b>The one rule:</b> ${esc(c.rule)}</div>`:`<div class="rule">Say the answer out loud, then tap the striped cell to check.</div>`}
 ${figs?`<div class="figs">${figs}</div>`:''}
 <div class="tw"><table><thead><tr>${c.cols.map(h=>`<th scope="col">${esc(h)}</th>`).join('')}</tr></thead><tbody>${(mode==='learn'||c.ord?c.rows:shuf(c.rows)).map(r=>`<tr>${r.map((v,j)=>`<td class="${j===hideCol?'hid':''}" ${j===hideCol?'tabindex="0" role="button" aria-label="Hidden. Tap to reveal"':''}>${esc(v)}</td>`).join('')}</tr>`).join('')}</tbody></table></div>
 <div class="trap"><b>Trap:</b> ${esc(c.trap)}</div>
 <div class="src">UK sources: ${esc(c.src)}</div>`;sc()}
function shuf(a){a=a.slice();for(let i=a.length-1;i>0;i--){const j=Math.floor(Math.random()*(i+1));[a[i],a[j]]=[a[j],a[i]]}return a}
function sc(){const h=document.querySelectorAll('td.hid').length,s=document.querySelectorAll('td.shown').length;$('#sc').textContent=mode==='learn'?'':`${s} of ${h+s} revealed`}
function reveal(td){td.classList.remove('hid');td.classList.add('shown');td.removeAttribute('role');td.removeAttribute('aria-label');sc()}
document.addEventListener('click',e=>{const b=e.target.closest('button');if(b&&b.dataset.i!=null){cur=+b.dataset.i;try{localStorage.setItem('la_cur',cur)}catch(x){}chips();render();scrollTo(0,0)}else if(b&&b.dataset.m){mode=b.dataset.m;render()}else{const td=e.target.closest('td.hid');if(td)reveal(td)}});
document.addEventListener('keydown',e=>{const td=e.target.closest&&e.target.closest('td.hid');if(td&&(e.key==='Enter'||e.key===' ')){e.preventDefault();reveal(td)}});
chips();render();
</script></body></html>'''
open(sys.argv[3] if len(sys.argv) > 3 else "lookalike.html", "w").write(page.replace("__DATA__", data))
