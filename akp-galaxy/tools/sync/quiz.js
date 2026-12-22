const B=require('./bench.js');const A=require('assert');
(async()=>{const e=await B();const {R0,C,sleep,M}=e;const res=[];const T=async(n,f)=>{try{await f();res.push('PASS '+n)}catch(x){res.push('FAIL '+n+': '+x.message)}};
 const qs=p=>p.evaluate(()=>{const {qb}=window.__qs();return qb?{i:qb.i,n:qb.res.length,len:qb.items.length,paper:qb.paper||'',qid:qb.qid}:null});
 const answer=async p=>{await p.locator('[data-qo]').first().click();const c=p.locator('#qbcheck');if(await c.count())await c.click();await sleep(300)};
 const logs=async p=>(await e.local(p)).logs.filter(l=>l.note==='Quiz bank'&&l.date>='2026-12-15').reduce((a,l)=>a+l.done,0);
 await T('closing before Next does not double-count',async()=>{await e.reset(R0);const p=await e.dev(null);await p.click('#tabs button[data-t="quiz"]');
  await p.selectOption('#qb-paper',"MAY'25");await p.click('#qbgo');await sleep(500);await answer(p);const d1=await logs(p);
  await p.reload();await sleep(2500);const s=await qs(p);A.ok(s,'quiz not resumed');A.equal(s.i,1,'resumed at '+s.i);A.equal(s.n,1);A.equal(s.paper,"MAY'25");
  await answer(p);A.equal(await logs(p),d1+1,'double counted')});
 await T('paper started on old version still saves its report',async()=>{await e.reset(R0);const p0=await e.dev(null);
  const ids=await p0.evaluate(()=>{return null});
  // build old-format saved quiz: whole MAY'25, all but last answered, no paper/qid fields
  const seed=require('../fm2/seed.json');const L=seed.questions.filter(q=>String(q.paper).split(' part')[0]==="MAY'25").sort((a,b)=>String(a.paper).localeCompare(String(b.paper))||(a.n||0)-(b.n||0));
  const o={ids:L.map(q=>q.id),i:L.length-1,res:L.slice(0,-1).map(q=>({id:q.id,ok:true,pick:'A'})),logs:{},day:'2026-12-15',ts:Date.now()};
  await p0.evaluate(o=>{localStorage.setItem('akp-galaxy-quiz',JSON.stringify(o));location.reload()},o);await sleep(3000);
  const s=await qs(p0);A.ok(s&&s.paper==="MAY'25",'paper not inferred: '+JSON.stringify(s));const before=(await e.local(p0)).reports.length;
  await answer(p0);const nx=p0.locator('#qbnext');if(await nx.count())await nx.click();await sleep(800);
  const rs=(await e.local(p0)).reports;A.equal(rs.length,before+1,'no report');A.deepEqual(rs.at(-1).papers,["MAY'25"]);A.ok(Array.isArray(rs.at(-1).wrong))});
 await T('quiz finished on one device does not come back on another',async()=>{await e.reset(R0);const pa=await e.dev(null);const pb=await e.dev(null);
  await pa.click('#tabs button[data-t="quiz"]');await pa.selectOption('#qb-paper',"MAY'25");await pa.click('#qbgo');await sleep(500);await answer(pa);await pa.locator('#qbnext').click();await sleep(2500);
  // B picks up the quiz via sync, stores its own local copy
  await pb.reload();await sleep(3000);const sb=await qs(pb);A.ok(sb,'B did not see quiz');
  // A discards
  await pa.evaluate(()=>{});await pa.click('#tabs button[data-t="galaxy"]');await pa.reload();await sleep(2500);await pa.click('#tabs button[data-t="quiz"]');await sleep(500);
  const d=pa.locator('#qbdrop');if(await d.count())await d.click();else{await pa.locator('[data-qbfin]').click();await pa.locator('[data-qbfin]').click()}
  await sleep(3000);await pb.reload();await sleep(3000);const sb2=await qs(pb);A.ok(!sb2,'stale quiz came back on B')});
 await T('topic button after a paper starts the topic, not the paper',async()=>{await e.reset(R0);const p=await e.dev(null);await p.click('#tabs button[data-t="quiz"]');await p.selectOption('#qb-paper',"MAY'25");
  const b=p.locator('[data-qt]').first();if(!(await b.count())){await p.click('#tabs button[data-t="galaxy"]')}const bb=p.locator('[data-qt]').first();A.ok(await bb.count(),'no topic button found');await p.$eval('[data-qt]',b=>b.click());await sleep(600);const s=await qs(p);A.equal(s.paper,'');A.ok(s.len<=10,'len '+s.len)});
 for(const p of e.pages)if(p.errs.length)res.push('PAGE ERRORS '+p.errs.join(' | '));
 res.forEach(x=>console.log(x));await e.close()})();
