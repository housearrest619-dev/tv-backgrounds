const CJ=x=>JSON.stringify(x,(k,v)=>v&&typeof v==='object'&&!Array.isArray(v)?Object.keys(v).sort().reduce((o,q)=>(o[q]=v[q],o),{}):v);
const isO=x=>x&&typeof x==='object'&&!Array.isArray(x);
const IDK=new Set(['topics','logs','hooks','misses','flags','doubts']),CNT=new Set(['xp','qz','best','dimBest']);
const m3v=(l,b,r,h)=>h?(CJ(l)!==CJ(b)?l:r):(r!==undefined?r:l);
function m3o(L,B,R,h){const o={};for(const k of new Set([...Object.keys(R),...Object.keys(L)])){const l=L[k],r=R[k],b=B[k];const v=(isO(l)&&isO(r))?m3o(l,isO(b)?b:{},r,h):m3v(l,b,r,h);if(v!==undefined)o[k]=v}return o}
function m3a(k,L,B,R,h){const f=IDK.has(k)?(x=>x&&x.id):(x=>typeof x==='string'?x:CJ(x));const bm=new Map(B.map(x=>[f(x),x])),lm=new Map(L.map(x=>[f(x),x])),out=[],dn=new Set();
 for(const r of R){const id=f(r);if(dn.has(id))continue;dn.add(id);if(lm.has(id)){const l=lm.get(id);out.push(h&&CJ(l)!==CJ(bm.get(id))?l:r)}else if(!(h&&bm.has(id)))out.push(r)}
 for(const l of L){const id=f(l);if(dn.has(id))continue;dn.add(id);if(!(h&&bm.has(id)))out.push(l)}return out}
function merge3(L,B,R){const h=isO(B);B=h?B:{};const o={};for(const k of new Set([...Object.keys(R),...Object.keys(L)])){if(k==='sv')continue;const l=L[k],r=R[k],b=B[k];let v;
 if(Array.isArray(l)||Array.isArray(r))v=m3a(k,Array.isArray(l)?l:[],Array.isArray(b)?b:[],Array.isArray(r)?r:[],h);
 else if(isO(l)||isO(r))v=m3o(isO(l)?l:{},isO(b)?b:{},isO(r)?r:{},h);
 else if(CNT.has(k)&&(!h||(CJ(l)!==CJ(b)&&CJ(r)!==CJ(b))))v=Math.max(+l||0,+r||0);
 else v=m3v(l,b,r,h);if(v!==undefined)o[k]=v}
 const sv=Math.max(+L.sv||0,+R.sv||0);if(sv)o.sv=sv;return o}
module.exports={merge3};