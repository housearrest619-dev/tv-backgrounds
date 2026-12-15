const B=require('./bench.js');const A=require('assert');
(async()=>{const e=await B();const {R0,C,mk,sleep,M}=e;const res=[];const T=async(n,f)=>{try{await f();res.push('PASS '+n)}catch(x){res.push('FAIL '+n+': '+x.message)}};
 // 1 basic two-device merge + deletion + edit
 await T('two devices merge, deletion and edit kept',async()=>{await e.reset(R0);const del=R0.misses[0].id;
  const R1=C(R0);R1.misses=R1.misses.filter(m=>m.id!==del);R1.misses.push(mk('tA'));R1.sv+=10;await e.reset(R1);
  const LB=C(R0);LB.misses.push(mk('tB'));LB.misses[1].box=4;LB.sv+=5;const p=await e.dev(LB,{base:R0});
  const r=e.remote();const ids=new Set(r.misses.map(m=>m.id));A.ok(ids.has('tA')&&ids.has('tB')&&!ids.has(del));A.equal(r.misses.find(m=>m.id===R0.misses[1].id).box,4);A.deepEqual(p.errs,[])});
 // 2 failed read never writes
 await T('failed account read never overwrites',async()=>{await e.reset(R0);const before=JSON.stringify(e.docs);e.fail.get=k=>k===M;
  const L=C(R0);L.misses=L.misses.slice(0,5);L.sv+=100;const p=await e.dev(L,{wait:3000});
  A.equal(JSON.stringify(e.docs),before,'account changed');A.ok(await p.isVisible('#savebar'),'red bar not shown');e.fail.get=null;
  await sleep(21500);A.equal(e.remote().misses.length,R0.misses.length,'misses lost after recovery')});
 // 3 fresh device + failed read: no seed duplicates
 await T('fresh device with failed read adds no duplicates',async()=>{await e.reset(R0);e.fail.get=k=>k===M;const p=await e.dev(null,{wait:3000});
  const L=await e.local(p).catch(()=>null);A.ok(!L||!(L.misses||[]).length,'seeded while offline');e.fail.get=null;await sleep(21500);
  const r=e.remote();A.equal(r.misses.length,R0.misses.length,'duplicates: '+r.misses.length);A.equal(r.topics.length,R0.topics.length)});
 // 4 partial chunk save: main fails -> remote still readable
 await T('half-finished split save leaves account readable',async()=>{const html=require('fs').readFileSync(__dirname+'/../fm2/index.html','utf8').replace('const CH=180000','const CH=20000');
  await e.reset(R0);const L0=C(R0);L0.misses.push(mk('t0'));L0.sv=Date.now();const p0=await e.dev(L0,{html});A.ok(e.docs[M].more>0,'not split');const good=e.remote();
  e.fail.set=k=>k===M;const L=await e.local(p0);L.misses.push(mk('tX'));L.sv=Date.now();const p=await e.dev(L,{html,base:null,wait:3000});
  A.deepEqual(e.remote().misses.length,good.misses.length,'remote unreadable or changed');e.fail.set=null;await sleep(21500);A.ok(e.remote().misses.some(m=>m.id==='tX'),'not saved after recovery')});
 // 5 concurrent writes: both devices' new items survive
 await T('two devices saving at the same moment lose nothing',async()=>{await e.reset(R0);const pa=await e.dev(null);const pb=await e.dev(null);
  e.delay[M]=1500;
  const LA=await e.local(pa);LA.misses.push(mk('cA'));LA.sv=Date.now();const LB=await e.local(pb);LB.misses.push(mk('cB'));LB.sv=Date.now();
  await Promise.all([pa.evaluate(l=>{localStorage.setItem('akp-galaxy-v1',l);location.reload()},JSON.stringify(LA)),pb.evaluate(l=>{localStorage.setItem('akp-galaxy-v1',l);location.reload()},JSON.stringify(LB))]);
  await sleep(14000);e.delay[M]=0;await sleep(4000);const ids=new Set(e.remote().misses.map(m=>m.id));A.ok(ids.has('cA')&&ids.has('cB'),'A:'+ids.has('cA')+' B:'+ids.has('cB'))});
 // 6 unknown field kept
 await T('field from a newer version is never deleted',async()=>{const R=C(R0);R.future={x:1};await e.reset(R);const L=C(R0);L.misses.push(mk('tF'));L.sv=Date.now();await e.dev(L,{base:R0});
  const r=e.remote();A.deepEqual(r.future,{x:1});A.ok(r.misses.some(m=>m.id==='tF'))});
 // 7 first sync without base: newer local progress wins
 await T('first sync: newer progress on this device is kept',async()=>{await e.reset(R0);const L=C(R0);L.misses[2].box=3;L.misses[2].resolved=true;L.sv=R0.sv+1e6;await e.dev(L);
  const m=e.remote().misses.find(x=>x.id===R0.misses[2].id);A.equal(m.box,3)});
 // 8 own write echo does not loop
 await T('no endless re-saving',async()=>{await e.reset(R0);const p=await e.dev(null);const v1=e.docs[M].id;await sleep(3000);A.equal(e.docs[M].id,v1,'kept rewriting')});
 res.forEach(x=>console.log(x));await e.close()})();
