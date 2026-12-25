'use strict';
const assert=require('node:assert/strict');
const m=require('../fontes/motor.js')(require('../fontes/reserva.cjs'));
const comparar=require('../fontes/lote1.js');
const r={};
for(const op of ['cor','data','zero','unico','dois','diverge']){
  let [a,b]=comparar(m,op);
  assert.notEqual(a,b);
  if(op==='cor'){assert.equal(m.autorizar(a),false);assert.equal(m.autorizar(b),true);}
  else if(op==='data'){assert.equal(m.autorizar(a),true);assert.equal(m.autorizar(b),false);assert.equal(a.data,1);}
  else {
    assert.deepEqual([a.tentativas,a.consulta,a.recibo],[1,0,0]);
    assert.deepEqual([b.tentativas,b.consulta,b.recibo],[1,1,op==='unico'?1:0]);
    if(op!=='unico'){
      const c=m.executar(b,'unico');
      assert.deepEqual([c.tentativas,c.consulta,c.recibo],[1,2,1]);
    }
  }
  r[op]=[a.etapa+1,b.etapa+1,b.tentativas,b.consulta,b.recibo];
}
console.log(JSON.stringify(r));
