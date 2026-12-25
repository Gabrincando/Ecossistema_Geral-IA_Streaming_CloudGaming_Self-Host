from experimentos import *

def x03():
    v=mk('Raias de responsabilidade','Quem responde pela próxima confirmação?',
        'Leia de cima para baixo. A passagem entre raias transfere uma tarefa limitada. Apenas o estoque escreve a reserva.')
    for x,n,k in [(14,'01   ATENDIMENTO','blue'),(298,'02   COORDENAÇÃO','jade'),(582,'03   ESTOQUE','amber'),(866,'04   REVISÃO','plum')]:
        band(v,x,14,277,511,n,k)
    items=[(152,120,'01','Receber A17','Texto e quantidade','Recepção','O pedido pertence à área correta.','Confirmar projeto e canal.','blue'),
           (437,120,'02','Dividir a tarefa','Uma frente temporária','Coordenação','A ficha delega apenas a conferência de cor e saldo.','Reduzir o escopo.','jade'),
           (721,272,'03','Ler as unidades','Sem liberar o pedido','Estoque','Variante e saldo livre conferidos para sábado.','Retornar a dúvida sem preencher por suposição.','amber'),
           (1004,272,'04','Contestar a prova','Sem gravar reserva','Revisão','A evidência pertence às duas unidades e à data escolhida.','Rejeitar foto genérica ou texto antigo.','plum'),
           (437,427,'05','Aceitar a prova','Encerrar frente auxiliar','Coordenação','A confirmação foi verificada na origem.','Pedir correção ao mesmo responsável.','jade'),
           (721,427,'06','Único escritor','Reserva sob autorização','Estoque','Posse atual e intenção única.','Invalidar a posse anterior. Não duplicar.','amber')]
    for x,y,*it in items:node(v,x,y,*it,w=230,h=102)
    seta(v,0,1,'pedir','Pedido e objetivo','Dados de contato','Vincular a A17')
    seta(v,1,2,'delegar','Variante, dia e quantidade','Histórico privado','Consultar uma única área',579,195,via=[(437,195),(721,195)])
    seta(v,2,3,'prova','Ficha da unidade','Outras vendas','Verificar devolução')
    seta(v,3,4,'devolver','Parecer e localização','Poder de escrita','Aceitar ou pedir ajuste',578,346,via=[(1004,346),(437,346)],key='plum',dash=True)
    seta(v,4,5,'liberar','Intenção delimitada','Credenciais','Uma escrita válida')
    note(v,152,268,'Pedido recebido','blue',218)
    note(v,152,291,'ainda aguarda prova.','blue',218)
    note(v,1004,427,'Uma revisão não abre','plum',225)
    note(v,1004,449,'outras áreas.','plum',211)
    return estudo(v,'Uma equipe confere a cor. Outra pessoa testa a prova. Só uma autoridade escreve.',
      'As raias devem distinguir quem recebe, quem executa e quem valida.',
      'Recebimento, execução e aceite têm evidências diferentes. A delegação de leitura terminou sem conceder outra escrita.',
      'Devolva a prova à coordenação. Confirme a posse no destino antes do envio.',
      'Quem pode concluir?','A pessoa encarregada da cor enviou uma ficha.',[
      ['Executor libera tudo','A conferência de cor não concede autoridade para liberar o pedido ou aceitar o Pix.','esperar'],
      ['Origem confere','A origem compara as unidades com a data, aceita a prova e devolve a reserva ao único escritor habilitado.','avancar'],
      ['Dois escritores','Uma disputa pela mesma intenção deve impedir a segunda confirmação.','esperar']])

def x04():
    v=mk('Cadeia de evidências','Qual trecho sustenta a promessa?',
        'A leitura parte da afirmação. Siga cada ramo até a fonte e confira sujeito, condição, sinal e versão.')
    band(v,14,15,304,510,'AFIRMAÇÃO','blue')
    band(v,361,15,419,510,'EVIDÊNCIA CANDIDATA','ink')
    band(v,823,15,322,510,'CONCLUSÃO','jade')
    node(v,164,265,'A17','Duas brancas?','Qual sábado está livre?','Atendimento','A pergunta distingue cadastro, variante e disponibilidade.','Separar os três fatos.','blue',249,115,2)
    for i,(k,t,l,dec,why,src) in enumerate([
      ('amber','Foto de catálogo','Ave ilustrativa · sem unidade','Ilustra a espécie','Falta o vínculo','Imagem de referência'),
      ('red','Revisão 6','“Duas não estão livres”','Não comprova','Negação e versão antiga','Ficha anterior'),
      ('jade','Revisão 7','“U1 e U2 brancas, livres dia 12”','Sustenta o dia 12','Somente nessa data','Ficha vigente')]):
        y=119+i*153
        node(v,579,y,'E'+str(i+1),t,l,src,'Conferir trecho, dia, identidade e estado da edição.','Não converter uma exclusão em quantidade válida.',k,319,105,i+4)
        node(v,984,y,'R'+str(i+1),dec,why,'Revisão','Fonte atual e específica para o dia 12.' if i==2 else 'Esta fonte não sustenta a promessa.','Solicitar prova específica das duas unidades.',k,251,105,8 if i==2 else 1)
        rota=[] if i==1 else [(343,265),(343,y)]
        seta(v,0,1+i*2,'ler','Afirmação e data','Dados da pessoa','Leitura restrita à fonte',via=rota,key=k,dash=i!=2)
        seta(v,1+i*2,2+i*2,['vínculo','sinal','vigência'][i],'Trecho e localização','Documento inteiro','Contestar o suporte',801,y,key=k,dash=i!=2)
    return estudo(v,'Uma foto, uma negativa antiga e uma ficha atual parecem falar do mesmo pedido.',
      'O trecho e a revisão juntos devem distinguir correspondência de palavras e confirmação.',
      'Só a revisão 7 associa as duas unidades à cor e ao sábado escolhido. A frase negativa foi preservada.',
      'Se a autoridade ficar indisponível, apresente a cópia datada e aguarde nova confirmação.',
      'Qual evidência preserva a condição?','A pergunta é sobre o dia 12 e as duas unidades específicas.',[
      ['Imagem','A foto não identifica U1 e U2. A prova da variante continua ausente.','esperar'],
      ['Revisão 6','A expressão “não estão livres” rejeita uma afirmação positiva. A versão é histórica.','esperar'],
      ['Revisão 7','U1 e U2 estão livres para o dia 12, na edição confirmada. Outro dia exige nova verificação.','avancar']])

def x06():
    v=mk('Fronteira de dados','Quais campos podem chegar ao estoque?',
        'O filtro considera quem solicita, quem observa e para que serve cada dado. Só a seleção autorizada atravessa a fronteira.')
    band(v,12,16,323,510,'ENTRADA SINTÉTICA','blue')
    band(v,391,82,374,371,'PERMISSÃO POR CAMPO','ink')
    band(v,823,16,323,510,'DUAS SAÍDAS','jade')
    for i,(k,t,s) in enumerate([('blue','Pedido','A17 · 2 aves'),('blue','Variante e data','Brancas · dia 12'),('amber','Outros dados','Contato, áudio e Pix')]):
        node(v,174,120+i*151,'D'+str(i+1),t,s,'Atendimento','A finalidade do uso foi identificada.','Omitir dados desnecessários.',k,244,99,i)
    node(v,578,266,'P','Filtro de finalidade','Consultas ao estoque','Política do projeto','Identificar leitor, destino efetivo e observadores.','Suspender se um observador inesperado receber os campos.','plum',267,116,1)
    node(v,985,148,'SIM','Enviar ao estoque','ID, quantidade, cor e dia','Estoque','Quatro campos mínimos, sem contato ou comprovante.','Revogar o acesso e os derivados afetados.','jade',252,115,8)
    node(v,985,399,'NÃO','Reter na origem','Contato, áudio e Pix','Titular da área','O estoque não recebe o material omitido.','Verificar índice, registros e cópias temporárias.','red',252,115,1)
    for i in range(3):
        y=120+i*151
        seta(v,i,3,'filtrar','Tipo e finalidade','Conteúdo bruto','Examinar localmente',via=[(357,y),(357,266)] if i!=1 else [],key='blue')
    seta(v,3,4,'mínimo','Pedido, quantidade, cor e dia','Contato, áudio, Pix','Consulta ao estoque',794,148,via=[(746,266),(746,148)])
    seta(v,3,5,'reter','Decisão de retenção','Dados de contato','Bloquear saída',794,399,key='red',via=[(746,266),(746,399)],dash=True)
    note(v,578,374,'Revogou o acesso?','plum',290)
    note(v,578,401,'Reveja também os derivados.','plum',310)
    return estudo(v,'A tarefa precisa de quatro campos. O pedido original contém mais informações.',
      'Um filtro por campo deve mostrar tanto o que circula quanto o que fica na origem.',
      'A consulta usa pedido, quantidade, cor e data. Um observador não permitido fecha a saída inteira.',
      'Identifique destino e observadores novamente. Invalide derivados após uma revogação.',
      'O que enviar?','O destino autorizado é exclusivamente o estoque.',[
      ['Pedido inteiro','A rota exporia contato e dados financeiros sem necessidade. Reduza os campos.','esperar'],
      ['Quatro campos','Só pedido, quantidade, cor e data chegam ao estoque. A consulta não cria uma reserva.','avancar'],
      ['Pasta observada','Uma cópia inesperada mudaria o destino efetivo. Interrompa antes de gravar.','esperar']])

def x10():
    v=mk('Convergência da busca','Como localizar a ficha vigente por três caminhos?',
        'Título, atributo e projeto apontam para uma única identidade. A permissão precede a pesquisa e a autoridade confirma a revisão.')
    band(v,16,15,306,510,'ENTRADAS PERMITIDAS','blue')
    band(v,841,15,303,510,'ELEGIBILIDADE','jade')
    for i,(t,s) in enumerate([('Título','Ficha de aves'),('Característica','Branca · unidade U1'),('Projeto','Pedido A17')]):
        node(v,167,120+i*151,'Q'+str(i+1),t,s,'Consulta local','A consulta é autorizada dentro da área.','Retirar sugestões fora do escopo.','blue',243,103,2)
    node(v,566,269,'ID','Um só registro','Ficha F-17 · revisão 7','Curadoria','As três entradas apontam para a mesma identidade.','Reunir aliases sem duplicar a autoridade.','plum',252,114,5)
    node(v,994,146,'V7','Vigência provada','Versão 7 · dia 12','Autoridade da área','A revisão mais recente cobre a variante e a data.','Exibir localizador e data da cópia.','jade',238,111,8)
    node(v,994,398,'V6','Versão histórica','Somente com acesso','Arquivo histórico','A versão foi substituída. O motivo exige registro.','Sem acesso, omitir até o título e as sugestões.','amber',238,111,4)
    for i in range(3):
        y=120+i*151
        seta(v,i,3,['texto','atributo','vínculo'][i],'Termo autorizado','Outros projetos','Filtrar antes da busca',364,y,
          via=[] if i==1 else [(375,y),(375,269)],key='blue')
    seta(v,3,4,'confirmar','Identidade e revisão','Outras versões','Confirmar vigência',804,146,via=[(733,269),(733,146)])
    seta(v,3,5,'arquivar','Vínculo de substituição','Área restrita','Ler histórico autorizado',804,398,via=[(733,269),(733,398)],dash=True,key='amber')
    note(v,581,103,'A semelhança encontra candidatos.','plum',377)
    note(v,581,441,'A autoridade confirma a revisão.','plum',380)
    return estudo(v,'Encontre a mesma ficha pelo título, pela cor ou pelo pedido que a utiliza.',
      'Três índices devem resolver a mesma identidade, sem confundir semelhança e vigência.',
      'As três entradas retornam F-17 na revisão 7. Se a autoridade não responde, a cópia não recebe status de vigente.',
      'Volte pelo vínculo da ficha ao pedido. Se o acesso mudou, descarte resultados derivados.',
      'Qual pesquisa resolve a dúvida?','Procure a ficha por uma entrada autorizada e confirme a revisão.',[
      ['Título e revisão','Ficha de aves aponta para F-17. A autoridade confirma a revisão 7 para o dia 12.','avancar'],
      ['Cor sem vigência','A característica localiza a ficha, mas falta demonstrar se a cópia continua atual.','esperar'],
      ['Projeto revogado','Nenhum título ou sugestão é exibido quando o projeto perde autorização.','esperar']])
