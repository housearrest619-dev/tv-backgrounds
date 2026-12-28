const B=require('./bench.js');const A=require('assert');
(async()=>{const e=await B();await e.reset(null);
 const S0=JSON.parse(require('fs').readFileSync('/tmp/claude-0/s/749353000087/scratchpad/state6.json'));
 const p=await e.dev(S0,{base:S0,wait:4000});
 const nag=()=>p.evaluate(()=>{const a=__nagS();return a&&{n:a.n,of:a.of}});
 const tab=t=>p.click(`#tabs button[data-t="${t}"]`);
 A.equal(await nag(),null,'idle at start');
 await tab('misses');await e.sleep(500);
 await p.click('[data-rs="misses:due"]');await e.sleep(300);let a=await nag();A.ok(a&&a.n===1,'mid round nags');
 await tab('years');A.equal(await nag(),null,'left half-done cards: no nag');
 await tab('misses');A.ok(await nag(),'back on cards: nags');
 await p.evaluate(()=>__uni());await e.sleep(1200);await p.screenshot({path:'/tmp/claude-0/s/749353000087/scratchpad/nag.png'});
 await p.click('#uni .nagstop');A.equal(await p.$('#uni'),null);A.equal(await nag(),null,'stopped');
 await p.click('[data-rx="misses"]');await p.click('[data-rs="misses:due"]');A.ok(await nag(),'new round nags again');
 await p.evaluate(()=>{const r=__qs().rv;r.i=r.ids.length});A.equal(await nag(),null,'finished cards: no nag');
 // quiz: 10 real questions through the app's own controls
 await tab('quiz');await e.sleep(500);
 await p.evaluate(()=>{const t=document.querySelector('#qb-topic');t.value=[...t.options].find(o=>/Cardiology/.test(o.textContent)).value;t.dispatchEvent(new Event('change',{bubbles:true}));document.querySelector('#qb-n').value='10'});
 await p.click('#qbgo');await e.sleep(500);const N=(await nag()).of;console.log('quiz length',N);
 for(let i=0;i<N;i++){A.ok(await nag(),'quiz q'+i);if(await p.$('#qbrun [data-qo]')){await p.click('#qbrun [data-qo]');if(await p.$('#qbcheck')){const o=await p.$$('#qbrun [data-qo]');for(const x of (await p.$$('#qbrun [data-qo]')).slice(1,2))await x.click();if(await p.$('#qbcheck'))await p.click('#qbcheck')}}else{await p.click('#qbshow');}await e.sleep(150);if(i<N-1)await p.click('#qbnext')}
 A.equal(await nag(),null,'last answered: no nag');await p.click('#qbnext');A.equal(await nag(),null,'results: no nag');
 for(const f of ['__uni','__mc','__astro']){await p.evaluate(f=>{document.querySelectorAll('#uni,#mc,#astro').forEach(x=>x.click());window[f]()},f);await e.sleep(300);A.ok(await p.$('.nagstop'),f);await p.click('.nagstop')}
 A.deepEqual(p.errs,[]);console.log('PASS nag');await e.close()})().catch(x=>{console.log('FAIL',x.message);process.exit(1)});
