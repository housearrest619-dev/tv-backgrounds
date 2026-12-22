// usage: node frames.js <url> <outdir>
const {chromium}=require('playwright');const fs=require('fs');
(async()=>{const [url,out]=process.argv.slice(2);fs.mkdirSync(out,{recursive:true});
const b=await chromium.launch();const p=await b.newPage({viewport:{width:1280,height:720},deviceScaleFactor:1});
await p.goto(url);await p.waitForTimeout(800);
await p.addStyleTag({content:`*{animation:none!important;transition:none!important}
body{background:#0b1020}main{max-width:none;width:1280px;height:720px;padding:0;display:grid;grid-template-columns:720px 1fr;grid-template-rows:auto 1fr;gap:0 28px;box-sizing:border-box;padding:24px 28px}
h1{grid-column:1/-1;font-size:28px;margin:0 0 12px}.meta,.bar,.dots,.row,.key,.credit{display:none!important}
.stage{grid-column:1;grid-row:2;margin:0;height:610px;display:flex;align-items:center;justify-content:center;position:relative}
.stage img{max-height:610px;width:auto!important;max-width:720px}
.cap{grid-column:2;grid-row:2;font-size:30px;line-height:1.45;align-self:center;min-height:0;padding:26px}
.wm{position:fixed;right:24px;bottom:14px;color:#8f9ac0;font-size:15px}`});
await p.evaluate(()=>{playing=false;voice=false;if(window.speechSynthesis)speechSynthesis.cancel();
 const st=document.getElementById('stage'),img=document.getElementById('img'),ov=document.getElementById('ov');
 const fit=()=>{ov.style.width=img.clientWidth+'px';ov.style.height=img.clientHeight+'px';ov.style.left=img.offsetLeft+'px';ov.style.top=img.offsetTop+'px';ov.style.inset='auto'};
 window.__fit=fit;const d=document.createElement('div');d.className='wm';d.textContent='Claude explanation, board-checked';document.body.appendChild(d)});
const n=await p.evaluate(()=>S.length);const narr={};
for(let k=0;k<n;k++){await p.evaluate(k=>{i=k;show();if(window.speechSynthesis)speechSynthesis.cancel()},k);
 await p.waitForFunction(()=>document.getElementById('img').complete);await p.waitForTimeout(300);await p.evaluate(()=>__fit());
 const id='s'+String(k+1).padStart(2,'0');await p.screenshot({path:`${out}/${id}.png`});
 narr[id]=await p.evaluate(k=>S[k].t.replace(/<[^>]+>/g,'').replace(/→/g,' leads to ').replace(/O₂/g,'oxygen').replace(/CO₂/g,'carbon dioxide').replace(/\bP2\b/g,'P 2').replace(/\bCXR\b/g,'chest X-ray'),k)}
// final exam-trick card
await p.evaluate(()=>{const k=document.querySelector('.key');document.querySelector('main').innerHTML='<h1 style="grid-column:1/-1">'+document.querySelector('h1').textContent+'</h1><div style="grid-column:1/-1;font-size:32px;line-height:1.5;background:#14301f;border:2px solid #2f7a4a;border-radius:16px;padding:30px">'+k.innerHTML+'</div>'});
await p.screenshot({path:`${out}/s${String(n+1).padStart(2,'0')}.png`});
narr['s'+String(n+1).padStart(2,'0')]=await p.evaluate(()=>document.querySelector('main div').innerText.replace(/→/g,' leads to ').replace(/\bP2\b/g,'P 2').replace(/&gt;/g,' more than ').replace(/>/g,' more than '));
fs.writeFileSync(`${out}/narr.json`,JSON.stringify(narr,null,1));await b.close()})();
