const B=require('./bench.js');const A=require('assert');
(async()=>{const e=await B();const {R0,sleep}=e;let out='';
 try{await e.reset(R0);const p=await e.dev(null);await p.click('#tabs button[data-t="quiz"]');
  const answer=async()=>{await p.locator('[data-qo]').first().click();const c=p.locator('#qbcheck');if(await c.count())await c.click();await sleep(150);const n=p.locator('#qbnext');if(await n.count())await n.click();await sleep(150);const k=p.locator('#sbskip');if(await k.count()){await k.click();await sleep(150)}};
  await p.selectOption('#qb-paper',"JAN'25");await p.click('#qbgo');await sleep(500);
  for(let k=0;k<2;k++)await answer();
  // kicked out: start the same paper again, only the questions not yet done (like the yearly-set "skip done" box)
  await p.selectOption('#qb-paper',"JAN'25");await p.click('#qbgo');await sleep(500);
  await p.evaluate(()=>{const {qb}=window.__qs();qb.items=qb.items.slice(2);qb.i=0});
  for(let k=0;k<20;k++)await answer();
  const f=p.locator('[data-qbfin]');await f.click();await sleep(100);await p.locator('[data-qbfin]').click();await sleep(800);
  const r=(await e.local(p)).reports.slice(-1)[0];out=JSON.stringify({n:r.n,ok:r.ok,skip:r.skip,wrong:r.wrong.length,papers:r.papers});
  A.equal(r.n,117);A.equal(r.skip,95);A.equal(r.wrong.length+r.ok,22);
  const t=await p.locator('#qbrun').innerText();A.ok(/whole JAN'25 paper/.test(t),'no whole-paper note');A.ok(/2 answers from your earlier session/.test(t),t.slice(0,300));
  console.log('PASS',out)}catch(x){console.log('FAIL',x.message,out)}
 await e.close?.();process.exit(0)})();
