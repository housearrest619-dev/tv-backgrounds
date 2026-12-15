const {chromium}=require('playwright');const zlib=require('zlib');const fs=require('fs');
const z=o=>zlib.gzipSync(Buffer.from(JSON.stringify(o))).toString('base64');const uz=s=>JSON.parse(zlib.gunzipSync(Buffer.from(s,'base64')));
const R0=JSON.parse(fs.readFileSync(__dirname+'/../state_now.json'));const C=x=>JSON.parse(JSON.stringify(x));
let doc={z:z(R0),v:3};const pages=[];
const mk=(id,extra)=>({id,topicId:R0.topics[0].id,q:'TEST '+id,a:'A',box:0,due:'2026-12-15',created:1,resolved:false,source:'test',...extra});
(async()=>{const br=await chromium.launch();
 async function dev(local,base){const ctx=await br.newContext();const p=await ctx.newPage();pages.push(p);
  await p.exposeBinding('__dbGet',()=>doc);await p.exposeBinding('__dbSet',async(_,d)=>{doc=d;for(const q of pages)q.evaluate(d=>window.__fire&&window.__fire(d),d).catch(()=>{})});
  await p.addInitScript(([l,b])=>{if(l)localStorage.setItem('akp-galaxy-v1',l);if(b)localStorage.setItem('akp-galaxy-v1-base',b);
   const cbs=[];const snap=d=>({exists:!!d,data:()=>d,metadata:{fromCache:false}});window.__fire=d=>cbs.forEach(c=>c(snap(d)));
   const ref={get:async()=>snap(await __dbGet()),set:async d=>{await __dbSet(d)},onSnapshot:(c)=>{cbs.push(c);__dbGet().then(d=>c(snap(d)));return()=>{}}};
   window.claude={use:async n=>n==='db'?{doc:()=>ref}:n==='user'?{id:async()=>'u1'}:null}},[local&&JSON.stringify(local),base&&JSON.stringify(base)]);
  p.on('pageerror',e=>console.log('PAGEERR',e.message));await p.goto('http://localhost:8791/index.html');return p}
 // A wrote: add tA, rans qA, delete first miss
 const del=R0.misses[0].id;const R1=C(R0);R1.misses=R1.misses.filter(m=>m.id!==del);R1.misses.push(mk('tA'));R1.rans.qA=1;R1.xp+=5;R1.sv+=10;doc={z:z(R1),v:3};
 // B offline edit on stale copy
 const LB=C(R0);LB.misses.push(mk('tB'));LB.rans.qB=0;LB.misses[1].box=4;LB.xp+=3;LB.sv+=5;
 const B=await dev(LB,R0);await B.waitForTimeout(4000);
 let D=uz(doc.z);const ids=new Set(D.misses.map(m=>m.id));
 const r1={tA:ids.has('tA'),tB:ids.has('tB'),delGone:!ids.has(del),qA:D.rans.qA,qB:D.rans.qB,box:D.misses.find(m=>m.id===R0.misses[1].id).box,xp:[D.xp,R0.xp]};console.log('step1',JSON.stringify(r1));
 // A writes again (adds tA2) -> B must adopt
 const R2=C(D);R2.misses.push(mk('tA2'));R2.sv+=10;await B.evaluate(d=>window.__fire(d),{z:z(R2),v:3});doc={z:z(R2),v:3};await B.waitForTimeout(2500);
 const LBs=JSON.parse(await B.evaluate(()=>localStorage.getItem('akp-galaxy-v1')));console.log('step2 B has tA2',LBs.misses.some(m=>m.id==='tA2'),'tB',LBs.misses.some(m=>m.id==='tB'),'remote still has tA2',uz(doc.z).misses.some(m=>m.id==='tA2'));
 console.log('save label:',await B.textContent('#save'));await br.close()})();
