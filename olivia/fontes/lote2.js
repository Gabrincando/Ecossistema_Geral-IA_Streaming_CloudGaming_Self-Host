function evidenciar(pista,estado,dia){
  const negado={permitido:false,apto:false};
  if(!['ok','antiga','offline'].includes(estado))return negado;
  if(!['Ficha de aves','Unidade branca','Pedido A17'].includes(pista))return negado;
  const antigo=estado==='antiga';
  const apto=estado==='ok'&&dia==='12';
  return {permitido:true,apto,id:'F-17',versao:antigo?6:7,autor:'Equipe de estoque',
    trecho:antigo?'Duas não estão livres.':'U1 e U2 brancas, livres para o dia 12.',
    minimo:['pedido','quantidade','cor','data'],retido:['contato','áudio','Pix'],
    decisao:antigo?'Versão substituída. A negação não confirma disponibilidade.':
      estado==='offline'?'Cópia do dia 12. A autoridade atual está indisponível.':
        apto?'Consulta autorizada. A fonte cobre o dia. Reservar requer permissão própria.':
          'A data mudou. Confirme o saldo do dia 19.'};
}
if(typeof module!=='undefined')module.exports=evidenciar;
if(typeof document!=='undefined')(()=>{
  const {get,txt,html,dl}=DOM;
  function atualizar(){
    const v=evidenciar(get('pista').value,get('segredo').value,get('dia').value);
    get('examine').classList.toggle('warn',!v.apto);
    if(!v.permitido){txt('examine','Consulta suspensa antes da busca. Nenhuma ficha retornada. Rever também índice, cache e sugestões.');return;}
    const unidades=v.versao===7?['U1','U2'].map(k=>'<details><summary>Ficha de '+k+'</summary><p>Cor branca · dia 12 · uma unidade livre na revisão 7. '+(v.apto?'Data e vigência conferidas.':'A prova não se aplica à consulta atual.')+'</p></details>').join(''):'';
    html('examine',dl([['Autoridade',v.autor],['Fonte',v.id+' · revisão '+v.versao],['Trecho',v.trecho],['Enviar à consulta',v.minimo.join(', ')],['Omitir',v.retido.join(', ')],['Decisão',v.decisao]])+unidades);
  }
  ['pista','segredo','dia'].forEach(k=>get(k).onchange=atualizar);atualizar();
})();
