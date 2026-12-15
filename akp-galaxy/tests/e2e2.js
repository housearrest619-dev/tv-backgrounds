const {chromium}=require('playwright');const zlib=require('zlib');const fs=require('fs');
const z=o=>zlib.gzipSync(Buffer.from(JSON.stringify(o))).toString('base64');const uz=s=>JSON.parse(zlib.gunzipSync(Buffer.from(s,'base64')));
const R0=JSON.parse(fs.readFileSync(__dirname+'/../state_1550b.json'));const docs={'data/users/u1/galaxy':{z:z(R0),v:3}};let fail=false;
(async()=>{const br=await chromium.launch();const p=await (await br.newContext()).newPage();
 await p.exposeBinding('__get',(_,k)=>docs[k]||null);await p.exposeBinding('__set',(_,k,d)=>{if(fail)throw new Error('x');docs[k]=d});
 await p.addInitScript(()=>{const snap=d=>({exists:!!d,data:()=>d,metadata:{fromCache:false}});
  const doc=k=>({get:async()=>snap(await __get(k)),set:async d=>{await __set(k,d)},onSnapshot:c=>{__get(k).then(d=>c(snap(d)));return()=>{}}});
  window.claude={use:async n=>n==='db'?{doc}:n==='user'?{id:async()=>'u1'}:null}});
 p.on('pageerror',e=>console.log('PAGEERR',e.stack.split('\n').slice(0,3).join(' | ')));await p.goto('http://localhost:8791/index.html');await p.waitForTimeout(3000);
 // trigger a save by changing a local field via storage event path: simulate answering through the UI is long; use journal check via merge of injected remote
 const R1=uz(docs['data/users/u1/galaxy'].z);R1.al=[['q:test',0,'B',1]];R1.reports.push({d:'2026-12-15',papers:['TEST'],n:1,ok:0,areas:[],wrong:['q:test']});R1.sv+=5;
 docs['data/users/u1/galaxy']={z:z(R1),v:3};
 await p.evaluate(()=>localStorage.setItem('akp-galaxy-v1-base','null'));
 await p.reload();await p.waitForTimeout(3000);
 console.log('docs:',Object.keys(docs));
 const L=JSON.parse(await p.evaluate(()=>localStorage.getItem('akp-galaxy-v1')));console.log('journal kept',JSON.stringify(L.al),'report wrong',JSON.stringify(L.reports.at(-1).wrong));
 console.log('bar hidden ok:',!(await p.isVisible('#savebar')));
 fail=true;await p.click('#tabs button >> nth=1').catch(()=>{});
 // force a save: toggle via evaluate of a stored change -> reload with newer local
 const LL=C=JSON.parse(await p.evaluate(()=>localStorage.getItem('akp-galaxy-v1')));LL.al.push(['q:t2',1,'A',2]);LL.sv=Date.now();
 await p.evaluate(l=>localStorage.setItem('akp-galaxy-v1',l),JSON.stringify(LL));await p.reload();await p.waitForTimeout(3500);
 console.log('bar shown on failure:',await p.isVisible('#savebar'),'|',(await p.textContent('#savebar')).slice(0,90));
 await p.screenshot({path:__dirname+'/bar.png',clip:{x:0,y:0,width:1280,height:140}});await br.close()})();
