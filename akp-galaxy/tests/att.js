const B=require('./bench.js');const A=require('assert');const D='/tmp/claude-0/s/749353000087/scratchpad/';
(async()=>{const e=await B();await e.reset(null);
 const S0=JSON.parse(require('fs').readFileSync(D+'state6.json'));
 let p=await e.dev(S0,{base:S0,wait:4000});await p.setViewportSize({width:390,height:844});
 await p.click('#tabs button[data-t="years"]');await e.sleep(600);
 const card=k=>p.$eval(`[data-yr="${k}"]`,b=>b.innerText.replace(/\n/g,' | '));
 for(const k of ["MAY'22","SEPT'22","JAN'22","MAY'23","JAN'26","SEPT'25","MAY'26","JAN'23","SEPT'24"])console.log(k,'=>',await card(k));
 for(const k of ["MAY'22","SEPT'22","JAN'26","MAY'26"]){await p.click(`[data-yr="${k}"]`);await e.sleep(200);console.log('\n'+k+'\n'+(await p.$eval('.atp',x=>x.innerText)).slice(0,900))}
 await p.click('[data-ag="s"]>summary');await p.$eval('.atp',x=>x.scrollIntoView({block:'start'}));await e.sleep(200);await p.screenshot({path:D+'att.png'});
 await p.$eval(`[data-yr="MAY'26"]`,x=>x.scrollIntoView({block:'center'}));await p.screenshot({path:D+'att_card.png'});
 await p.evaluate(()=>renderYears());A.ok(await p.$('[data-ag="s"][open]'),'stays open on refresh');
 const reps=S0.reports.length,ov=await p.evaluate(()=>document.documentElement.scrollWidth-innerWidth);A.ok(ov<=0,'overflow '+ov);
 await p.click('[data-ag="s"]>[data-att]');await e.sleep(400);const q=await p.evaluate(()=>{const b=__qs().qb;return{n:b.items.length,k:b.kind}});console.log(q);A.equal(q.k,'again');
 A.deepEqual(p.errs,[]);
 // part-way paper: shows progress, practise needs a second tap
 const SEED=JSON.parse(require('fs').readFileSync(__dirname+'/../seed.json')),P=SEED.questions.filter(q=>/^MAY'26/.test(q.paper||''));
 const open=async(cq,add)=>{await e.reset(null);const s=e.C(S0);s.cq=cq?[cq]:[];s.sv=Date.now();if(add)s.reports.push(add);const x=await e.dev(s,{base:s,wait:4000});await x.setViewportSize({width:390,height:844});return x};
 const cq=(ids,n,o)=>Object.assign({qid:'t'+n+ids.length,ids,i:n,kind:'',paper:'',res:ids.slice(0,n).map(id=>({id,ok:true,pick:'A'})),logs:{},day:'2027-01-01',ts:Date.now()},o);
 p=await open(cq(P.map(q=>q.id),5,{paper:"MAY'26"}));await p.click('#tabs button[data-t="years"]');await e.sleep(400);
 console.log(await card("MAY'26"));await p.click(`[data-yr="MAY'26"]`);await p.click('[data-ag="n"]>summary');await p.click('[data-ag="n"]>[data-att]');
 console.log(await p.$eval('[data-ag="n"]>[data-att]',b=>b.textContent));await p.click('[data-ag="n"]>[data-att]');await e.sleep(300);A.equal(await p.evaluate(()=>__qs().qb.kind),'again');A.deepEqual(p.errs,[]);
 // third attempt report
 p=await open(null,{d:'2027-01-13',papers:["MAY'26"],n:79,ok:75,areas:[],u:0,uok:0,wrong:P.slice(0,4).map(q=>q.id)});await p.click('#tabs button[data-t="years"]');await e.sleep(400);console.log(await card("MAY'26"));A.deepEqual(p.errs,[]);
 // labelled X-ray
 p=await open(cq(['q:828edb8340'],0,{kind:'again'}));if(!await p.$('#qbrun figure.ecg')){await p.click('#tabs button[data-t="quiz"]');await e.sleep(500)}
 A.equal(await p.$$eval('#qbrun figure.ecg',x=>x.length),1);await (await p.$('#qbrun figure.ecg')).screenshot({path:D+'xr1.png'});
 await p.click('#qbrun [data-ecg]');await e.sleep(600);await p.screenshot({path:D+'xr2.png'});await p.click('#ecgx');
 await p.click('#qbrun [data-qo]');await e.sleep(700);if(await p.$('#qbcheck'))await p.click('#qbcheck');await e.sleep(700);
 const F=await p.$$('#qbrun figure.ecg');console.log('figures after',F.length);await F[F.length-1].screenshot({path:D+'xr3.png'});
 await (await F[F.length-1].$('[data-ecg]')).click();await e.sleep(300);A.equal(await p.$eval('#ecgvi',i=>i.style.clipPath),'');
 A.deepEqual(p.errs,[]);console.log('PASS att');await e.close()})().catch(x=>{console.log('FAIL',x.message);process.exit(1)});
