const {chromium,devices}=require('playwright');const zlib=require('zlib');const fs=require('fs');
const R0=JSON.parse(fs.readFileSync(__dirname+'/../state_1550b.json'));
(async()=>{const br=await chromium.launch();const out={};
 for(const [name,opt] of [['laptop',{viewport:{width:1280,height:800}}],['phone',devices['iPhone 13']]]){
  const ctx=await br.newContext(opt);const p=await ctx.newPage();const errs=[];
  p.on('pageerror',e=>errs.push('PAGEERR '+e.message+' @'+(e.stack||'').split('\n')[1]));p.on('console',m=>{if(m.type()==='error')errs.push('CONSOLE '+m.text().slice(0,160))});
  p.on('requestfailed',r=>errs.push('REQFAIL '+r.url().slice(-60)));p.on('response',r=>{if(r.status()>=400)errs.push('HTTP'+r.status()+' '+r.url().slice(-60))});
  await p.addInitScript(l=>{localStorage.setItem('akp-galaxy-v1',l)},JSON.stringify(R0));
  await p.goto('http://localhost:8791/index.html');await p.waitForTimeout(2500);
  const tabs=await p.$$eval('#tabs button',b=>b.map(x=>[x.dataset.t,x.textContent.trim()]));
  for(const [t,label] of tabs){const before=errs.length;await p.click(`#tabs button[data-t="${t}"]`).catch(e=>errs.push('CLICKFAIL '+t));await p.waitForTimeout(900);
   const vis=await p.evaluate(()=>{const o=[];document.querySelectorAll('section,.tab,[id^="tab-"]').forEach(s=>{if(s.offsetParent)o.push(s.id||s.className)});return o.slice(0,4)});
   const ov=await p.evaluate(()=>document.documentElement.scrollWidth>innerWidth+2);
   if(name==='phone'||errs.length>before||ov)console.log(name,t,label,'visible:',vis.join(','),ov?'HORIZONTAL OVERFLOW':'',errs.slice(before).join(' || '));
   await p.screenshot({path:`${__dirname}/sm_${name}_${t}.png`});}
  out[name]=errs;console.log(name,'total errors',errs.length);errs.slice(0,15).forEach(e=>console.log('  ',e));await ctx.close()}
 await br.close()})();
