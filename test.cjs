const assert=require('node:assert/strict');
const html=require('node:fs').readFileSync('Lab.html','utf8');
const [core,display]=Array.from(html.matchAll(/<script[^>]*>([\s\S]*?)<\/script>/g),m=>m[1]);
new Function('assert',core+'\n'+String.raw`
for(let k=1;k<=8;k++)for(let seed=1;seed<=20;seed++){
 const {x,y}=example(k,seed);
 assert.deepEqual(recover(k,x,y).acc,direct(x,y));
}
assert.deepEqual(recover(4,...Object.values(example(4,7))).steps.map(s=>s[1]),[5n,-10n,10n,-5n,1n]);
`)(assert);
const ctx=new Proxy({},{get(){return ()=>{};}});
const nodes={n:{value:'3'},e:{value:'6'},mode:{value:'track'},order:{},power:{},metrics:{},answer:{},table:{}};
new Function('document',core+'\n'+display)({getElementById:id=>nodes[id],querySelector:()=>({getContext:()=>ctx}),querySelectorAll:()=>[]});
assert.ok(nodes.answer.textContent.length>0);
console.log('Calculation tests and first render passed.');
