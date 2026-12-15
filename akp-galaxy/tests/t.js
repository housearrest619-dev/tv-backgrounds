const {merge3}=require('./m.js');const A=require('assert');
const B={misses:[{id:'a',box:0},{id:'b',box:0},{id:'c',box:0}],qSeen:['x'],rans:{x:1},mk:{M:{ans:{1:'A'}}},xp:10,dim:3,sv:1};
const L=JSON.parse(JSON.stringify(B)),R=JSON.parse(JSON.stringify(B));
L.misses[0].box=2;L.misses.push({id:'d'});L.misses=L.misses.filter(m=>m.id!=='c');L.qSeen.push('y');L.rans.y=0;L.mk.M.ans[2]='B';L.xp=15;L.dim=0;L.sv=5;
R.misses[1].box=3;R.misses.push({id:'e'});R.qSeen.push('z');R.rans.z=1;R.mk.M.ans[3]='C';R.xp=12;R.sv=4;
const o=merge3(L,B,R);console.log(JSON.stringify(o));
A.deepStrictEqual(o.misses.map(m=>m.id+':'+(m.box??'')).sort(),['a:2','b:3','d:','e:']);
A.deepStrictEqual(o.qSeen.sort(),['x','y','z']);A.deepStrictEqual(o.rans,{x:1,y:0,z:1});
A.deepStrictEqual(o.mk.M.ans,{1:'A',2:'B',3:'C'});A.equal(o.xp,15);A.equal(o.dim,0);A.equal(o.sv,5);
// no base: remote wins on conflicts, unions new
const o2=merge3(L,null,R);A.equal(o2.misses.find(m=>m.id==='a').box,0);A.ok(o2.misses.find(m=>m.id==='d'));A.ok(o2.misses.find(m=>m.id==='c'));
// idempotent
A.deepStrictEqual(merge3(o,o,o),o);
// real state
const S=require('../state_now.json');const T=merge3(S,S,S);A.equal(JSON.stringify(Object.keys(T).sort()),JSON.stringify(Object.keys(S).sort()));
console.time('m');merge3(S,S,JSON.parse(JSON.stringify(S)));console.timeEnd('m');console.log('ALL OK');
