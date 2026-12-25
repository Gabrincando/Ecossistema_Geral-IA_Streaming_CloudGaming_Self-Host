from experimentos import *

def x01():
    v=mk('Panorama radial','Qual é a primeira dúvida que muda a decisão?',
        'Comece no centro. Os números marcam a sequência de checagem. Os raios agrupam assuntos e não medem prioridade.')
    v['deco']=[['circle',580,270,238,None,'#B4CFCC',1.5],['circle',580,270,156,'#E0F6EB','#A8D9CB',1.3]]
    node(v,580,270,'A17','Duas brancas','Sábado · Pix relatado','Coordenação','Objetivo, variante, data e pedido corretos.','Localizar a primeira prova obrigatória que falta.','jade',230,110,0)
    items=[
      (580,70,'01','Unidades','Duas cadastradas','Atendimento','A ficha indica duas aves, sem garantir a cor.','Consultar as unidades.','blue'),
      (957,129,'02','Variante','Cor desconhecida','Estoque','As duas aves são brancas.','Solicitar a confirmação da cor.','amber'),
      (957,407,'03','Data e saldo','Sábado a identificar','Estoque','A data exata tem duas livres.','Recalcular o saldo para o novo dia.','amber'),
      (580,471,'04','Reserva','Nenhum envio inicial','Estoque','A autorização e a cópia estão válidas.','Se houve tentativa, conciliar antes de agir.','jade'),
      (203,407,'05','Crédito','Pix por confirmar','Financeiro','Pedido e valor constam da fonte financeira.','Aguardar confirmação da fonte.','plum'),
      (203,129,'06','Entrega','Liberação pendente','Expedição','Há liberação própria e recibo de entrega.','Manter a pendência.','plum')]
    for x,y,*a in items:node(v,x,y,*a,w=242,h=99)
    for i,l in enumerate(['ficha','cor','saldo','envio','crédito','recibo']):
        seta(v,0,i+1,l,items[i][4],'Mensagem completa',items[i][5],key=items[i][-1],dash=i>2)
    note(v,193,273,'Etapas posteriores','plum',215)
    note(v,963,273,'Primeiras pendências','amber',245)
    return estudo(v,'Seis assuntos cercam o mesmo pedido. A numeração mostra por onde começar.',
      'Numeração explícita deve identificar a pendência anterior à reserva, mesmo quando o Pix chama mais atenção.',
      'A primeira pendência é a cor. Depois de confirmada, ainda falta comprovar o saldo do sábado. A distância ao centro não resolve a ordem.',
      'Volte à primeira condição sem prova. Preserve as demais confirmações válidas.',
      'Por onde começar?','O cadastro já foi localizado. Qual pergunta desbloqueia o próximo passo?',[
      ['Perguntar a cor','A equipe confirma as duas unidades brancas. A próxima prova é o saldo da data.','avancar'],
      ['Conferir apenas o Pix','Mesmo com crédito, a loja ainda não conhece a variante e o saldo de sábado.','esperar'],
      ['Reservar pela contagem','Duas cadastradas podem não estar livres. A primeira dúvida permanece.','esperar']])

def x02():
    v=mk('Árvore de decisões','O que muda ao trocar somente o sábado?',
        'Os ramos partem da mesma ficha e mantêm a mesma cor. O único dado alterado é a data para a qual se consulta o saldo.')
    band(v,377,18,766,229,'RAMO A    /    DATA PRESERVADA','jade')
    band(v,377,292,766,230,'RAMO B    /    DATA ALTERADA','amber')
    node(v,161,270,'A17','Ficha original','Duas brancas · dia 12','Atendimento','Duas aves brancas e livres para o dia 12, com permissão.','Guardar o original antes de alterar a condição.','blue',255,113,5)
    for i,(y,dia,disponivel,k) in enumerate([(148,'12',True,'jade'),(411,'19',False,'amber')]):
        r='A' if i==0 else 'B'
        node(v,571,y,r+'1','Sábado, dia '+dia,'Mesmas aves e quantidade','Estoque',
             'A data da consulta corresponde à prova.' if disponivel else 'Uma ficha do dia 19 confirmaria o saldo.',
             'Solicitar a disponibilidade para a data escolhida.',k,239,108,4)
        node(v,972,y,r+'2','Solicitar uma vez' if disponivel else 'Rever o saldo','Prova específica vigente' if disponivel else 'Sem prova para o dia 19',
             'Responsável da loja','A prova de saldo e a autorização cobrem a data solicitada.','Não reutilizar a prova de outro dia.',k,253,108,8 if disponivel else 2)
        seta(v,0,1+i*2,'manter' if i==0 else 'trocar','Dia '+dia,'Dados financeiros','Criar ramo em cópia',363,y,via=[(327,270),(327,y)],key=k,dash=bool(i))
        seta(v,1+i*2,2+i*2,'confere' if disponivel else 'falta prova','Variante, dia e saldo','Outras datas','Validar saldo',767,y,key=k,dash=bool(i))
    note(v,160,368,'Uma única variável','blue',245)
    return estudo(v,'Compare dois sábados com as mesmas duas aves e a mesma autorização.',
      'Uma comparação isolada deve invalidar somente a prova do dia alterado e preservar o ramo A.',
      'O dia 12 admite solicitação. Para o dia 19 falta consultar o saldo. Trocar o dia após um envio preserva a dúvida da tentativa original.',
      'Releia a ficha da nova data. Não descarte a tentativa anterior.',
      'Qual ramo pode prosseguir?','A fonte atesta a disponibilidade do dia 12. Nenhum envio ocorreu.',[
      ['Dia 12','A prova e a data coincidem. Uma solicitação pode prosseguir se o controle continua válido.','avancar'],
      ['Dia 19','As aves continuam brancas. O saldo para esta data ainda não foi confirmado.','esperar'],
      ['Mudar após um envio','Mantenha a tentativa original em conciliação. A nova data exige nova prova.','esperar']])

def x05():
    v=mk('Linha do tempo','Em que momento a reserva deixou de ser conhecida?',
        'Separe o relógio da contagem de operações. O tempo passa mesmo quando o pedido fica parado.')
    band(v,13,15,1134,231,'HISTÓRICO    /    A TENTATIVA PERMANECE REGISTRADA','blue')
    for x,hora in zip([146,433,724,1012],['14h05','14h06','14h07','14h10']):
        note(v,x,201,hora,'blue',122)
    v['deco']=[['line',61,220,1099,220,BLUE,2]]+[['circle',x,220,5,WHITE,BLUE,2] for x in [146,433,724,1012]]
    items=[('01','Pronto','0 envios','Estoque','Variante e saldo do dia confirmados.','Conferir os dados ausentes.','blue'),
           ('02','Solicitado','1 envio','Executor','Uma intenção foi registrada antes da tentativa.','Preservar a chave e os parâmetros.','blue'),
           ('03','Em dúvida','0 recibos','Coordenador','A resposta se perdeu após o envio.','Pausar e bloquear repetição.','amber'),
           ('04','Consulta liberada','Sem novo envio','Titular','A ordem recente permite ler o destino.','Aguardar liberação explícita.','jade')]
    for x,it in zip([146,433,724,1012],items):node(v,x,118,*it,w=207,h=103)
    for i,(l,x) in enumerate([('enviar',289),('perda',579),('retomar',868)]):seta(v,i,i+1,l,'Pedido, data e chave','Outros pedidos','Autoridade do estado seguinte',x,118,key='amber' if i==1 else 'jade')
    for i,(x,k,t,sub) in enumerate([(199,'amber','Nada visível','Pode haver atraso'),(580,'jade','Um compatível','Reler o recibo'),(961,'red','Dois ou diferente','Investigar conflito')]):
        node(v,x,413,'R'+str(i),t,sub,'Conciliação','Exatamente um efeito compatível e recibo atual.','Não repetir sob incerteza.',k,264,115,8 if i==1 else 2)
        seta(v,3,4+i,['zero','um','outro'][i],'Intenção e parâmetros exatos','Demais transações','Consultar sem escrita',x,312,
             via=[(1136,118),(1136,266),(x,266)],key=k,dash=i!=1)
    note(v,579,505,'O recibo de estoque não comprova o Pix.','ink',780)
    return estudo(v,'Uma tentativa, nenhuma resposta e três leituras possíveis do destino.',
      'Contagens explícitas devem impedir que a espera seja interpretada como falha comprovada.',
      'Uma consulta sem resultado mantém uma tentativa e nenhum recibo. Uma leitura posterior compatível permite conciliar sem reenviar.',
      'Confira a ordem, leia o destino e preserve o efeito incerto até prova única.',
      'O que o estoque devolveu?','Uma única tentativa saiu antes da pausa. A consulta acaba de ser autorizada.',[
      ['Nenhum resultado','Atraso é possível. Uma tentativa, uma consulta e nenhum recibo. Não há autorização para repetir.','esperar'],
      ['Um compatível','Uma tentativa, uma consulta e um recibo relido. Conferir o crédito agora.','avancar'],
      ['Dois registros','O retorno é ambíguo. Uma tentativa e uma consulta, sem recibo aceito.','esperar']])
