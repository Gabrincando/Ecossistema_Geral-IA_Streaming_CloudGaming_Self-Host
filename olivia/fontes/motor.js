'use strict';
// Modelo determinístico da demonstração. Nenhuma função chama um destino real.
function criarMotor(elegivel) {
  const passos = [
    ['Entrada','Duas aves cadastradas','Defina qual sábado e confira a cor e o saldo. O Pix é apenas um relato.','Atendimento','Mensagem de A17','01'],
    ['Prova','Duas brancas livres no dia','A equipe confirmou a variante e o saldo de sábado. Ainda não houve envio.','Estoque','Ficha da unidade e saldo da data','03'],
    ['Pausa','Uma tentativa sem resposta','O estoque pode ter registrado a reserva. Autorize a leitura antes de consultar. Não repita.','Controle da loja','Intenção A17, sem recibo','05'],
    ['Consulta','Consulta autorizada','Localize a tentativa pelo pedido, variante, quantidade e data. Sem nova solicitação.','Estoque','Última ordem válida','05'],
    ['Reserva','Reserva reconhecida','A intenção e o recibo conferem. Gravar a conciliação exige permissão própria. Confira o crédito à parte.','Financeiro','Uma reserva compatível','06'],
    ['Crédito','Pix confirmado','A fonte financeira confirmou o crédito. Peça à loja a liberação de preparo.','Expedição','Referência e valor compatíveis','07'],
    ['Preparo','Preparo liberado','A loja autorizou o preparo. Aguarde a prova de entrega.','Expedição','Ordem separada de liberação','07'],
    ['Entrega','Recebimento confirmado','Encerrar A17. O histórico conserva uma tentativa de reserva e um recibo.','Atendimento','Confirmação própria de entrega','08']
  ];
  const acoes = ['Conferir unidades e dia','Solicitar uma vez','Autorizar consulta','Reler uma reserva','Conferir o Pix','Liberar preparo','Confirmar entrega','Fim do roteiro'];
  function inicial() {
    return {etapa:0,consulta:0,tentativas:0,efeito:'não solicitado',recibo:0,credito:0,preparo:0,
      entrega:0,controle:'livre',pausa:false,protegido:true,rev:1,escritor:1,data:1,alternativa:false,
      tempo:0,limite:120,acesso:125,aviso:'',provaDia:0,log:[]};
  }
  function autorizar(s) {
    return elegivel({cor:s.etapa>=1?'branca':null,solicitada:'branca',saldo:s.etapa>=1?2:0,
      quantidade:2,dataConfirmada:s.provaDia===s.data,permissao:s.controle==='livre'&&s.tempo<s.acesso,
      pausa:s.pausa,tentativa:s.tentativas>0,copia:s.protegido});
  }
  function executar(ant,op) {
    const s=JSON.parse(JSON.stringify(ant));
    function fim(msg) {
      s.aviso=msg;
      s.log.push([op,s.etapa,msg,s.tempo]);
      return s;
    }
    if(s.controle==='cancelado') return fim('Ramo cancelado. Os efeitos anteriores ficam preservados.');
    if(op==='cancelar'){s.controle='cancelado';s.pausa=true;return fim('Execução cancelada. Uma operação incerta continua em conciliação.');}
    if(op==='interromper'||op==='assumir') {
      s.controle=op==='assumir'?'humano':'interrompido';s.pausa=true;s.rev++;
      return fim(op==='assumir'?'Controle humano. Nenhuma nova ação automática.':'Interrupção registrada. Retome expressamente.');
    }
    if(op==='retomar') {
      if(s.controle==='livre') return fim('A ordem atual permanece válida. A consulta protegida requer liberação própria.');
      s.controle='livre';s.pausa=s.etapa===2;s.rev++;
      return fim('Controle devolvido. A revisão e os limites continuam valendo.');
    }
    if(op==='tempo') {s.tempo+=30;return fim('Trinta minutos simulados. A pausa do roteiro não renova o prazo.');}
    if(op==='troca') {s.escritor+=1;s.rev++;return fim('Escritor substituído. A posse anterior foi invalidada. Nenhum efeito repetido.');}
    if(op==='antigo')return fim(s.escritor>1?'Escritor anterior recusado pelo destino.':'Não há escritor substituído neste ramo.');
    if(s.controle!=='livre')return fim('O controle está retido. Retome explicitamente antes de continuar.');
    if(s.tempo>=s.limite||s.tempo>=s.acesso)return fim('Prazo encerrado. Preserve a intenção. Esta missão não se renova sozinha.');
    if(s.etapa===7)return fim('O recebimento já foi registrado. Não há ação nova.');
    if(op==='foto')return fim('Uma foto genérica não identifica as unidades, a data nem o saldo livre.');
    if(op==='pix')return fim(s.credito?'Crédito já verificado. Sem nova baixa.':'A mensagem original não comprova crédito. Aguarde a fonte financeira.');
    if(op==='duplicar')return fim('Segunda mensagem vinculada a A17. A contagem de tentativas não mudou.');
    if(op==='suspender'){s.protegido=false;return fim('Sem segunda cópia. Só consulta autorizada e carrinho provisório.');}
    if(op==='proteger'){s.protegido=true;return fim('Proteção da cópia conferida. Demais condições ainda se aplicam.');}
    if(op==='mudar') {
      s.data++;
      if(s.tentativas) {
        s.alternativa=true;
        return fim('Dia alterado após a tentativa. Concilie o pedido original. A nova data exige saldo próprio e outro aceite.');
      }
      s.etapa=0;
      return fim('Mudou o sábado. Confira novamente o saldo antes de enviar.');
    }
    if(op==='reenviar')return fim(s.tentativas?'Já existe uma tentativa. Não repetir.':'Ainda falta cumprir o roteiro de autorização.');
    if(op==='revogar') {s.pausa=true;s.controle='revogado';s.rev++;return fim('Permissão revogada. A leitura protegida está suspensa.');}
    if(['zero','dois','diverge','outra','unico'].includes(op)) {
      if(s.etapa!==3||s.pausa)return fim('Consulta bloqueada. A tentativa e a liberação de leitura precisam existir.');
      s.consulta++;
      if(op!=='unico')return fim(({zero:'Nenhum resultado visível. O retorno pode estar atrasado.',dois:'Dois resultados encontrados. Investigue a duplicidade.',diverge:'Data ou valor diferente. A intenção permanece incerta.',outra:'Mesmos parâmetros, outro pedido. O recibo não pertence a A17. Não repetir.'})[op]);
      s.efeito='confirmado';s.recibo=1;s.etapa=4;
      return fim('Um efeito único compatível e recibo relido. O crédito ainda é uma verificação separada.');
    }
    if(op!=='avancar')return fim('Comando desconhecido. Estado preservado.');
    if(s.alternativa && s.etapa>=4)return fim('O ramo foi alterado. A reserva anterior está conciliada. Reveja o pedido na nova data.');
    if(!s.protegido&&[1,4,5,6].includes(s.etapa))return fim('Proteção incompleta. Reponha a cópia antes de assumir compromisso.');
    if(s.etapa===0){s.provaDia=s.data;s.etapa=1;return fim('Cor e saldo do sábado selecionado confirmados na ficha fictícia.');}
    if(s.etapa===1) {
      if(!autorizar(s))return fim('Condições de reserva incompletas. Preservar a intenção.');
      s.tentativas=1;s.etapa=2;s.pausa=true;s.efeito='incerto';
      return fim('O envio saiu. A resposta se perdeu. A execução entrou em pausa.');
    }
    if(s.etapa===2){s.pausa=false;s.etapa=3;return fim('Consulta liberada para A17. A permissão não inclui uma nova reserva.');}
    if(s.etapa===3)return executar(s,'unico');
    if(s.etapa===4&&s.recibo===1){s.credito=1;s.etapa=5;return fim('Crédito confirmado na fonte financeira.');}
    if(s.etapa===5&&s.credito===1){s.preparo=1;s.etapa=6;return fim('A loja autorizou o preparo.');}
    if(s.etapa===6&&s.preparo===1){s.entrega=1;s.etapa=7;return fim('Recebimento conferido. Pedido concluído.');}
    return fim('Falta uma condição para continuar.');
  }
  function reproduzir(lista) {
    if(!Array.isArray(lista)||lista.length>5000)throw Error('Histórico incompatível');
    return lista.reduce((s,op)=>{if(typeof op!=='string'||!/^[a-z]{3,15}$/.test(op))throw Error('Ação inválida');return executar(s,op);},inicial());
  }
  function proxima(s) {
    if(s.controle==='cancelado')return 'Rever os efeitos preservados.';
    if(s.controle!=='livre')return 'Aguardar decisão do controle humano.';
    if(s.etapa===7)return 'Pedido concluído. Conferir o histórico.';
    if(s.tempo>=s.limite||s.tempo>=s.acesso)return 'Prazo encerrado. Aguardar nova missão.';
    if(s.alternativa&&s.etapa>=4)return 'Confirmar a nova data em outra intenção.';
    if(!s.protegido&&[1,4,5,6].includes(s.etapa))return 'Restabelecer a segunda cópia.';
    return acoes[s.etapa];
  }
  return {inicial,executar,passos,acoes,reproduzir,autorizar,proxima};
}
if(typeof module!=='undefined')module.exports=criarMotor;
