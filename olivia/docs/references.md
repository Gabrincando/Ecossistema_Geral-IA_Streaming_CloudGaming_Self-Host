# Referências e origem das decisões

[Guia](navigation.md) · [Critérios de evidência](cadernos/h2.md) · [Cobertura observada](../verificacao/cobertura.md)

A revisão de planejamento r6, o inventário de 25 de dezembro de 2026, a Base portátil de IA 1.2.1, os pareceres de arquitetura e organização e os dados históricos do Atlas orientaram a entrega. Os cadernos preservam o conteúdo de engenharia em formato local. As referências externas abaixo continuam sujeitas a versão e disponibilidade. Nenhuma é carregada pelo simulador.

## Da referência ao projeto

O [exemplo do Microsoft Foundry](https://learn.microsoft.com/pt-br/azure/architecture/ai-ml/architecture/baseline-microsoft-foundry-chat) é da família do desenho de referência. O original recebido identifica Foundry IQ. Há variação de nomes no texto consultado no planejamento. Os pontos abaixo servem para comparar responsabilidades. A arquitetura local independe da contratação desses produtos.

| Passo | Referência visual | Pergunta de projeto |
|---|---|---|
| 1 | Pessoa, Application Gateway com WAF e aplicativo. | De onde entra a solicitação? O uso é apenas local ou existe uma entrada exposta? Onde se autentica o titular? |
| 2 | O aplicativo invoca o agente por um ponto privado com identidade gerenciada. | Quem tem permissão para solicitar a ação? Como a identidade se reduz ao escopo do projeto? |
| 3 | Agente com modelo e ferramentas disponíveis. | Uma regra basta? Se for necessário julgamento, qual ferramenta o modelo pode solicitar e quem autoriza o efeito? |
| 4 | Recuperação pela rede privada. | Que coleção e revisão são consultáveis? Qual o localizador da evidência? Como uma revogação alcança índice e cache? |
| 5 | Saída externa sob política de rede. | Qual dado pode deixar o ambiente, por qual canal e para qual destino? Quem também observa arquivos gravados no disco? |
| 6 | Modelo recebe contexto relevante. | O que foi incluído, descartado ou contradito? Há uma rota de leitura sem modelo adequado? |
| 7 | Persistência de conversa, resposta e chamadas antes da devolução. | Que registros mínimos permitem explicar e reconciliar a ação? Qual retenção é permitida para cada classe? |

O guia do Google Cloud em A02 orienta a escolha do padrão. A proposta começa com um procedimento verificável. Um especialista adicional se justifica quando recebe trabalho separável e demonstra ganho nos mesmos casos.

## Três recomendações em contexto

| Tema | Decisão para o projeto | Como avaliar |
|---|---|---|
| Busca, memória e cache | Comparar identificador, busca lexical e combinação semântica por domínio. Controlar acesso antes de pesquisar. Separar validade, descarte por uso e reaproveitamento de prefixo. | Medir presença do trecho certo, negação, perda de fonte, revogação e custo. [Busca híbrida](https://learn.microsoft.com/pt-br/azure/search/hybrid-search-overview) |
| Operação | Identidade, limite, rota permitida e prova do efeito acompanham cada ação. Rota alternativa observa o mesmo limite. | Um serviço sem identidade de intenção ou sem consulta independente exige conciliação conservadora. [Repetições seguras](https://aws.amazon.com/builders-library/making-retries-safe-with-idempotent-APIs/) |
| Fronteiras | Manter o contrato de decisão separado do serviço que armazena, busca ou executa. | Uma substituição que perde versão, permissão ou recibo reprova a migração. [Exemplo de intercâmbio](../laboratorio/retomada.json) |

A edição testa regras e dados sintéticos. Não mede um sistema de recuperação por vetores em produção. A comparação completa e os limites de cada afirmação ficam em BPI-002, BPI-003 e BPI-019.

## Pesquisa para revisão

Os apontamentos de pesquisa vêm da base e dos pareceres. Use a versão indicada ao rever uma afirmação. As métricas publicadas por outros projetos não foram atribuídas à Oliv’IA.

- **Suficiência da evidência.** [Sufficient Context](https://arxiv.org/abs/2411.06037) e [Gao e colaboradores sobre textos com citações](https://aclanthology.org/2023.emnlp-main.398/) orientam perguntas distintas. O trecho sustenta a conclusão? A afirmação aponta para a passagem certa?
- **Autocorreção.** [Huang e colaboradores, v2](https://arxiv.org/abs/2310.01798v2) e [Kamoi e colaboradores](https://aclanthology.org/2024.tacl-1.78/) motivam a separação de hipótese, retorno e verificação externa. [Reflexion](https://proceedings.neurips.cc/paper/2023/hash/1b44b878bb782e6954cd888628510e90-Abstract-Conference.html) e [Self-Refine](https://proceedings.neurips.cc/paper_files/paper/2023/hash/91edff07232fb1b55a505a9e9f6c0ff3-Abstract-Conference.html) são leituras para comparar mecanismos de revisão.
- **Agentes.** Manter [Kim e colaboradores, v1](https://arxiv.org/abs/2512.08296v1), a [v3](https://arxiv.org/abs/2512.08296v3) e a [síntese do Google Research](https://research.google/blog/towards-a-science-of-scaling-agent-systems-when-and-why-agent-systems-work/) como registros distintos. Preservar as diferenças de amostras e condições.
- **Operação duradoura.** [Site Reliability Workbook](https://sre.google/workbook/table-of-contents/), [continuidade de agentes](https://www.anthropic.com/engineering/effective-harnesses-for-long-running-agents) e [avaliação de agentes](https://www.anthropic.com/research/demystifying-evals-for-ai-agents) orientam o registro de progresso, falhas e estado final.
- **Livros.** Para decisões entre módulos, consultar [As partes difíceis](https://altabooks.com.br/produto/arquitetura-de-software-as-partes-dificeis/), [Fundamentos da arquitetura de software](https://novatec.com.br/livros/fundamentos-arquitetura-software-2ed/) e [Arquitetura limpa](https://altabooks.com.br/produto/arquitetura-limpa/). Para dados e busca, ver [Kleppmann e Riccomini](https://novatec.com.br/livros/projetando-aplicacoes-com-uso-intensivo-de-dados-2ed/), [Introduction to Information Retrieval](https://nlp.stanford.edu/IR-book/) e [Speech and Language Processing](https://web.stanford.edu/~jurafsky/slp3/). Para sistemas de aprendizagem, consultar [Machine Learning Systems I](https://mlsysbook.ai/vol1/) e [II](https://mlsysbook.ai/vol2/). O catálogo e os critérios de seleção de edição ficam em BPI-008, BPI-009 e BPI-012.

## Trilha de descoberta

Recorte da nota BPI-001. Os tempos apontam para trechos catalogados na pesquisa anterior, inclusive os complementos. Vídeos, roteiros e discussões servem para formular hipóteses. Uma tradução ou uma segunda menção não conta como nova comprovação.

| Entrada | Aplicação nesta edição |
|---|---|
| V03 · [Por que o Vibe Coding comum falha, 5min41s](https://www.youtube.com/watch?v=51Ywx_rT9Tc&t=341s) | Separar experimento e entrega. Ver F10. |
| V04 · [O que significa ser um programador em 2026, 2min49s](https://www.youtube.com/watch?v=qoSkJBzQ3KI&t=169s) | Definir meta e prazo separados. Ver T14. |
| V07 · [5 apostas para ser um programador do futuro, 2min30s](https://www.youtube.com/watch?v=3uuh8TGgzwU&t=150s) | Relacionar o experimento à decisão de negócio. |
| V08 · [Livros vs IA, 8min33s–9min25s](https://www.youtube.com/watch?v=j6TTJcZ0B3Y&t=513s) | Aplicar a leitura a uma situação diferente. |
| V09 · [O que as empresas estão cobrando nas entrevistas, 0min59s](https://www.youtube.com/watch?v=b_yP7fhGwK8&t=59s) | Distinguir alternância de tarefas e disputa simultânea. Ver T06. |
| V10 · [C++ e controle de câmera, 3min05s–3min38s](https://www.youtube.com/watch?v=-LQjFtWxRUg&t=185s) | Delimitar as instruções por projeto. Ver T07. |
| G01 · [Splunk, artigo original sobre frameworks](https://www.splunk.com/en_us/blog/learn/ai-frameworks.html) | Terminologia geral. Insuficiente para escolher o cache. |
| G02 · [Arquitetura de software na era da IA, 12min32s](https://www.youtube.com/watch?v=kB4_HrTuXfs&t=752s) | Confirmar termos ambíguos das legendas em fontes primárias. |
| G03 = A03 · [Discussão sobre infraestrutura de IA](https://www.reddit.com/r/learnmachinelearning/comments/1tzhc8a/where_do_i_even_start_learning_ai/) | Descoberta de perguntas sobre infraestrutura. |
| G04 = V02 · [Como preparar sua arquitetura para agentes, 8min10s](https://www.youtube.com/watch?v=aKfcsuVTjoI&t=490s) | Separar execução, avaliação e memória. |
| G05 = V01 · [Arquitetura na era da IA](https://www.youtube.com/watch?v=Qmg0Icj80RQ) | Trocar o SDK sem reescrever regras de negócio. |
| A01 · [Microsoft, introdução ao design de IA](https://learn.microsoft.com/pt-br/azure/architecture/ai-ml/ai-get-started) | Localizar sete pontos de decisão na referência. |
| A02 · [Google Cloud, escolha de padrões para IA agêntica](https://docs.cloud.google.com/architecture/choose-design-pattern-agentic-ai-system?hl=pt-br) | Comparar procedimento, agente e equipe segundo risco e dependência. |
| A04 · [Software Architect Roadmap](https://roadmap.sh/software-architect) | Encontrar lacunas de formação. |
| A05 · [CloudWay Digital, roteiro de engenharia a arquitetura](https://levelup.gitconnected.com/from-software-developer-to-software-architect-roadmap-to-success-695951521d9b) | Escolher uma sequência de estudo e aplicar a uma falha. |
| A06 · [Javin Paul e Paul Iusztin, roteiro de engenharia de IA](https://javarevisited.substack.com/p/the-complete-ai-and-llm-engineering) | Descoberta bibliográfica. Apenas a parte acessível foi considerada. |
| A07 · [Compilação da comunidade de arquitetura](https://www.reddit.com/r/softwarearchitecture/comments/16usw23/megathread_software_architecture_books_resources/) | Confirmar obra e edição com a editora. |
| V05 · [O mínimo sobre arquitetura de software, 6min04s](https://www.youtube.com/watch?v=jIfc-mNj-6M&t=364s) | Trocar o conector sem perder a política de acesso. |
| V06 · [Arquitetura orientada a eventos, 15min13s](https://www.youtube.com/watch?v=8xFBQc1A4B8&t=913s) | Simular a mesma mensagem duas vezes e uma falha depois de gravar. |

## Localização da base técnica

Estas são chaves bibliográficas da cópia 1.2.1. Os doze primeiros dígitos do SHA-256 servem para localizar a revisão. Para verificar integridade, comparar o hash integral na origem. O pacote não duplica o acervo, as credenciais, os originais das mídias ou o estado operacional da base.

| Chave | Nota | Nome na base | Identificador curto |
|---|---|---|---|
| BPI-000 | Base portátil de IA | `00-inicio.md` | `fb2e8a4c95eb` |
| BPI-001 | O que as fontes indicadas sustentam | `01-fontes-do-pedido.md` | `ee68c44e1b5a` |
| BPI-002 | Checagem das recomendações atribuídas ao Google | `02-evidencias.md` | `ba720c0ca203` |
| BPI-003 | Como encontrar a prova certa | `03-busca.md` | `7e62b5b16eb3` |
| BPI-004 | Antes de responder, o que me faria mudar de conclusão? | `04-verificacao.md` | `07bb0269626b` |
| BPI-005 | Trabalho por prazo ou até a meta | `05-operacao.md` | `7c2d88a5091d` |
| BPI-006 | Uma entrada curta para cada projeto | `06-projetos.md` | `1185c47aef03` |
| BPI-007 | Retomar em outra máquina ou com outro agente | `07-portabilidade.md` | `60ef47eb2994` |
| BPI-008 | Biblioteca técnica por problema | `08-livros.md` | `9bdae861bc0e` |
| BPI-009 | Selecionar a edição e controlar o recebimento | `09-aquisicao.md` | `ebc07cf0662f` |
| BPI-010 | Requisitos para desenhar o sistema do zero | `10-diagrama.md` | `9660865a87cd` |
| BPI-011 | O que mudou quando trocamos a busca | `11-ensaio.md` | `3834ba2c153b` |
| BPI-012 | Leituras técnicas para tomar decisões | `12-colecao.md` | `5324014739c7` |
| BPI-013 | Perguntas e gabaritos do ensaio | `13-casos.md` | `c76b2f18e1e7` |
| BPI-014 | Como reconstruir e conferir o ensaio | `14-reproduzir.md` | `cc427ca932cb` |
| BPI-015 | Onde o primeiro ensaio falha | `15-contraprova.md` | `f67fcd7c70b5` |
| BPI-016 | O texto muda a resposta? O efeito acontece duas vezes? | `16-refutacao.md` | `b115a8b9ca12` |
| BPI-017 | Decisões e pareceres com histórico | `17-revisoes.md` | `f90221a9d560` |
| BPI-018 | Quando dois agentes veem o mesmo recibo ausente | `18-concorrencia.md` | `cb5f97f0bd26` |
| BPI-019 | Como o índice se saiu com perguntas de outros autores | `19-novas-perguntas.md` | `ae903d3265b4` |
| BPI-020 | Procurar nas 21 notas sem rede | `20-consulta.md` | `31c6b070f818` |

A decisão documental está em BPI-017/D04. O ensaio A5/T02 e uma pergunta rotulada BPI-019/T02 têm escopos diferentes. [Referências editoriais e modelos utilizados](../templates/README.md)
