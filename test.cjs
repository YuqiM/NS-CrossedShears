const assert=require('node:assert/strict');
const html=require('node:fs').readFileSync('Lab.html','utf8');
const [core,display]=Array.from(html.matchAll(/<script[^>]*>([\s\S]*?)<\/script>/g),m=>m[1]);
new Function('assert',core+'\n'+String.raw`
for(let a=1;a<=8;a++)for(let b=1;b<=8;b++){
 const r=projection(a,b),[x,y]=sample(a,b);
 assert.ok(Math.hypot(r.x-x,r.y-y)<1e-10);
 assert.ok(Math.abs(a*r.x+b*r.y)<1e-12);
 assert.equal(Math.hypot(x,y)<1e-10,a===b)
}
`)(assert);
const ctx=new Proxy({},{get(){return ()=>{};}});
const nodes={n:{value:'3'},e:{value:'6'},mode:{value:'track'},order:{},power:{},metrics:{},answer:{},table:{}};
new Function('document',core+'\n'+display)({getElementById:id=>nodes[id],querySelector:()=>({getContext:()=>ctx}),querySelectorAll:()=>[]});
assert.ok(nodes.answer.textContent.length>0);
console.log('Calculation tests and first render passed.');
