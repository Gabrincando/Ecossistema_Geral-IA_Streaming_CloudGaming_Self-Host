function ramosA17(m,variavel){
  let ops=variavel==='cor'?[]:variavel==='data'?['avancar']:['avancar','avancar','avancar'];
  const a=m.reproduzir(ops);
  const b=m.executar(a,variavel==='cor'?'avancar':variavel==='data'?'mudar':variavel);
  return [a,b];
}
if(typeof module!=='undefined')module.exports=ramosA17;
if(typeof document!=='undefined')(()=>{
  const {get,txt,html,table}=DOM;
  const sel=get('variavel');
  sel.value=DATA.initial||'cor';
  function comparar(){
    const [a,b]=ramosA17(UI.m,sel.value);
    html('antes',table(['Ramo','Reserva','Envios','Consultas','Recibos','Próxima ação'],[a,b].map((s,i)=>[i?'B · alterado':'A · base',s.efeito,s.tentativas,s.consulta,s.recibo,UI.m.proxima(s)])));
    txt('conclusao',b.aviso);get('conclusao').classList.toggle('warn',!b.recibo&&b.etapa!==1);
  }
  sel.onchange=comparar;comparar();
})();
