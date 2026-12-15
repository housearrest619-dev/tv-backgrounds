const {chromium}=require('playwright');const zlib=require('zlib');const fs=require('fs');
const z=o=>zlib.gzipSync(Buffer.from(JSON.stringify(o))).toString('base64');const uz=s=>JSON.parse(zlib.gunzipSync(Buffer.from(s,'base64')));
const R0=JSON.parse(fs.readFileSync(__dirname+'/../state_1550b.json'));const M='data/users/u1/galaxy';const docs={[M]:{z:z(R0),v:3}};
(async()=>{const br=await chromium.launch();const p=await (await br.newContext({viewport:{width:1280,height:900}})).newPage();const errs=[];
 await p.exposeBinding('__get',(_,k)=>docs[k]||null);await p.exposeBinding('__set',(_,k,d)=>{docs[k]=d});
 await p.addInitScript(()=>{const snap=d=>({exists:!!d,data:()=>d,metadata:{fromCache:false}});const doc=k=>({get:async()=>snap(await __get(k)),set:async d=>{await __set(k,d)},onSnapshot:c=>{__get(k).then(d=>c(snap(d)));return()=>{}}});window.claude={use:async n=>n==='db'?{doc}:n==='user'?{id:async()=>'u1'}:null}});
 p.on('pageerror',e=>errs.push(e.message));await p.goto('http://localhost:8791/index.html');await p.waitForTimeout(2500);
 await p.click('#tabs button[data-t="twist"]');await p.waitForTimeout(1500);const f=p.frameLocator('#twf');
 const lab1=await f.locator('.lab').first().textContent();
 // answer Q1 correctly, Q2 wrongly
 const key=async()=>p.frame({url:/twist.html/}).evaluate(()=>L[i].k);
 let k=await key();await f.locator(`.opt[data-k="${k}"]`).click();await p.screenshot({path:__dirname+'/tw1.png'});await f.locator('#next').click();
 k=await key();const wrong='ABCDE'.split('').find(x=>x!==k);await f.locator(`.opt[data-k="${wrong}"]`).click();await p.waitForTimeout(1500);
 console.log('first label:',lab1,'| scores',await f.locator('#sr').textContent(),await f.locator('#st').textContent());
 const D=uz(docs[M].z);console.log('saved to account tw:',JSON.stringify(D.tw));
 await f.locator('#tm').click();console.log('misses list items',await f.locator('.ml').count());await p.screenshot({path:__dirname+'/tw2.png'});
 await p.reload();await p.waitForTimeout(2000);await p.click('#tabs button[data-t="twist"]');await p.waitForTimeout(1500);
 console.log('after reload scores',await f.locator('#sr').textContent(),await f.locator('#st').textContent(),'resumes at Q',await p.frame({url:/twist.html/}).evaluate(()=>i+1));
 // find first twist label
 const tl=await p.frame({url:/twist.html/}).evaluate(()=>L.find(x=>x.kind==='twist').lab);console.log('twist label:',tl);
 console.log('errors',errs);await br.close()})();
