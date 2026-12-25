'use strict';
// Escolhe uma única causa. A indisponibilidade de rede combinada com Pix
// pendente antecede a ausência de recibo, sem apagar a outra pendência.
function causaAtlas(m){
  if(!Number.isInteger(m)||m<0||m>255)throw RangeError('Combinação fora da matriz');
  const primeiras=[[4,'Fontes','Cor das aves ausente'],[32,'Escolha','Intervenção humana'],[16,'Ação','Disputa pela última unidade']];
  if((m&9)===9)primeiras.push([1,'Prova','Confirmação bancária offline']);
  primeiras.push([64,'Prova','Falha após uma operação'],[8,'Prova','Pagamento não localizado']);
  const fila=primeiras.filter(r=>m&r[0]);
  const [bit,etapa,causa]=fila[0]||[0,'Sem pausa obrigatória','—'];
  return {bit,etapa,causa,pendencias:fila.length,proxima:m&~bit};
}
if(typeof module!=='undefined')module.exports=causaAtlas;
