const B=require('./bench.js');const A=require('assert');const D='/tmp/claude-0/s/749353000087/scratchpad/';
(async()=>{const e=await B();const S0=JSON.parse(require('fs').readFileSync(D+'state6.json'));
 const open=async f=>{await e.reset(null);const s=e.C(S0);if(f)f(s);s.sv=Date.now();const p=await e.dev(s,{base:s,wait:3500});await p.setViewportSize({width:390,height:844});await p.click('#tabs button[data-t="years"]');await e.sleep(400);return p};
 const card=(p,k)=>p.$eval(`[data-yr="${k}"]`,b=>b.innerText.replace(/\n/g,' | '));
 const H=36e5;
 for(const late of [0,1]){ // late: the earlier answers are older than 36 h
  const p=await open(late?s=>{s.al.forEach(a=>a[3]-=40*H);const r=s.reports[s.reports.length-1];r.d=new Date(Date.now()-44*H).toISOString().slice(0,10)}:null);
  await p.click(`[data-yr="JAN'26"]`);await e.sleep(200);const b=await p.$('[data-fin]');A.ok(b,'button');console.log(await b.innerText());
  if(!late){await p.$eval('.atp',x=>x.scrollIntoView());await p.screenshot({path:D+'left.png'})}
  await b.click();await e.sleep(400);const n=await p.evaluate(()=>__qs().qb.items.length);A.equal(n,15);
  for(let i=0;i<n;i++){if(await p.$('#qbrun [data-qo]')){await p.click('#qbrun [data-qo]');if(await p.$('#qbcheck')){const o=await p.$$('#qbrun [data-qo]');await o[1].click();if(await p.$('#qbcheck'))await p.click('#qbcheck')}}else await p.click('#qbshow');await e.sleep(90);await p.click('#qbnext')}
  await e.sleep(500);const s=await e.local(p),r=s.reports[s.reports.length-1];console.log({n:r.n,ok:r.ok,skip:r.skip,cont:r.cont,w:r.wrong.length});A.equal(r.n,112);A.ok(!r.skip);A.ok(r.ok>=89);A.equal(r.wrong.length,112-r.ok);
  await p.click('#tabs button[data-t="years"]');await e.sleep(400);const c=await card(p,"JAN'26");console.log(c);A.ok(/3rd –/.test(c));A.ok(!await p.$('[data-fin]'));A.deepEqual(p.errs,[])}
 // next paper: Start with the box ticked gives the whole paper
 const p=await open();await p.click(`[data-yr="SEPT'25"]`);await p.click('#yrgo');await e.sleep(400);const q=await p.evaluate(()=>{const b=__qs().qb;return[b.items.length,b.paper]});console.log(q);A.deepEqual(q,[118,"SEPT'25"]);A.deepEqual(p.errs,[]);
 console.log('PASS left');await e.close()})().catch(x=>{console.log('FAIL',x.message);process.exit(1)});
