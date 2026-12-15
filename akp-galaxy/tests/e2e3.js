const {chromium}=require('playwright');const zlib=require('zlib');const fs=require('fs');
const z=o=>zlib.gzipSync(Buffer.from(JSON.stringify(o))).toString('base64');
const R0=JSON.parse(fs.readFileSync(__dirname+'/../state_1550b.json'));const M='data/users/u1/galaxy';const docs={[M]:{z:z(R0),v:3}};const pages=[];
const mk=id=>({id,topicId:R0.topics[0].id,q:'TEST '+id,a:'A',box:0,due:'2026-12-15',created:1,resolved:false,source:'t'});
(async()=>{const br=await chromium.launch();const html=fs.readFileSync(__dirname+'/../fm2/index.html','utf8').replace('const CH=180000','const CH=20000');
 async function dev(local){const p=await (await br.newContext()).newPage();pages.push(p);
  await p.route('**/index.html',r=>r.fulfill({contentType:'text/html',body:html}));
  await p.exposeBinding('__get',(_,k)=>docs[k]||null);
  await p.exposeBinding('__set',(_,k,d)=>{docs[k]=d;if(k===M)for(const q of pages)q.evaluate(d=>window.__fire&&window.__fire(d),d).catch(()=>{})});
  await p.addInitScript(l=>{if(l)localStorage.setItem('akp-galaxy-v1',l);const snap=d=>({exists:!!d,data:()=>d,metadata:{fromCache:false}});const cbs=[];window.__fire=d=>cbs.forEach(c=>c(snap(d)));
   const doc=k=>({get:async()=>snap(await __get(k)),set:async d=>{await __set(k,d)},onSnapshot:c=>{cbs.push(c);__get(k).then(d=>c(snap(d)));return()=>{}}});
   window.claude={use:async n=>n==='db'?{doc}:n==='user'?{id:async()=>'u1'}:null}},local?JSON.stringify(local):null);
  p.on('pageerror',e=>console.log('PAGEERR',e.message));await p.goto('http://localhost:8791/index.html');await p.waitForTimeout(3500);return p}
 const LA=JSON.parse(JSON.stringify(R0));LA.misses.push(mk('fromA'));LA.sv=R0.sv+100;const A=await dev(LA);
 console.log('after A: chunks',Object.keys(docs).filter(k=>/-c\d+$/.test(k)&&!/bk/.test(k)).length,'main.more',docs[M].more);
 const LB=JSON.parse(JSON.stringify(R0));LB.misses.push(mk('fromB'));LB.sv=R0.sv+200;const B=await dev(LB);await A.waitForTimeout(3000);
 for(const [n,p] of [['A',A],['B',B]]){const L=JSON.parse(await p.evaluate(()=>localStorage.getItem('akp-galaxy-v1')));console.log(n,'has A',L.misses.some(m=>m.id==='fromA'),'has B',L.misses.some(m=>m.id==='fromB'),'red bar',await p.isVisible('#savebar'))}
 console.log('docs',Object.keys(docs).length,Object.keys(docs).filter(k=>/bk/.test(k)&&!/-c\d/.test(k)));await br.close()})();
