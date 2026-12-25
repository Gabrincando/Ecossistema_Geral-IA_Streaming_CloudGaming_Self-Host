'use strict';
const assert=require('node:assert/strict');
const m=require('../fontes/motor.js')(require('../fontes/reserva.cjs'));
const sim=require('../fontes/lote3.js');
let resultados={};
for(let k of ['anterior','pausa','antiga','atraso','confirmado']){
  let s=sim(m,k);
  assert.equal(s.escritor,2);assert.equal(s.tentativas,1);
  if(k==='anterior')assert.match(s.aviso,/recusado/);
  if(k==='antiga'||k==='pausa')assert.equal(s.pausa,true);
  assert.equal(s.recibo,k==='confirmado'?1:0);
  assert.equal(s.consulta,['atraso','confirmado'].includes(k)?1:0);
  assert.deepEqual(s,m.reproduzir(s.log.map(z=>z[0])));
  resultados[k]=[s.tentativas,s.consulta,s.recibo];
}
console.log(JSON.stringify(resultados));
