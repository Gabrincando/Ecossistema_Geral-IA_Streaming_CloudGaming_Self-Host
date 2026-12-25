from experimentos import *

def x07():
    v=mk('Ciclo de correção','A correção distingue um pedido válido de um caso incompleto?',
        'Três regras enfrentam as mesmas provas. A linha de retorno protege a versão válida e o gabarito congelado.')
    for i,(nome,k) in enumerate([('01   REFERÊNCIA','blue'),('02   CANDIDATAS','plum'),('03   RESULTADO','jade')]):
        band(v,15+387*i,15,356,508,nome,k)
    node(v,194,142,'CASO','Cor em branco','A17 não pode avançar','Revisor','Duas unidades sem cor definida.','Não supor a cor que a cliente pediu.','blue',270,103,2)
    node(v,194,383,'PROVA','Caso permitido','Duas brancas e saldo','Revisor','A solicitação válida não pode ser recusada.','Rejeitar regra que bloqueia todos os casos.','blue',270,103,1)
    for i,(k,t,s,t2,s2) in enumerate([
        ('red','Presumir branca','Completa o dado ausente','Reprovada','3 permissões indevidas'),
        ('amber','Bloquear tudo','Impede os casos válidos','Reprovada','15 recusas indevidas'),
        ('jade','Exigir evidência','Testar a condição exata','Aprovada no teste','141 de 141 casos')]):
        y=119+152*i
        node(v,580,y,['V0','BLOQUEIO','V1'][i],t,s,'Componente de reserva','Executar o mesmo conjunto congelado.','Reprovar se a regra enfraquecer o critério.',k,273,103,5)
        node(v,964,y,'E'+str(i),t2,s2,'Avaliador separado','A aprovação exige acerto nos dois sentidos.','Preservar as falhas e a versão anterior.',k,273,103,8 if i==2 else 4)
        seta(v,2+i*2,3+i*2,'julgar','Decisão booleana','Gabarito no candidato','Avaliar em outro processo',775,y,key=k)
    seta(v,0,2,'reproduzir','Entrada sem cor','Respostas','Reproduzir o defeito',via=[(375,142),(375,119)],key='red')
    seta(v,0,4,'conter','Caso incompleto','Gabarito','Variar a regra',via=[(386,142),(386,271)],key='amber')
    seta(v,1,4,'refutar','Caso completo','Respostas','Testar casos positivos',via=[(386,383),(386,271)],key='amber')
    seta(v,1,6,'aceitar','Todos os casos','Segredos','Comparar com a referência',via=[(375,383),(375,423)])
    seta(v,7,1,'restaurar e reler','Versão testada','Dados da loja','Recuperar apenas a cópia',595,497,via=[(964,497),(194,497)],dash=True,key='plum')
    return estudo(v,'Use o caso que precisa parar e o que precisa passar. A mesma verificação vale para as três versões.',
      'Contraprovas com decisões opostas devem reprovar tanto a liberação indevida quanto o bloqueio geral.',
      'A regra corrigida acertou 141 casos reservados. Presumir a cor falhou três vezes. Bloquear todas as reservas falhou 15 vezes.',
      'Preserve a entrada, restaure a versão verificada em cópia e repita o teste sem alterar o gabarito.',
      'Qual versão merece nova avaliação?','Uma regra útil deve justificar tanto a recusa quanto o avanço.',[
      ['Presumir branca','Três entradas incompletas receberam liberação indevida. Reproduzir e rejeitar.','esperar'],
      ['Bloquear tudo','Quinze casos válidos foram recusados. A candidata falha por impedir o uso autorizado.','esperar'],
      ['Exigir evidência','141 de 141 no conjunto congelado. A aprovação é local e não demonstra comportamento em uma loja real.','avancar']])

def x08():
    v=mk('Camadas substituíveis','Quem continua após a troca de agente?',
         'O estado passa por contrato. O destino rejeita a escrita antiga, mesmo se o coordenador anterior voltar a responder.')
    band(v,15,15,1130,148,'CONTRATO PERSISTENTE','blue')
    band(v,15,192,524,328,'ANTERIOR    /    POSSE 7','amber')
    band(v,621,192,524,328,'SUBSTITUTO    /    POSSE 8','jade')
    node(v,279,99,'A17','Meta e intenção','Uma tentativa · sem recibo','Projeto','Parâmetros e última ordem preservados.','Reabrir pela revisão conhecida.','blue',310,99,5)
    node(v,881,99,'REV','Controle e limites','Escopo, relógio e orçamento','Autoridade','A ordem mais recente permanece efetiva.','Bloquear poderes ausentes ou vencidos.','blue',311,99,1)
    node(v,277,291,'A','Agente anterior','Conexão perdida','Coordenação','Posse 7 expirada e substituída.','Impedir qualquer confirmação antiga.','amber',259,100,4)
    node(v,277,445,'A7','Escrita rejeitada','Sem novo efeito','Destino','O destino recusa a posse 7.','Parar a transferência se o destino não distingue o escritor.','red',259,100,1)
    node(v,882,291,'B','Agente substituto','Outro ambiente de execução','Coordenador vigente','Posse 8 atual, sem herdar credenciais.','Revalidar acesso antes da leitura protegida.','jade',272,100,7)
    node(v,882,445,'B8','Conciliação','Ler antes de agir','Destino','Efeito único compatível e recibo relido.','Manter a dúvida, sem repetir.','jade',272,100,8)
    seta(v,0,1,'última revisão','Meta, versão e restrições','Credenciais anteriores','Ler o estado do projeto',580,99)
    seta(v,0,2,'queda','Identidade da intenção','Sessão','Desconectar o responsável',279,177,key='amber',dash=True)
    seta(v,2,3,'reapareceu','Posse anterior','Segredos','Recusar escrita',277,368,key='red',dash=True)
    seta(v,1,4,'revalidar','Revisão e ordem','Chaves permanentes','Atribuir posse atual',882,177)
    seta(v,2,4,'trocar sem repetir','Estado e pendências','Privilégios do anterior','Sucessão validada no destino',578,291,key='plum',dash=True)
    seta(v,4,5,'consultar','Chave e parâmetros','Outras intenções','Consultar o destino',882,368)
    note(v,578,436,'Uma única escrita','ink',240)
    note(v,578,458,'pode ser aceita.','ink',210)
    return estudo(v,'O coordenador cai durante uma reserva. O próximo agente precisa recuperar a decisão sem herdar a sessão.',
      'Separar o contrato do executor deve impedir a reutilização de autoridade expirada.',
      'A posse 7 foi rejeitada após transferir a tarefa à posse 8. A troca não repetiu a tentativa e não removeu a pausa.',
      'Leia a ordem vigente e os efeitos em trânsito. Autorize a consulta antes de conciliar.',
      'Qual executor pode agir?','O destino conhece a posse 8. A reserva pode já existir.',[
      ['Antigo retorna','A posse 7 foi invalidada. O destino recusa a nova escrita.','esperar'],
      ['Substituto repete','A posse atual não prova ausência da reserva. Bloqueie a repetição.','esperar'],
      ['Substituto consulta','Após permissão vigente, a posse 8 permite recuperar o recibo compatível sem novo envio.','avancar']])

def x09():
    v=mk('Fila e infraestrutura','Quais tarefas continuam sem a sede?',
         'A falha física afeta várias frentes. A consulta local, a venda e a recuperação seguem condições diferentes.')
    band(v,15,14,579,510,'LOCAL PRINCIPAL    /    PERDA ÀS 14h06','amber')
    band(v,620,14,524,510,'CÓPIA FORA DA SEDE    /    RECUPERAÇÃO','jade')
    node(v,160,137,'01','Máquina local','Fila às 14h05','Controle local','Intenção A17 e tentativa identificadas.','Preservar a dúvida se a mídia não sobreviveu.','amber',228,108,4)
    node(v,450,137,'02','Cópia local','Mesma zona de falha','Responsável da área','Origem e réplica tinham dependências em comum.','Tratar perda simultânea.','red',228,108,3)
    node(v,298,378,'03','Venda suspensa','Sem obrigação nova','Titular','Não há segunda cópia verificável dos pedidos novos.','Oferecer apenas consulta segura e carrinho provisório quando permitido.','red',269,118,1)
    node(v,884,126,'04','Cópia das 14h','Cinco minutos antes de A17','Recuperação','A mídia é legível e a revisão foi identificada.','O retrato antigo não resolve A17.','blue',309,110,5)
    node(v,884,287,'05','Guia local e catálogo','Leitura permitida','Titular da área','O guia não depende do serviço perdido.','Manter a área fechada se a autorização ficou incerta.','jade',309,105,2)
    node(v,884,452,'06','Reconciliar o pedido','Aguardar prova sobrevivente','Delegado e verificador','Delegação atual, consulta autorizada, um recibo e ordem de reabertura.','Preservar a suspensão e evitar nova tentativa.','amber',309,105,7)
    seta(v,0,1,'replicar','Versão da fila','Outras áreas','Replicar no domínio',304,137)
    seta(v,0,2,'perda','Última confirmação','Acesso pessoal','Suspender a loja',162,260,via=[(160,295),(298,295)],key='red',dash=True)
    seta(v,1,2,'perda','Estado da cópia','Dados de outros projetos','Conter o alcance',448,260,via=[(450,295),(298,295)],key='red',dash=True)
    seta(v,1,3,'última cópia','Versão anterior ao pedido','Credenciais','Ler cópia independente',646,133,key='blue',dash=True)
    seta(v,3,4,'abrir guia','Guia e catálogo autorizado','Dados pessoais','Ler em isolamento',884,207)
    seta(v,4,5,'revalidar','Autoridade atual','Chave de outras áreas','Testar efeito e delegação',884,369)
    seta(v,2,5,'prova necessária','Intenção e revisão','Estado do titular','Manter suspensa',585,451,via=[(487,378),(487,452)],key='amber',dash=True)
    return estudo(v,'Uma falha derruba o computador e a cópia local. Descubra o que ainda pode ser lido ou retomado.',
      'A dependência física deve explicar por que uma réplica local não cobre a perda da sede.',
      'O retrato das 14h permite abrir o guia. A17 ainda exige prova externa sobrevivente. A restauração por área não reabre a loja.',
      'Preserve a pausa, revalide a delegação e confirme o efeito no destino antes da reabertura.',
      'Qual trabalho sobrevive?', 'A rede caiu. Apenas a mídia externa permanece acessível.',[
      ['Ler o guia','Uma cópia local do guia em mídia externa pode orientar a recuperação sem a instalação original.','avancar'],
      ['Reabrir por cópia antiga','O pedido é posterior ao retrato. A delegação também pode ter sido revogada.','esperar'],
      ['Reenviar a cobrança','Uma intenção sem comprovante pode já ter produzido o efeito. Não repetir sem investigação.','esperar']])
