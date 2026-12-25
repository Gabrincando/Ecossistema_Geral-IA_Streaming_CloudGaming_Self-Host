function sucessao(m,modo){
  const ops=['avancar','avancar','troca'];
  const pos={anterior:['antigo'],pausa:['interromper','avancar'],antiga:['revogar','avancar'],
    atraso:['avancar','zero'],confirmado:['avancar','unico']};
  if(!Object.hasOwn(pos,modo))throw Error('Condição desconhecida');
  return m.reproduzir(ops.concat(pos[modo]));
}
if(typeof module!=='undefined')module.exports=sucessao;
if(typeof document!=='undefined')(()=>{
  const {get,html,dl}=DOM;
  function exibir(){
    const s=sucessao(UI.m,get('sucessao').value);
    const atual=DATA.cicloBase||1;
    html('diagnostico',dl([['Responsável','Posse '+(atual+s.escritor-1)+' · controle '+s.controle],['Resultado',s.aviso],
      ['Registro',s.tentativas+' envio · '+s.consulta+' consulta(s) · '+s.recibo+' recibo(s)'],['Próxima ação',UI.m.proxima(s)]]));
    get('diagnostico').classList.toggle('warn',!s.recibo);
  }
  get('sucessao').onchange=exibir;exibir();
})();
