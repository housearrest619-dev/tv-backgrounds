// AKP Galaxy: BNFc retry (slow, so BNFc doesn't block it). Paste into the Console on a bnfc.nice.org.uk tab.
(async()=>{
const WANT='benzylpenicillin ethambutol diamorphine beclometasone macrogol metformin levothyroxine fludrocortisone enalapril propranolol amiodarone immunoglobulin warfarin chlorphenamine cetirizine naloxone activated-charcoal atropine thiopental melatonin methylphenidate atomoxetine risperidone fluoxetine sertraline amitriptyline gabapentin baclofen botulinum-toxin-type-a hyoscine-hydrobromide glycopyrronium-bromide permethrin malathion ivermectin chloroquine emollients hydrocortisone-butyrate tacrolimus-topical isotretinoin benzoyl-peroxide clindamycin co-trimoxazole penicillamine zinc-acetate desferrioxamine hydroxycarbamide allopurinol rasburicase mercaptopurine vincristine cyclophosphamide octreotide diazoxide hydralazine labetalol nifedipine amlodipine poractant-alfa normal-immunoglobulin'.split(' ');
const sleep=ms=>new Promise(r=>setTimeout(r,ms));
const text=html=>{const d=new DOMParser().parseFromString(html,'text/html');d.querySelectorAll('script,style,nav,header,footer,noscript').forEach(e=>e.remove());const m=d.querySelector('main')||d.body;m.querySelectorAll('h1,h2,h3,h4,p,li,tr,div').forEach(e=>e.append('\n'));return (m.textContent||'').replace(/[ \t]+/g,' ').replace(/\n\s*\n+/g,'\n').trim()};
const get=async u=>{for(let t=0;t<4;t++){try{const r=await fetch(u,{credentials:'include'});if(r.ok)return await r.text();if(r.status===403||r.status===429){console.log('Paused 60 s (site asked to slow down)...');await sleep(60000);continue}return 'ERROR '+r.status}catch(e){await sleep(10000)}}return 'ERROR blocked'};
const idx=await get('/drugs/');const d=new DOMParser().parseFromString(idx,'text/html');
const slugs=[...new Set([...d.querySelectorAll('a[href*="/drugs/"]')].map(a=>(a.getAttribute('href').match(/\/drugs\/([^/#?]+)/)||[])[1]).filter(Boolean))];
console.log('BNFc index has',slugs.length,'drugs');
const urls=[...new Set(WANT.map(w=>slugs.find(s=>s===w)||slugs.find(s=>s.startsWith(w+'-'))||slugs.find(s=>s.includes(w))||w))].map(s=>'/drugs/'+s+'/');
let out=[];
for(let i=0;i<urls.length;i++){const h=await get(urls[i]);out.push('\n\n===== '+location.origin+urls[i]+' =====\n'+(h.startsWith('ERROR')?h:text(h)));console.log(i+1,'/',urls.length,urls[i]);await sleep(3000)}
const b=new Blob([out.join('')],{type:'text/plain'});const a=document.createElement('a');a.href=URL.createObjectURL(b);a.download='bnfc-pages-2.txt';document.body.append(a);a.click();
console.log('Done. Downloaded bnfc-pages-2.txt. Upload it to Claude.');
})();
