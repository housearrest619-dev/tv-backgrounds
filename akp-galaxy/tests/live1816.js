const B=require('./bench.js');const fs=require('fs');const A=require('assert');
(async()=>{const e=await B();const T='/root/.claude/projects/-home-user-tv-backgrounds/b5001400-d182-5438-9867-376de5831fff/tool-results/';
 const g=f=>{const l=fs.readFileSync(T+f,'utf8').split('\n').find(x=>x.includes('"data"'));return JSON.parse(l.slice(l.indexOf('{'))).data};
 await e.reset(null);e.docs[e.M]=g('mcp-claude-artifacts-blob-1797350445000-0w1090.txt');e.docs[e.M+'-c1']=g('mcp-claude-artifacts-blob-1797350453813-5eoqhq.txt');
 const S0=JSON.parse(fs.readFileSync(__dirname+'/../state_1816.json'));
 // device with this exact state locally and an old-format base, like your Mac after reload
 const p=await e.dev(S0,{base:S0,wait:4000});await p.click('#tabs button[data-t="years"]');await e.sleep(800);
 const L=await e.local(p);A.equal(L.misses.length,S0.misses.length);A.equal(L.reports.at(-1).wrong.length,35);
 A.ok(!(await p.isVisible('#savebar')),'red bar');A.deepEqual(p.errs,[]);
 const r=e.remote();A.equal(r.misses.length,S0.misses.length);A.equal((r.al||[]).length,(S0.al||[]).length);
 console.log('PASS: reads your current split save; app state identical; no errors; save label:',await p.textContent('#save'));
 await p.screenshot({path:__dirname+'/live_years.png'});await e.close()})().catch(x=>{console.log('FAIL',x.message);process.exit(1)});
