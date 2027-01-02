const B=require('./bench.js');const A=require('assert');const D='/tmp/claude-0/s/749353000087/scratchpad/';
(async()=>{const e=await B();const S0=JSON.parse(require('fs').readFileSync(D+'state6.json'));
 const ask=async(id,shot)=>{await e.reset(null);const s=e.C(S0);s.cq=[{qid:'t'+id,ids:[id],i:0,kind:'again',paper:'',res:[],logs:{},day:'2027-01-02',ts:Date.now()}];s.sv=Date.now();const p=await e.dev(s,{base:s,wait:3500});await p.setViewportSize({width:390,height:844});
  if(!await p.$('#qbrun [data-qo]')){await p.click('#tabs button[data-t="quiz"]');await e.sleep(500)}
  A.equal((await p.$$('#qbrun figure.ecg')).length,0,'no picture before answering');await p.click('#qbrun [data-qo]');await e.sleep(700);
  const t=await p.$eval('#qbrun',x=>x.innerText);A.ok(!/tutor taught differently/.test(t));await p.$eval('#qbrun .a',x=>x.scrollIntoView());await p.screenshot({path:D+shot});A.deepEqual(p.errs,[]);return[p,t]};
 let [p,t]=await ask('q:cb190f8d13','note1.png');A.ok(/What your lecture said/.test(t));A.ok(!/added so that only/.test(t),'note folded');
 [p,t]=await ask('q:3597ee7c0a','note2.png');A.equal((await p.$$('#qbrun figure.ecg')).length,1);
 await p.click('#tabs button[data-t="misses"]');await e.sleep(600);A.ok(!/tutor taught differently/.test(await p.evaluate(()=>document.body.innerText)));
 await p.click('#tabs button[data-t="years"]');await e.sleep(600);await p.click(`[data-yr="JAN'26"]`);await e.sleep(300);console.log((await p.$eval('.atp',x=>x.innerText)).slice(0,260).replace(/\n/g,' | '));
 console.log('PASS note');await e.close()})().catch(x=>{console.log('FAIL',x.message);process.exit(1)});
