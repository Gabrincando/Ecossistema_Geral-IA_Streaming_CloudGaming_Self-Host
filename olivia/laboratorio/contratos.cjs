'use strict';
const fs=require('node:fs'),path=require('node:path'),assert=require('node:assert/strict'),vm=require('node:vm');
const root=path.resolve(__dirname,'..','fontes');
const m=require('../fontes/motor.js')(require('../fontes/reserva.cjs'));
const file=p=>fs.readFileSync(path.join(root,p),'utf8').trim();
const alvo=path.resolve(process.argv[2]||path.resolve(__dirname,'../diagramas'));
const fase=Number(process.argv[3]??3);
const grupos=[['X01','X02','X05'],['X03','X04','X06','X10'],['X07','X08','X09']];
const geral={};
for(const nome of fs.readdirSync(alvo,{recursive:true}).filter(k=>k.endsWith('.html'))){
  const h=fs.readFileSync(path.join(alvo,nome),'utf8');
  const id=path.basename(nome,'.html').toUpperCase();
  const script=h.match(/<script>([\s\S]+?)<\/script>/)[1];
  new vm.Script(script);
  assert(h.includes("default-src 'none'")&&h.includes("connect-src 'none'"));
  assert(!/<(?:iframe|embed|object|link|img|base|form)\b/i.test(h));
  assert(!/(?:\bfetch\s*\(|XMLHttpRequest|sendBeacon|WebSocket|serviceWorker|\.src\s*=|https?:\/\/(?!www\.w3\.org\/2000\/svg))/.test(h));
  assert(script.includes(file('motor.js'))&&script.includes(file('reserva.cjs'))&&script.includes(file('painel.js')));
  const data=JSON.parse(script.match(/const DATA=(.+);[\r\n]/)[1]);
  assert.equal(id,data.id);
  assert.equal(data.views.length,id==='O02'?7:1);
  assert.equal(data.trial.options.length,3);
  if(id==='O01')assert(!/(?:\bBASE\.|\bA0[1-9]\b|\bO02\b|\bX0[1-9]\b|\.csv|\bNAS\b|OpenBot|Windows|GitHub|Obsidian|Engenharia|BPI-)/i.test(script));
  const ids=[...h.slice(0,h.indexOf('<script>')).matchAll(/\sid="([^"]+)"/g)].map(q=>q[1]);
  assert.equal(ids.length,new Set(ids).size,id+' duplicação de id');
  for(let i=1;i<=3;i++) {
    const incluir=id.startsWith('O')?i<=fase:grupos[i-1].includes(id);
    if(incluir)assert(script.includes(file('lote'+i+'.js')),id+' falta lote '+i);
  }
  for(const v of data.views){
    const chaves=new Set(v.nodes.map(n=>n.id));assert.equal(v.nodes.length,chaves.size);
    for(const e of v.edges){
      assert(chaves.has(e.a)&&chaves.has(e.b));
      for(const f of ['send','omit','auth','proof','fail'])assert(e[f]?.length);
    }
    for(const n of v.nodes)assert(v.edges.some(e=>e.a===n.id||e.b===n.id),n.id);
  }
  const s=m.reproduzir(Array(7).fill('avancar'));
  assert.deepEqual([s.tentativas,s.recibo,s.credito,s.entrega],[1,1,1,1]);
  const t=m.reproduzir(['avancar','avancar','assumir','avancar','retomar','avancar','dois']);
  assert.deepEqual([t.tentativas,t.etapa,t.consulta,t.recibo],[1,3,1,0]);
  geral[id]=[data.views.length,data.views.map(v=>v.nodes.length).reduce((a,b)=>a+b),data.views.map(v=>v.edges.length).reduce((a,b)=>a+b)];
}
assert(Object.keys(geral).length>0);
console.log(JSON.stringify(geral));
