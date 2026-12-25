'use strict';
const assert=require('node:assert/strict');
const f=require('../fontes/lote2.js');
let estados=0,aptos=0,semAcesso=0;
for(const via of ['Ficha de aves','Unidade branca','Pedido A17'])for(const data of ['12','19']){
  for(const estado of ['ok','antiga','offline','revogado','observador']){
    const v=f(via,estado,data);estados++;
    if(['revogado','observador'].includes(estado)){
      assert.deepEqual(v,{permitido:false,apto:false});semAcesso++;continue;
    }
    assert.equal(v.autor,'Equipe de estoque');assert.equal(v.id,'F-17');
    assert.deepEqual(v.minimo,['pedido','quantidade','cor','data']);
    assert.deepEqual(v.retido,['contato','áudio','Pix']);
    if(estado==='antiga'){assert.match(v.trecho,/não/);assert.equal(v.versao,6);}
    else assert.equal(v.versao,7);
    assert.equal(v.apto,data==='12'&&estado==='ok');
    if(v.apto)aptos++;
  }
}
assert.deepEqual([estados,aptos,semAcesso],[30,3,12]);
console.log(JSON.stringify({estados,aptos,semAcesso}));
