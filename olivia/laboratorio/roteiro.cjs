'use strict';
const a=require('node:assert/strict');
const m=require('../fontes/motor.js')(require('../fontes/reserva.cjs'));
const resultados={};
const run=(...ops)=>m.reproduzir(ops);
const ant=run('avancar','revogar','avancar');
const pos=run('avancar','avancar','revogar','unico');
a.deepEqual([ant.tentativas,pos.tentativas,pos.consulta,pos.efeito],[0,1,0,'incerto']);
const pausado=run('avancar','avancar','interromper','avancar','unico','cancelar','avancar');
a.deepEqual([pausado.controle,pausado.tentativas,pausado.recibo],['cancelado',1,0]);
const salvo=JSON.stringify(['avancar','avancar','interromper']);
const retomado=m.reproduzir([...JSON.parse(salvo),'retomar','avancar','unico']);
a.deepEqual([retomado.recibo,retomado.tentativas,retomado.consulta],[1,1,1]);
resultados.T05={antes:ant.tentativas,depois:pos.tentativas,cancelamento:pausado.controle,retomada:retomado.recibo};
let r=run('avancar','avancar','troca','antigo');
a.match(r.aviso,/recusado/);a.equal(r.efeito,'incerto');a.equal(r.escritor,2);
resultados.T13={posse:r.escritor,envios:r.tentativas,incerteza:r.efeito};
let final=run(...Array(7).fill('avancar'),'duplicar','avancar');
a.deepEqual([final.tentativas,final.recibo,final.credito,final.preparo,final.entrega],[1,1,1,1,1]);
resultados.T10={tentativas:final.tentativas,credito:final.credito,entregas:final.entrega};
let linhas=[];
for(let x of ['zero','dois','diverge','outra','unico']){
  let z=run('avancar','avancar','avancar',x,'reenviar');
  a.deepEqual([z.tentativas,z.consulta,z.recibo],[1,1,x==='unico'?1:0]);linhas.push([x,z.tentativas,z.consulta,z.recibo]);
}
resultados.T11=linhas;
const horas=run('avancar','assumir','tempo','tempo','tempo','tempo','retomar','avancar');
a.equal(horas.tentativas,0);a.equal(horas.tempo,120);
const p=run('avancar','avancar','assumir','troca','unico','antigo');
a.deepEqual([p.controle,p.efeito,p.consulta],['humano','incerto',0]);
resultados.T15={prazo:horas.tempo,controle:p.controle,consultas:p.consulta};
const variante=run('avancar','mudar','avancar','avancar','mudar','avancar','unico','avancar');
a.deepEqual([variante.alternativa,variante.tentativas,variante.recibo,variante.credito],[true,1,1,0]);
const sem=run('avancar','suspender','avancar');
a.equal(sem.tentativas,0);
a.equal(m.executar(m.executar(sem,'proteger'),'avancar').tentativas,1);
resultados.F06={semCopia:sem.tentativas,aposReposicao:1};
const cenarios=[
  ['foto','pix','duplicar'],['avancar','revogar'],['avancar','avancar','mudar','troca'],
  ['avancar','avancar','avancar','dois','unico'],['avancar','avancar','cancelar']
];
for(const history of cenarios)for(const ordem of ['assumir','interromper','cancelar']){
  let snap=m.reproduzir([...history,ordem]);
  for(const cmd of ['avancar','reenviar','zero','unico','pix','dois']){
    let z=m.executar(snap,cmd);
    for(const k of ['tentativas','consulta','credito','preparo','entrega','recibo'])a.equal(snap[k],z[k]);
  }
}
resultados.intervencoes=90;
console.log(JSON.stringify(resultados));
