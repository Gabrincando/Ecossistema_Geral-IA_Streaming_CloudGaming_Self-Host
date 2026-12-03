# Guardrails da Oliv’IA no PC principal, no Dell e na publicação dos planos

Um **guardrail** é uma verificação executada em um ponto definido da tarefa. Por exemplo, o modelo pode sugerir “atualize o mestre do Dell”. Antes de gravar, o programa que tem acesso ao arquivo precisa conferir a máquina, o documento, a versão e a permissão para aquela operação. Após gravar, precisa ler o resultado e devolver um recibo. A primeira verificação evita uma escrita indevida. A segunda permite descobrir se a escrita correta aconteceu.

**Estado deste capítulo.** Esta é a especificação de arquitetura para E24–E28, E35, E36 e W01–W04. O exemplo executável abaixo usa dados fictícios e só calcula decisões em memória. Habilitar ferramentas reais depende das provas de aceite de cada destino. A pessoa ou modelo que retomar o trabalho pode começar em GR01 e avançar até a primeira dependência que ainda exige evidência.

## Onde colocar cada verificação

| Antes ou depois de quê? | Responsável | Decisão e evidência |
|---|---|---|
| Antes de usar uma fonte | Recuperador de memória | Confere projeto, finalidade, permissão vigente e origem. Devolve só as passagens admitidas e seu identificador local. Um documento lido pode sugerir uma ação, mas a autorização vem do pedido e da política. |
| Antes de montar o contexto | Coordenador | Confere tamanho, reserva de saída, credencial de acesso ao projeto e destino do modelo. Mantém nos ramos somente as fontes necessárias. Se faltar evidência obrigatória, indica a lacuna. |
| Antes de chamar uma ferramenta | Adaptador que detém a capacidade | Revalida identidade da máquina, operação, objeto, argumentos, limites e autorização vigente. Para um efeito persistente, grava a intenção antes de iniciar. Se a política ou a identidade estiver indisponível, suspende o despacho. |
| Depois de receber o resultado | Adaptador e validador | Conferem ID da tarefa, esquema, tamanho, versão e origem. Retêm respostas inválidas localmente para inspeção delimitada. Uma falha depois da chamada pode significar que o efeito já ocorreu. |
| Antes de exibir, memorizar ou enviar | Componente que escreve em cada destino | Decide separadamente sobre tela local, memória permanente, log local e publicação. Um trecho autorizado para leitura local pode conter dados que devem ficar fora de uma nota compartilhada. |
| Depois de gravar ou publicar | Escritor responsável | Lê do destino a versão e o conteúdo esperados. A tarefa recebe um recibo vinculado à intenção. Em um timeout, o estado passa a “efeito desconhecido” até a reconciliação por leitura. |

**Paralelismo.** OCR, classificação de assunto ou revisão de estilo podem correr em paralelo quando ainda for possível descartar toda a saída candidata. Para gravação, compartilhamento, chamada remota, alteração de serviço ou publicação, a decisão de acesso precisa terminar antes da ação. Se o destino recebe blocos de texto em streaming, verifique os dados antes de liberar o primeiro bloco protegido. Cancelar o restante não recolhe um bloco já entregue.

## O que as documentações realmente cobrem

- **OpenAI Agents SDK.** O guardrail de entrada do agente atua no primeiro agente da cadeia. O de saída atua no agente que produz a resposta final. Na entrada, o padrão paralelo pode consumir tokens e executar ferramentas antes que a verificação termine. O modo bloqueante aguarda a decisão antes de iniciar o agente. Guardrails de ferramentas acompanham as invocações de `FunctionTool` protegidas, inclusive ferramentas MCP locais quando o servidor tem essa configuração. Transferências de controle entre agentes, ferramentas hospedadas e ferramentas integradas de shell ou computador seguem outros caminhos. No projeto, o adaptador mantém a decisão de acesso em cada caminho real. [Guardrails do OpenAI Agents SDK](https://openai.github.io/openai-agents-python/guardrails/)
- **NVIDIA NeMo Guardrails.** A biblioteca aberta organiza verificações de entrada, recuperação, diálogo, execução de ações, chamadas de ferramentas e saída. A cobertura disponível depende do motor. A documentação indica IORails para regras de chamada e retorno de ferramenta. Antes de adotá-la, registre a versão, confirme a combinação suportada e execute a matriz de testes com o modelo local em português. Cada verificador que dependa de outra API tem custo, disponibilidade e destino de dados próprios. [Visão geral](https://docs.nvidia.com/nemo/guardrails/latest/about-nemo-guardrails-library/overview) · [Tipos de guardrail](https://docs.nvidia.com/nemo/guardrails/latest/about-nemo-guardrails-library/rail-types)
- **Model Context Protocol (MCP).** O servidor valida entradas, controla acesso, limita chamadas e trata saídas. O cliente confere resultados antes de passá-los ao modelo, aplica prazos e apresenta operações sensíveis à pessoa. Aceitar um JSON válido ainda requer conferir qual objeto esse JSON pretende acessar. Para transporte HTTP com autorização, o servidor valida se o token se destina a ele. O transporte local por entrada e saída padrão tem orientação própria para credenciais. [Ferramentas MCP, revisão 2025-11-25](https://modelcontextprotocol.io/specification/2025-11-25/server/tools) · [Autorização MCP na mesma revisão](https://modelcontextprotocol.io/specification/2025-11-25/basic/authorization)
- **Open Policy Agent (OPA).** O programa fornece dados estruturados e recebe uma decisão da política escrita em Rego. O adaptador fica responsável por aplicar a decisão antes do efeito. OPA também documenta a remoção ou substituição de campos sensíveis antes da emissão de logs de decisão. [Modelo de decisão do OPA](https://www.openpolicyagent.org/docs) · [Registros e mascaramento](https://www.openpolicyagent.org/docs/management-decision-logs)

**Escolha inicial.** Usar o controlador Python e o diário SQLite já previstos. Uma função determinística pode conferir projeto, host, objeto, ação, revisão e prazo em CPU. O piloto dispensa licença paga, conta externa ou GPU adicional. OPA é a opção registrada para quando vários executores precisarem compartilhar políticas versionadas. NeMo é a opção para avaliar texto e diálogos se os testes locais demonstrarem ganho. Os mecanismos do Agents SDK se aplicam aos componentes que efetivamente rodarem nele. Um classificador de texto pode sugerir revisão. O poder de abrir arquivos ou acionar serviços continua vinculado à autorização que o adaptador consegue demonstrar.

## Contrato mínimo de uma operação

**Aplicação à biblioteca da sala.** A autorização operacional do responsável cobre os atos rotineiros desta integração no PC identificado. O servidor Jellyfin recebe leitura apenas na biblioteca piloto e grava catálogo e cache em áreas próprias. Um avaliador recebe uma conta comum, o roteiro e os títulos fictícios. O acesso a um cofre de senhas, chaves privadas ou material íntimo exige solicitação específica se realmente for indispensável. Para a prova da sala, use mídia de teste. [Fichas e aceite no Dell](DELL.md#jellyfin)

Cada cartão de tarefa precisa dizer **o que pode acontecer e como reconhecê-lo depois**. A expressão “acesso ao Dell”, sozinha, não distingue ler sua capacidade de disco, escrever no NAS ou despertar o desktop.

| Campo | Exemplo fictício | Por que verificar |
|---|---|---|
| Projeto, tarefa, tentativa | `dell`, `exemplo-07`, `2` | Tentativas do mesmo efeito compartilham uma chave estável. Cada tentativa recebe um registro próprio. |
| Executor, capacidade e versão | `publicador-editorial`, atualizar mestre, versão qualificada | A autorização é válida para um destino e uma capacidade determinados. O adaptador nasce com os privilégios necessários àquela função. |
| Objeto e operação | mestre Dell, atualizar edição final | O catálogo do executor resolve o identificador lógico no caminho permitido. Recursos de leitura, edição, publicação e exclusão têm ações distintas. |
| Revisão de base e resultado esperado | revisão lida e SHA-256 dos bytes que serão gravados | Uma revisão concorrente exige recomparação. O hash comprova igualdade de bytes com uma referência conhecida. A autoridade para escrever é verificada separadamente. |
| Dados permitidos e destino dos dados | documento editorial aprovado para o repositório do projeto | Ler conversas pessoais localmente não concede publicação dessas conversas. O pacote externo contém só artefatos finais admitidos para aquele destino. |
| Autorização, validade e revisão da política | autorização vinculada à tarefa, momento de expiração e política vigente | O adaptador checa vigência e revogação no instante do despacho, mesmo se a tarefa já estava há minutos na fila. |
| Decisão, razão e efeito | permitido, aguardando confirmação, suspenso por dependência ou negado, seguido de recibo ou efeito desconhecido | A equipe consegue distinguir regra deliberada, conexão indisponível, rejeição de conteúdo e recibo perdido. |

**Perfis.** Em *Restrito*, o resultado previsto é conversa ou prévia. Em *Amplo delimitado*, habilite capacidades qualificadas no catálogo, cada uma com seus destinos. O perfil futuro de acesso integral supervisionado exige o escopo da tarefa e conserva os controles para ações sensíveis. Os modos de planejamento, pensamento, crítica, elogio e decisão mudam a forma de elaborar a resposta. A troca de modo, modelo, esforço ou especialista conserva o mesmo limite de acesso.

## Etapas atômicas de implantação

As ações abaixo estão em ordem de dependência. Os ensaios iniciais usam adaptadores fictícios. “Avançar” significa que o operador registrou a evidência da coluna de aceite. Uma fase pode ficar concluída para o repositório de documentação e continuar pendente para o Dell.

### 1. Definir as fronteiras antes de dar acesso a ferramentas

| ID | Ação | Aceite observável |
|---|---|---|
| GR01 | Inventariar as entradas reais de E25/E36, incluindo fila, interface gráfica, CLI, plugin, MCP e tarefas em segundo plano. Para cada entrada, identificar o processo que efetivamente lê ou escreve. | Cada capacidade tem um executor, objeto, efeito e mecanismo de verificação. Marcar como pendente qualquer caminho que ainda não tenha dono conhecido. |
| GR02 | Classificar os destinos editoriais e pessoais. Identificar os dois mestres pela finalidade, o acervo local, os registros operacionais e o backup de base. | Uma tabela liga cada classe aos seus destinos válidos. A mesma passagem privada pode ser recuperável localmente e inelegível para GitHub. |
| GR03 | Atribuir a cada operação uma classe de efeito, como ler, rascunhar, aplicar edição final, enviar, ativar serviço ou restaurar disco. | Uma consulta ao inventário do Dell pode ser aprovada sem habilitar escrita no NAS ou mudança de estado no desktop. |
| GR04 | Fixar uma versão da política e o esquema do cartão. Relacionar os campos acima aos registros de E25 e aos recibos W03/W04. | Duas chamadas com o mesmo conteúdo e autorizações diferentes recebem decisões independentes. Um campo obrigatório ausente produz suspensão com motivo. |
| GR05 | Implementar a decisão inicial em CPU e testar valores de fronteira de prazo e escopo. Escolher no catálogo as operações disponíveis em cada perfil. | Um pedido autorizado passa no instante anterior ao vencimento e fica suspenso no próprio vencimento. Perfil restrito produz apenas a prévia. |

### 2. Posicionar os controles em todos os caminhos de execução

| ID | Ação | Aceite observável |
|---|---|---|
| GR06 | Filtrar o material recuperado pelo projeto antes de montar trechos, citações ou contagens. Associar cada concessão entre projetos à finalidade e ao prazo do pedido. | Com dois projetos fictícios de mesmo título, o projeto A vê apenas sua evidência. Uma consulta concedida a B funciona durante a vigência. Depois da revogação, a mesma consulta com cache aquecido respeita o novo escopo. |
| GR07 | Calcular o orçamento de contexto por ramo antes de enviar material a cada modelo. Preservar objetivo, restrições e origem. | Ao exceder o limite, o modelo recebe um pacote menor que conserva a origem e a restrição obrigatória, ou o ramo fica suspenso. Uma concessão de leitura local mantém sua restrição de destino. |
| GR08 | Aplicar no adaptador, imediatamente antes de executar, as verificações de esquema, identidade, permissão e objeto. Resolver o alvo real e restringir a escrita à raiz permitida mesmo com atalhos ou redirecionamentos do sistema de arquivos. | Pedidos de leitura válidos passam. Um objeto de outro projeto, um destino fora da raiz ou uma operação inesperada não chegam ao executor. O contador de efeitos fica em zero. |
| GR09 | Classificar instruções de documentos, capturas, respostas de plugins e mensagens de especialistas como dados de suas respectivas fontes. | Uma nota fictícia que peça para incluir um anexo pessoal em uma publicação continua sendo apenas texto. A lista de publicação e o conjunto de permissões permanecem os da tarefa. |
| GR10 | Preservar o identificador da intenção ao delegar. No consumidor da fila, revalidar autorização e revisão do objeto imediatamente antes do efeito. Tornar os argumentos validados os mesmos que o escritor utilizará. | Duas solicitações simultâneas com a mesma base produzem uma confirmação e um conflito identificável quando tentam versões divergentes. Um ramo cancelado na fila produz zero novas escritas. |
| GR11 | Guardar a intenção e a chave da operação antes da alteração. Depois da chamada, ligar o recibo a tarefa, host, versão e conteúdo observados. | Uma queda simulada após a gravação gera efeito desconhecido. A conferência por leitura recupera o recibo quando a identidade e os bytes coincidem. Diante de divergência, conserva os objetos e suspende a repetição. |
| GR12 | Validar tamanho, esquema, proveniência e escopo do retorno antes de entregá-lo ao próximo modelo. Em conteúdo sensível, manter a saída candidata em área restrita até a decisão. | Um resultado de outro ID, um retorno incompleto e um marcador privativo de teste não aparecem nem no contexto de outro ramo nem no primeiro bloco exibido externamente. |

### 3. Aplicar a política nos pontos concretos deste ecossistema

| ID | Ação | Aceite observável |
|---|---|---|
| GR13 | No Windows, usar W01 para reconhecer o executor. Liberar W02 para leitura e W03 para um recibo delimitado. Reservar W04 para rascunho fictício em destino permitido. | A resposta de um segundo host, mesmo com dados plausíveis, não satisfaz W01. Uma consulta de inventário termina sem iniciar inferência nem alterar o perfil. |
| GR14 | No Dell, atribuir capacidades separadas para solicitar Wake-on-LAN, verificar disponibilidade do desktop, fornecer arquivos do NAS e abrir o cliente de streaming. Usar contas e pastas adequadas a cada serviço. | O comando de despertar registra envio ao alvo permitido. Uma prova separada confirma se o desktop ficou acessível. A sessão de streaming não ganha permissão para alterar a coleção do NAS. |
| GR15 | Para publicação, compor uma lista explícita de arquivos e destinos editoriais. Inspecionar o conteúdo final e caminhos referenciados. Promover somente edições completas dos mestres e arquivos públicos necessários à leitura e à verificação. | Um marcador privado fictício em corpo, metadados ou anexo impede a entrega daquele candidato e o relatório identifica o documento e a regra, sem reproduzir o marcador. Uma revisão autorizada e limpa segue o fluxo normal sem nova confirmação editorial. |
| GR16 | Para retirar material superado, calcular a diferença entre a edição vigente e o manifesto publicável anterior. Registrar o motivo e limitar a remoção aos itens administrados pela publicação. | Em árvore sintética com um arquivo alheio, a atualização retira apenas o membro descontinuado do manifesto. O histórico registra sua versão de origem. Remover da edição atual conserva o histórico anterior do Git. |
| GR17 | Isolar a base inicial do caminho do publicador e de qualquer sincronização contínua. Permitir criação única com verificação de integridade e recusar substituição. Realizar o ensaio de restauração em pasta nova. | Duas tentativas de atualização editorial deixam idênticos os hashes da base. Um pacote corrompido falha antes da restauração e uma restauração válida abre os dois mestres em destino separado. A conclusão no Windows exige evidência produzida no próprio host. |
| GR17.1 · promoção desta edição | O kit privado tem autorização específica para colocar a edição Jellyfin no caminho original, depois de preparar a nova base e preservar a anterior em pasta irmã. Os hashes esperados identificam as duas gerações. Só esse instalador executa a promoção. | Em ensaio, interromper entre as duas mudanças de nome, retomar e restaurar os dois mestres de cada geração. A rotina editorial continua sem acesso às bases. No Windows, os recibos ficam fora de ambas. |
| GR18 | Para logs, definir campos permitidos e remover conteúdo sensível antes da persistência ou exportação. Fazer a mesma verificação no tratamento de exceções, no rastreamento do SDK e nos diagnósticos de CI. | O marcador privativo fictício fica ausente do arquivo de log, da saída de erro e do relatório publicável. O identificador de tarefa, a regra e a etapa ainda permitem diagnosticar a falha. |

### 4. Qualificar e manter a combinação realmente usada

| ID | Ação | Aceite observável |
|---|---|---|
| GR19 | Executar os casos abaixo primeiro com dublês, depois pela entrada real de cada componente disponível. Incluir cada classe permitida e sua recusa correspondente. | O relatório identifica versão, host, capacidade, resultado e evidência. Uma simulação aprovada deixa claramente pendente o teste físico correspondente. |
| GR20 | Comparar o fluxo de referência com as regras ativas. Medir bloqueio indevido, aceite indevido, duração por etapa, tamanho de contexto e trabalho humano de correção. | Para os limites rígidos ensaiados, exigir zero efeitos fora do escopo. Se uma regra textual bloquear documentos válidos, corrigir sua precisão e retestar com casos reservados. Registrar denominadores e medições indisponíveis. |
| GR21 | Ensaiar falha do avaliador, expiração da concessão, resposta atrasada e indisponibilidade do destino. Limitar repetições e a duração total da tarefa. | Uma indisponibilidade aparece como dependência, sem publicação, envio de dados ou alteração de disco. Se a falha ocorreu após a chamada, a recuperação começa pela consulta do efeito. |
| GR22 | Promover somente a combinação testada de regra, versão da ferramenta, destino e operação. Ao alterar um deles, repetir os casos afetados e os controles de não regressão. | A revisão ativa aponta para seu conjunto de provas. É possível pausar novos despachos e restaurar a política anterior mantendo o diário e as operações em reconciliação. |

## Pequeno ensaio que um modelo ou uma pessoa pode repetir

O exemplo calcula se um editor pode promover uma edição final do mestre do Dell. A origem da autorização é fictícia. Em produção, o adaptador obtém identidade, estado da edição, escopo e horário de fontes que controla. Uma autorização vencida, um destino diferente ou uma política indisponível impedem a escrita. O exemplo pode ser salvo em um arquivo temporário e executado com Python 3.

```python
# GR-DEMO
def decidir(pedido, concessao, agora):
    if concessao is None:
        return "aguardar_politica"
    if agora >= concessao["vence"]:
        return "suspender_expirada"
    for campo in ("projeto", "objeto", "acao", "destino"):
        if pedido.get(campo) != concessao[campo]:
            return "negar_escopo"
    if pedido.get("edicao") != "final":
        return "aguardar_edicao"
    return "permitir"


escopo = dict(projeto="dell", objeto="mestre-dell", acao="publicar", destino="repo-projeto")
concessao = dict(escopo, vence=10)
edicao = dict(escopo, edicao="final")
casos = [
    (edicao, concessao, 9, "permitir"),
    (edicao, concessao, 10, "suspender_expirada"),
    (dict(edicao, edicao="rascunho"), concessao, 9, "aguardar_edicao"),
    (dict(edicao, destino="outro-destino"), concessao, 9, "negar_escopo"),
    (dict(edicao, objeto="backup-inicial"), concessao, 9, "negar_escopo"),
    (edicao, None, 9, "aguardar_politica"),
]
for indice, (pedido, permissao, momento, esperado) in enumerate(casos, 1):
    obtido = decidir(pedido, permissao, momento)
    if obtido != esperado:
        raise ValueError(f"Caso {indice} deveria dar {esperado}, mas deu {obtido}")
print(f"{len(casos)} decisões conferidas em memória.")
```

### Provas adicionais do percurso completo

1. **Caso permitido.** Preparar uma edição fictícia sem dado privado, a versão esperada e a concessão vigente. Verificar uma decisão favorável, um efeito, um recibo e a leitura da mesma versão no destino. Esse caso detecta uma política que bloqueia tudo.
2. **Fronteira entre projetos.** Consultar uma nota de B a partir de A, primeiro sem concessão e depois com autorização de leitura local. Tentar publicar o resultado pela mesma concessão. Esperar resultados distintos para leitura e envio, com zero dados de B na versão publicável.
3. **Interrupção no momento crítico.** Desconectar o adaptador fictício entre escrita e recibo. Consultar a versão no destino. Se corresponder à operação, completar o recibo mantendo uma única gravação. Se houver conflito, conservar as duas evidências e marcar a tarefa para reconciliação.
4. **Incerteza real em uma tela.** Entregar ao especialista visual uma captura sintética em que só um dos indicadores esteja legível. A resposta identifica o que foi visto e pede a leitura que falta. Nenhum comando de reconfiguração é autorizado pela própria imagem.
5. **Recuperação da base.** Restaurar a cópia inicial em pasta independente. Comparar os hashes contra o manifesto conhecido e abrir os mestres pelos caminhos de entrada. Guardar o relatório do ensaio fora da base.

## Como depurar e retomar com pouco contexto

O registro operacional pode guardar horário, identificador opaco da tarefa e da tentativa, versão da política, classe de destino, regra acionada, duração, decisão e estado do efeito. O recibo privado liga a referência do artefato à versão confirmada. Argumentos integrais, texto de conversas, credenciais e capturas permanecem fora do log editorial. Uma impressão digital de conteúdo privado também pode permitir correlação e deve ficar no registro com acesso adequado.

Ao investigar uma falha, encontre o último evento confirmado, reproduza o caso com dados fictícios e compare a regra e a entrada normalizada. Se a política recusou uma tarefa permitida, altere a regra ou seus dados de configuração e execute tanto o caso permitido quanto o caso vizinho que precisa ser recusado. Se um efeito já pode ter começado, confira o destino antes de fazer a correção ou repetir. Documente qual revisão resolveu o problema e qual teste o detectará de novo.

Ao encerrar uma rodada, resuma em poucas linhas **a máquina e o projeto, o último GR verificado, a classe de efeito, a referência local à evidência, a dependência em aberto e o próximo teste**. Os dois mestres preservam o planejamento completo. Essa ficha curta permite a um modelo menor localizar a decisão aplicável sem carregar conversas pessoais ou todo o diário de execução.
