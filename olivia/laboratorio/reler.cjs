'use strict';
// Leitor de referência independente do gerador e das funções de decisão em Python.
const fs=require('node:fs');
const x=JSON.parse(fs.readFileSync(0,'utf8'));
const m=x.missao, op=x.operacao;
const decisao=x.decisoes.find(d=>d.id===m.decisao);
const prova=x.provas.find(p=>p.id===decisao.prova);
const anterior=x.decisoes.find(d=>d.id===decisao.substitui);
const saida=[x.versao,x.area,m.id,m.revisao,m.controle,m.prazo_utc,m.acao,
    anterior.id,anterior.regra,decisao.id,decisao.regra,prova.fonte,prova.revisao,prova.localizador,
    op.id,op.intencao,op.missao,op.dia,op.quantidade,op.escritor,op.estado,op.tentativas,
    op.consulta,op.gravacao,op.recibo,x.exportacao];
process.stdout.write(JSON.stringify(saida));
