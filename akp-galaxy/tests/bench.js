const {chromium}=require('playwright');const zlib=require('zlib');const fs=require('fs');
const z=o=>zlib.gzipSync(Buffer.from(JSON.stringify(o))).toString('base64');const uz=s=>JSON.parse(zlib.gunzipSync(Buffer.from(s,'base64')));
const R0=JSON.parse(fs.readFileSync(__dirname+'/../state_1550b.json'));const M='data/users/u1/galaxy';const C=x=>JSON.parse(JSON.stringify(x));
const sleep=ms=>new Promise(r=>setTimeout(r,ms));
module.exports=async function(){const br=await chromium.launch();const env={docs:{},pages:[],fail:{get:null,set:null},delay:{},br,
 mk:id=>({id,topicId:R0.topics[0].id,q:'TEST '+id,a:'A',box:0,due:'2026-12-15',created:1,resolved:false,source:'t'}),R0,C,z,uz,M,sleep,
 remote(){const d=env.docs[M];if(!d)return null;let s=d.z;for(let k=1;k<=(d.more||0);k++)s+=env.docs[d.cv===2?M+'-c'+k+'-'+d.id:M+'-c'+k].z;return uz(s)}};
 env.reset=async st=>{for(const q of env.pages){await q.context().close().catch(()=>{})}env.pages=[];env.fail={get:null,set:null};env.delay={};env.docs={};if(st)env.docs[M]={z:z(st),v:3}};
 env.dev=async(local,opts={})=>{const p=await (await br.newContext()).newPage();env.pages.push(p);p.errs=[];
  if(opts.html)await p.route('**/index.html',r=>r.fulfill({contentType:'text/html',body:opts.html}));
  await p.exposeBinding('__get',async(_,k)=>{if(env.fail.get&&env.fail.get(k))throw new Error('getfail');return env.docs[k]||null});
  await p.exposeBinding('__set',async(_,k,d)=>{if(env.delay[k])await sleep(env.delay[k]);if(env.fail.set&&env.fail.set(k))throw new Error('setfail');env.docs[k]=d;for(const q of env.pages)q.evaluate(([k,d])=>window.__fire&&window.__fire(k,d),[k,d]).catch(()=>{})});
  await p.exposeBinding('__del',async(_,k)=>{delete env.docs[k]});
  await p.addInitScript(([l,b])=>{if(l)localStorage.setItem('akp-galaxy-v1',l);if(b)localStorage.setItem('akp-galaxy-v1-base',b);const snap=d=>({exists:!!d,data:()=>d,metadata:{fromCache:false}});const L={};
   window.__fire=(k,d)=>(L[k]||[]).forEach(c=>c(snap(d)));
   const doc=k=>({get:async()=>snap(await __get(k)),set:async d=>{await __set(k,d)},delete:async()=>{await __del(k)},onSnapshot:(c,e)=>{(L[k]=L[k]||[]).push(c);__get(k).then(d=>c(snap(d))).catch(x=>e&&e(x));return()=>{}}});
   window.claude={use:async n=>n==='db'?{doc}:n==='user'?{id:async()=>'u1'}:null}},[local?JSON.stringify(local):null,opts.base?JSON.stringify(opts.base):null]);
  p.on('pageerror',e=>p.errs.push(e.message));await p.goto('http://localhost:8791/index.html');await sleep(opts.wait||2500);return p};
 env.local=async p=>JSON.parse(await p.evaluate(()=>localStorage.getItem('akp-galaxy-v1')));
 env.close=()=>br.close();return env}
