"""Sete projeções da edição de engenharia. Estado técnico de referência."""
from grafico import *
from apresentacao import percurso
import json
import csv

HERE=Path(__file__).parent

def base():
    return json.loads((HERE/'contratos.json').read_text('utf-8'))

def trilhas():
    import re
    def cap(k):
        s=(HERE.parent/'docs'/'cadernos'/f'{k}.md').read_text('utf-8')
        s=re.sub(r'\[([^]\n]+)\]\([^)]+\)',r'\1',s)
        return s.replace('**','').replace(chr(96),'')
    def tab(s,regex):
        return [[c.strip() for c in t.split('|')[1:-1]] for t in s.splitlines() if re.match(regex,t)]
    a6=cap('a6')
    secoes=a6.split('\n### P')[1:]
    entradas=['Guia em texto e identificação do projeto','P00','P00 e P01','P01 e P02','P02 e P03','P00 e P03','P02, P03 e P05','P03 e P06','P04 a P07','P00 e inventário próprio','P01 a P03 e cópia fora da sede','P03, P07 e P10','Núcleo comprovado e caso de uso','Provas e cópias das áreas afetadas','Etapas aplicáveis e critérios de recuperação']
    volta=['Guardar o estado anterior com data e lacunas.','Usar o guia mínimo e a referência preservada.','Fechar a área e manter o controle local.','Reler o último efeito antes de retomar a fila.',
           'Recriar índice por área a partir do texto.','Voltar à rota local qualificada ou ao texto.','Restaurar adaptador e invalidar posse anterior.','Congelar a missão e manter o último ponto.',
           'Reter apenas a trilha que falhou.','Retomar a cópia local, sem depender do notebook.','Conservar o original e operar só na cópia isolada.',
           'Suspender novos compromissos e conciliar os anteriores.','Desligar a extensão e repetir o percurso mínimo.','Reverter o componente sem apagar trabalho humano.','Reabrir a etapa que falhou e documentar a lacuna.']
    result=[]
    for i,s in enumerate(secoes):
        linhas=s.splitlines()
        nome='P'+linhas[0]
        itens=[re.sub(r'^\d+\. ','',l) for l in linhas if re.match(r'^\d+\. P\d\d\.',l)]
        saida=next((l[7:] for l in linhas if l.startswith('Saída. ')),None)
        if i==8:
            itens=[' · '.join(r) for r in tab(s,r'^\| (Aprendizagem|Pesquisa documental|Programação)')]
            itens+=['P08.4 · Interromper cada trilha e retomar com outra interface ou agente.','P08.5 · Comparar esforços, erros e tempo de conclusão.']
            saida='Provar separadamente aprendizagem, pesquisa e programação com retomada e contraprova.'
        if i==9:
            itens+=[' · '.join(r) for r in tab(s,r'^\| D\d\d')]
            saida='Qualificar o aparelho, rede, cópia, consumo e clientes antes de depender do servidor.'
        if i==14:saida=next(l for l in linhas if l.startswith('Critério final')).split('. ',1)[1]
        assert itens and saida,nome
        result.append(dict(t=nome,itens=itens,saida=saida,dep=entradas[i],ret=volta[i]))
    assert len(result)==15
    return {'trilhas':result,'inventario':tab(cap('a2'),r'^\| A\d\d ·'),'matriz':tab(cap('a5'),r'^\| V\d ·')}

def catalogo():
    def csvfile(fn):
        with (HERE.parent/'atlas'/fn).open(encoding='utf-8-sig',newline='') as h:
            return list(csv.reader(h,delimiter=';'))[1:]
    return {'eventos':csvfile('Catalogo-113.csv'),'mascaras':csvfile('Cenarios-256.csv'),
            'ranking':csvfile('Ranking-20.csv'),**base(),**trilhas()}

def mapa():
    v=mk('Contexto','Onde a IA pode atuar?',
        'Uma pessoa define o alcance. A coordenação verifica a prova e pede um efeito ao único destino competente.')
    band(v,16,15,327,510,'01    CONTROLE','blue')
    band(v,363,15,436,510,'02    DECISÃO LOCAL','jade')
    band(v,819,15,325,510,'03    DESTINOS','plum')
    rows=[
    (181,125,'A01','Pessoa e canais','Pedir, assumir ou pausar','Titular','A origem, o pedido e a última ordem estão identificados.','Sem canal remoto, preservar controle local e limitar o trabalho.','blue',0),
    (181,279,'A02','Política por projeto','Ação, dados, destino e prazo','Titular da área','A vigência cobre o ator, o observador e a finalidade.','Reter o efeito em conflito. Rever permissões antes de consultar.','blue',1),
    (181,433,'A03','Projetos paralelos','Uma ideia, hipóteses isoladas','Coordenação','Nova fonte vinculada à mesma ideia. Hipóteses têm revisão própria.','Isolar a variante sem duplicar a fila ou a autoridade.','blue',6),
    (581,125,'A04','Fila e intenção','Uma escrita válida por alvo','Coordenador atual','A tentativa tem chave, revisão, prazo, custo e responsável.','Bloquear o escritor antigo no destino. Conferir pendências.','jade',4),
    (581,279,'A06 · A07','Busca e prova','Versão, condição e trecho','Verificador','O sujeito e o valor pertencem à afirmação vigente.','Preservar negação e lacunas. Buscar evidência contrária.','jade',2),
    (581,433,'A08 · A09','Modelo e ferramentas','Regra local antes da inferência','Executor designado','Autorizar a operação mínima e reler o efeito no destino.','Nenhum envio externo automático se a capacidade faltar.','jade',7),
    (982,125,'A05','Acervo','Obra, edição e exemplar','Curadoria','A fonte é elegível para o uso solicitado na área correta.','Preservar a ficha. Impedir leitura de itens retidos.','plum',5),
    (982,279,'A10 · A11','Registro e revisão','Cofre e repositório privado','Publicador e revisor','Cada destino tem sua própria leitura e revisão-base.','Guardar conflito, preservar texto humano e reparar apenas o lado pendente.','plum',3),
    (982,433,'A12 · A13','Recuperação e teste','Cópia isolada, guia e retorno','Responsável autorizado','Reconstrução em cópia e passagem em ensaio verificável.','Manter a origem intocada. Reabrir a operação requer outra autorização.','plum',8)]
    for x,y,k,t,s,o,p,f,c,ic in rows:node(v,x,y,k,t,s,o,p,f,c,257 if x==581 else 253,102,ic)
    def e(a,b,l,at,s,m,r,**kw):
        edge(v,rows[a][2],rows[b][2],l,s,m,r,at=at,**kw)
    e(0,1,'validar',(181,202),'Ator e propósito','Texto integral','Identificar e validar')
    e(1,2,'vincular',(181,356),'Escopo autorizado','Outros projetos','Abrir frente restrita')
    e(0,3,'intenção',(380,125),'Identidade da tarefa e ordem vigente','Anexos','Enfileirar sem executar')
    e(1,4,'escopo',(380,279),'Recorte consultável','Áreas revogadas','Leitura limitada')
    e(2,5,'limite',(380,433),'Orçamento e revisão','Histórico alheio','Processar a hipótese')
    e(3,4,'consultar',(581,202),'Pergunta e revisão','Contato','Buscar com permissão')
    e(4,5,'decidir',(581,356),'Fato sustentado e dúvida','Fontes inelegíveis','Tomar decisão limitada')
    e(6,3,'edição',(782,125),'Metadados liberados','Cópia retida','Identificar obra e edição')
    e(6,7,'evidência',(982,202),'Localizador vigente','Exemplar integral','Manter procedência')
    e(4,7,'prova',(782,279),'Conclusão e localização','Dados alheios','Emitir parecer')
    e(5,8,'ensaiar',(782,433),'Cenário sintético','Dados pessoais','Operar em cópia')
    e(8,7,'conferir',(982,356),'Resultado e limites','Dados originais','Reler antes de aceitar',key='plum',dash=True)
    return v

def applications():
    v=mk('Aplicações e dados','Qual registro tem autoridade?',
         'O estado permanece no projeto. Índices, resumos e cópias podem ser reconstruídos sob as permissões vigentes.')
    band(v,14,16,1132,209,'FONTES COM RESPONSABILIDADES DISTINTAS','blue')
    band(v,14,303,1132,221,'','jade')
    note(v,290,337,'Cópias e controles','jade',235)
    note(v,870,337,'Consulta e confirmação','jade',235)
    names=[
    ('D01','Canais','Instrução e intervenção','Atendimento','Mensagem e revisão identificadas.','Confirmar a origem.'),
    ('D02','Estado do projeto','Intenção e autorização','Responsável do projeto','Estado, escopo, titular e tentativas vigentes.','Usar cópia datada sem promover vigência.'),
    ('D03','Biblioteca','Edição e direitos','Curadoria','Ficha e texto liberado por origem e uso.','Consultar metadados elegíveis.'),
    ('D04','Loja','Saldo e recibos','Estoque e financeiro','Efeito próprio e valor conferidos no destino.','Isolar o que continua incerto.'),
    ('D05','Painel local','Missão e controles','Coordenação','Última revisão válida e ordem efetiva visíveis.','Continuar em texto.'),
    ('D06','Obsidian e Git','Notas e edições finais','Escritor de cada área','A versão de cada lado foi relida após gravação.','Preservar edições concorrentes.'),
    ('D07','Índice derivado','Texto e busca por sentido','Consulta autorizada','A resposta inclui trecho vigente e condição.','Suspender derivados ao revogar a leitura.'),
    ('D08','Conciliação','Uma operação por intenção','Executor do domínio','Um único efeito compatível confirmado.','Desabilitar repetição e reconciliar.')]
    for i,parts in enumerate(names):node(v,145+290*(i%4),128 if i<4 else 419,*parts,'blue' if i<4 else 'jade',218,110)
    for i,l in enumerate(['controle','revisão','trecho','recibo']):
        edge(v,names[i][0],names[i+4][0],l,['Ordem vigente','Edição autorizada','Texto elegível','Chave, parâmetros e resultado'][i],
             ['Anexos','Chaves da conta','Exemplar retido','Extrato inteiro'][i],['Exibir controle','Publicar e reler','Construir índice local','Consultar operação'][i],
             at=(145+290*i,267))
    for p,q,l,x,y in [(0,1,'pedido',290,128),(2,1,'fonte',580,128),(1,5,'',0,0),(4,5,'nota',290,419),(6,5,'citar',580,419),(7,6,'prova',870,419)]:
        if l:edge(v,names[p][0],names[q][0],l,names[p][2],'Demais dados do projeto','Permissão do destino',at=(x,y))
    return v

def components():
    v=mk('Componentes','O que precisa sobreviver à troca de ferramenta?',
         'Os códigos A01 a A13 identificam funções estáveis. Um processo pode cumprir mais de uma função.')
    a=base()['contratos']
    ss=['Canais e controle','Identidade e regras','Projeto e versão','Fila e posse','Fontes e acervo',
        'Busca e contexto','Verificação','Roteamento','Efeitos','Publicação','Observação','Recuperação','Laboratório']
    sub=['Pedir ou pausar','Escopo vigente','Objetivo e revisão','Intenção única','Edição liberada','Trechos elegíveis',
         'Sinal e condição','Regra ou modelo','Adaptador e destino','Reler cada cópia','Custo e limites','Recompor a área','Refutar e restaurar']
    for i,(idname,proof,err) in enumerate(a):
        k=idname[:3]
        x=[119,349,579,809,1039][i%5] if i<5 else ([1039,809,579,349,119][i%5] if i<10 else [119,349,579][i%5])
        y=[97,269,441][i//5]
        node(v,x,y,k,ss[i],sub[i],idname.split(' · ')[1],proof,err,['blue','jade','plum'][i//5],203,106)
    for i in range(12):
        n=v['nodes'][i];m=v['nodes'][i+1]
        edge(v,n['id'],m['id'],sub[i],sub[i],'Demais campos da área',m['owner'],at=None)
    band(v,741,373,402,135,'PORTAS DE TROCA','amber')
    note(v,939,432,'Modelo, agente, harness, banco e hardware','amber',375)
    note(v,939,466,'O estado pertence ao projeto.','ink',360)
    return v

def infrastructure():
    v=mk('Implantação','Se a sede desaparecer, o que resta?',
      'Topologia proposta. A linha tracejada indica dependência opcional ou descontínua. Uma réplica no mesmo local compartilha o risco físico.')
    band(v,16,15,725,510,'LOCAL PRINCIPAL   /   ZONA DE FALHA COMUM','blue')
    band(v,771,15,373,510,'FORA DO LOCAL   /   CONTROLE SEPARADO','jade')
    items=[
    (181,133,'P05','PC principal','Windows · CPU e GPU','Computação','Perfis medidos com carga representativa, inclusive sem GPU.','Degradar para leitura ou aguardar.'),
    (570,133,'P09','Notebook servidor','Fila leve e continuidade','Operação local','Teste de recursos, energia, concorrência e partida após queda.','Continuar sem inferência ociosa.'),
    (181,385,'P01','Kit portátil','Guia, código e dependências','Recuperação','Mídia legível sem sessão nem internet, com versões verificadas.','Usar o guia externo e preservar o original.'),
    (570,385,'NAS','Dados por domínio','Versões e cópias locais','Guardião da área','Integridade e restauração testadas por domínio.','Manter a última revisão legível. Evitar escrita concorrente.'),
    (959,133,'VPS','Serviço opcional','Entrada limitada e isolada','Operador autorizado','Canal, dados permitidos, custo e disponibilidade verificados.','Retirar rota externa. Operação local permanece delimitada.'),
    (959,385,'P10','Cópia externa','Mídia offline independente','Titular ou delegado','Cópia isolada e verificável sobrevive à perda da sede.','Manter destinos fechados sem autoridade atual.')]
    for x,y,*rest in items:node(v,x,y,*rest,'blue' if x<750 else 'jade',263,112)
    specs=[(0,1,'trabalho','Tarefa sem credenciais','Dados pessoais','Delegar à fila',376,133,False),
           (1,4,'opcional','Pacote mínimo','Estado privado','Rota habilitada',763,133,True),
           (0,2,'reconstruir','Código e versões','Segredos','Preparar kit',181,256,False),
           (1,3,'persistir','Revisão autorizada','Dados de outras áreas','Escrita exclusiva',570,256,False),
           (2,3,'conferir','Inventário de versão','Chaves de recuperação','Testar leitura',376,385,False),
           (3,5,'rodízio','Cópia por área','Chave mestra','Transferir e verificar',764,385,True),
           (4,5,'reconciliar','Recibo permitido','Cópia indiscriminada','Consulta própria',959,256,True)]
    for p,q,l,s,m,r,x,y,d in specs:edge(v,items[p][2],items[q][2],l,s,m,r,at=(x,y),dash=d)
    note(v,371,498,'Um notebook em casa não substitui uma cópia fora da sede.','blue',630)
    note(v,958,498,'Reabrir requer autorização própria.','jade',329)
    return v

def lifecycle():
    v=mk('Ciclo documental','Quando uma correção vira referência?',
         'Uma revisão aceita aponta para a anterior. Cada cópia preserva procedência e pode ter um estado diferente.')
    coords=[(150,132),(440,132),(725,132),(1010,132),(1010,410),(725,410),(440,410),(150,410)]
    items=[
    ('01','Fonte','Obra, edição e licença','Curadoria','Origem e permissão para o uso conferidas.','Reter o conteúdo indevido.'),
    ('02','Extração','Unidade e localizador','Leitura','Texto vinculado à página e ao exemplar.','Marcar o trecho ilegível, sem completar por hipótese.'),
    ('03','Afirmação','Condição, sinal e valor','Analista','O trecho sustenta a conclusão nas condições indicadas.','Preservar conflito ou negação.'),
    ('04','Revisão','Versão e autoridade','Revisor','A fonte vigente foi confirmada por quem responde por ela.','Identificar como cópia datada.'),
    ('05','Publicação','Um registro por destino','Editor autorizado','Comparar base, cópia local e destino antes de gravar.','Preservar ambas as versões.'),
    ('06','Releitura','Local e remoto distintos','Conferência','Cada leitura identifica caminho lógico, revisão e conteúdo.','Reparar só a lacuna demonstrada.'),
    ('07','Consulta','Índice e evidências','Solicitante','A pergunta retorna localizador e o que falta demonstrar.','Usar texto. Bloquear derivados quando o acesso mudar.'),
    ('08','Correção','Substituir com histórico','Titular da revisão','Há motivo, versão anterior e contraprova.','Reabrir o conflito e manter histórico.')]
    for i,it in enumerate(items):node(v,*coords[i],*it,'blue' if i<4 else 'jade',223,110)
    for i,l in enumerate(['extrair','citar','validar','aprovar','reler','servir','revisar','nova versão']):
        p,q=coords[i],coords[(i+1)%8]
        edge(v,items[i][0],items[(i+1)%8][0],l,items[i][2],'Texto não autorizado',items[(i+1)%8][3],
             at=((p[0]+q[0])/2,(p[1]+q[1])/2),dash=i==7,key='plum' if i==7 else 'jade')
    band(v,299,225,563,89,'SE A PERMISSÃO MUDAR','amber')
    note(v,580,285,'Invalidar índice, sugestões, cache e exportações derivadas.','amber',530)
    return v

def decisions():
    v=mk('Decisões','Como decidir sem ultrapassar a autorização?',
         'Cada porta responde a uma pergunta diferente. Resolver uma pendência nunca libera as demais por consequência.')
    band(v,15,15,1130,200,'CAMINHO AUTORIZADO','jade')
    band(v,15,323,1130,201,'','amber')
    note(v,580,350,'Pendências e retorno','amber',240)
    parts=[
    ('R1','Pode circular?','Acesso e finalidade','Titular da área','A política permite destino, ator e informação.','Omitir o campo ou pedir escopo.'),
    ('R2','A prova basta?','Edição e condição','Responsável técnico','A evidência atual sustenta a afirmação.','Localizar a menor prova ausente.'),
    ('R3','Pode executar?','Vigência e posse','Coordenador','O escritor está válido e a intenção tem proteção.','Esperar a liberação, sem repetir.'),
    ('R4','Aconteceu?','Efeito e recibo','Destino competente','Exatamente um resultado é compatível e foi relido.','Reconciliar sob autoridade vigente.'),
    ('E1','Reter','Revogar derivados','Titular da área','Revisão e alcance conferidos.','Manter o dado bloqueado.'),
    ('E2','Perguntar','Responder a parte provada','Analista','Evidência específica acrescentada.','Dizer o que ainda é desconhecido.'),
    ('E3','Suspender','Manter a intenção','Controle','Ordem explícita vigente e posse válida.','Persistir o ponto de retorno.'),
    ('E4','Reconciliar','Zero, dois ou divergente','Executor','Resultado único compatível, na revisão certa.','Preservar a incerteza e os limites.')]
    for i,n in enumerate(parts):node(v,145+290*(i%4),125 if i<4 else 434,*n,'jade' if i<4 else 'amber',223,106)
    for i in range(4):
        edge(v,parts[i][0],parts[i+4][0],'falta prova',parts[i][2],'Conteúdo não permitido','Preservar a pendência',
            key='amber',at=(145+i*290,267),dash=True)
        if i<3:edge(v,parts[i][0],parts[i+1][0],'sim',parts[i][2],'Demais detalhes',parts[i+1][3],at=(290+i*290,125))
    return v

def ficha():
    seq=percurso()
    seq['title']='Sequência A17'
    return dict(id='O02',slug='tecnico',kind='Engenharia',title='Como a Oliv’IA decide e se recupera?',
        short='Arquitetura e recuperação',intro='Um pedido, uma intenção de escrita e sete vistas para explicar a decisão.',
        purpose='Localize a autoridade de cada efeito. Abra uma ligação para descobrir que dado circula, como confirmar e de onde retomar.',
        task='Siga A17 do controle à prova. Na vista de implantação, perca a sede e identifique a última confirmação sobrevivente.',
        risk='Atribuir um efeito à intenção registrada, repetir uma tentativa incerta ou restaurar permissões revogadas.',
        finding='Uma cópia das 14h não demonstra o pedido das 14h05. A operação continua suspensa até conferir a fonte e a delegação atuais.',
        action='Retome pelo último efeito confirmado. Na dúvida, preserve a vaga e solicite autorização para conciliar o destino.',
        source='Engenharia · r6 · base 1.2.1',views=[mapa(),applications(),components(),seq,infrastructure(),lifecycle(),decisions()],
        trial=dict(label='Qual cópia sobreviveu?',tip='Às 14h06 a loja perde a sede e a rede. A17 entrou às 14h05.',options=[
        ['Retrato das 14h','A cópia antecede o pedido em cinco minutos. Há seis minutos até a perda. A17 permanece desconhecido.','esperar'],
        ['Intenção externa','O pedido sobreviveu. A cobrança continua incerta. O destino precisa confirmar o efeito sem nova tentativa.','esperar'],
        ['Recibo compatível','A consulta liberada encontrou um efeito único e compatível. Releia o recibo e mantenha a loja suspensa até nova autorização.','avancar']]))
