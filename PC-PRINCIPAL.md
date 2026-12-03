# PC principal · mestre da Oliv’IA, da inferência local, dos jogos e do streaming

O computador Windows executa o assistente, os modelos de maior porte, os jogos e a captura de imagem e som. O **Dell** tem um projeto próprio para NAS, serviços domésticos, despertar do desktop, segunda tela e recepção do streaming. Uma tarefa pode atravessar as duas máquinas. Cada medida, autorização e resultado pertence à máquina em que foi obtido. [Mestre do outro computador](DELL.md)

## Retomar em uma tela

| Campo | Informação de trabalho |
|---|---|
| Objetivo da primeira entrega | Abrir a Oliv’IA pelo painel, conversar em português, consultar uma fonte permitida, criar um rascunho, recuperá-lo depois de uma interrupção e liberar a GPU para jogar. |
| O que já foi observado | O histórico do Windows documenta conversa, criação delimitada de Markdown/HTML, seleção de Qwen, biblioteca e bandeja. O responsável confirmou imagem, som e toque no iPhone em Wi-Fi e em dados móveis. |
| O que está em planejamento | O executor Windows autenticado sob demanda, a qualificação atual dos modelos, a fila durável, os novos guardrails e a integração com os serviços do Dell ainda exigem prova no respectivo destino. |
| Próxima ação física | **W01**. Quando solicitado o trabalho no PC, enviar pelo transporte autorizado um pedido de identificação com novo ID. Exigir o mesmo ID, identidade verificável do destino e versão do executor. |
| Quando parar | Host divergente, autorização ausente, resposta sem vínculo com a solicitação ou escrita anterior sem efeito conhecido. Conservar a evidência e reconciliar por leitura antes de repetir. |
| Onde achar a mudança mais recente | O registro da edição acompanha os dois mestres. Conferir o commit ou a revisão de origem e abrir somente a seção da próxima ficha. [Registro](REGISTRO.md) |

**Atalhos por assunto.** [Estado conhecido](#evidencia) · [Montagem e ordem](#implantacao) · [Orquestração](#orquestracao) · [Modos e modelos](#catalogo) · [Contexto](#contexto) · [Integrações e guardrails](#fronteiras) · [Jogos e streaming](#streaming) · [Aceite e reconstrução](#aceite)

<a id="evidencia"></a>

## Estado conhecido e limites das evidências

| Componente | Último resultado documentado | O que mede a próxima verificação |
|---|---|---|
| Hardware do desktop | Windows, Intel Core i5-9600K de seis núcleos, cerca de 32 GiB de RAM e RTX 4060 Ti com 8 GiB de VRAM. | Quantidade disponível **agora** em repouso, com captura ativa e com o jogo aberto. Registrar o volume físico onde os arquivos realmente vão caber. |
| Inferência | Bionic/LM Studio com backend CUDA e Qwen3.5-4B e 9B em GGUF Q4_K_M. Houve geração nos modelos e teste de troca pelo painel. | Versão em execução, arquivo realmente carregado, tamanho, hash, perfil e capacidade de carregar e descarregar pelo caminho normal. |
| Qualidade | Houve erro de formato no 4B, erro de formatação de moeda e um ensaio em que instrução encontrada dentro de um documento influenciou a resposta. | Usar saídas conhecidas, recalcular números e tratar material recuperado como conteúdo a analisar. Preservar exemplos que reprovem. |
| Acervo e contexto | O histórico relata recuperação de conversa e localização de marcadores pelo 9B em 55.155 tokens, em janela configurada de 65.536. O perfil cotidiano registrado tinha 16.384 e uma geração por vez. | Repetir na rota atual com duas fontes, contexto no limite e uma resposta que possa ser conferida. Localizar um marcador é uma tarefa diferente de resumir fielmente todo o texto. |
| Controle e encerramento | O painel e a bandeja chegaram a iniciar e encerrar processos próprios. Um reinício inesperado de causa inconclusiva ocorreu em ensaio anterior. | Registrar quem criou o processo, impedir repetição automática após falha de carga e conferir liberação de memória ao final. |
| Testes na nuvem | A edição precedente passou por verificações locais de contexto, busca lexical, rotas e contabilidade de tentativas. A primeira solicitação de comparação econômica ao serviço Codex recebeu HTTP 401 antes da resposta. | Para obter um custo real por tarefa aceita, concluir uma rodada autenticada. Os dados atuais de memória, energia, rede e latência dependem das máquinas. |

### Como o projeto chegou a este desenho

| Marco | Decisão ou resultado que ainda afeta a arquitetura |
|---|---|
| Outubro de 2026 · T01–T18 | Windows como host, Kodi como entrada da sala e Dell como futuro cliente. O inventário e os primeiros ensaios locais estabeleceram o custo da carga e revelaram limites de contexto e formato. Permanecem como referência para retestar a combinação atual. |
| Outubro/novembro de 2026 · T19–T35 | Hermes, rascunho e ferramenta de pesquisa foram ensaiados. Uma diferença de um byte em uma escrita, um processo já aberto e uma reinicialização imprevista motivaram conferência de bytes, vínculo dos processos à sessão e recuperação explícita. |
| Novembro de 2026 · T36–T47 | Sunshine e Moonlight passaram pelo teste no iPhone. O painel ganhou percurso de biblioteca e troca 4B → 9B. Obsidian e consulta ao contexto entraram no escopo. P13 ficou para depois da qualificação dos perfis existentes. |
| Novembro de 2026 · T48–T54 | A revisão consolidada separou capacidades dos modelos, definiu coordenação automática e registrou uma trilha própria para MTP. O anexo do plano e a última revisão histórica foram reconciliados como a mesma origem técnica. |
| Dezembro de 2026 · migração e edições | Este chat tornou-se o ponto de coordenação. O plano fixou executor Windows sob demanda, importação local organizada por projeto, consulta entre projetos sob requisição, ensaios de contexto e rota econômica no Codex. A frente do Dell ganhou mestre próprio. A edição editorial e o backup inicial isolado têm ciclos de vida distintos. |

Os códigos T são referências editoriais privadas que permitem ao responsável revisitar um relato, corrigir uma data ou consultar uma divergência. O pacote histórico catalogou 54 turnos, seis planos, 34 blocos auxiliares e uma bibliografia. Alguns anexos, imagens e saídas originais não estavam recuperáveis. No índice privado de cobertura, distinguir por item **incorporado**, **duplicado com origem preservada**, **substituído**, **restrito** e **indisponível**. Para tratar uma lacuna, dizer qual conclusão ficou pendente e que observação poderia confirmá-la.

## Componentes, responsabilidades e destinos

Quando alguém pede “compare duas notas e salve um resumo”, o painel recebe o pedido. O controlador determina o projeto e a permissão, localiza as notas elegíveis, reserva espaço para a resposta e escolhe uma rota qualificada. A ferramenta de escrita recebe uma proposta de arquivo, cria o rascunho e devolve um recibo. A interface mostra a resposta e o arquivo verificado. Uma resposta dizendo “salvei” sozinha deixa a etapa pendente.

| Peça | Escolha inicial | Motivo, alternativa e troca controlada |
|---|---|---|
| Interface e sessão | Python/Tkinter no Windows, controlador e Hermes/AIAgent | Reaproveitar o caminho que já abriu e encerrou a sessão. A interface recebe eventos sem bloquear a janela. Uma tela web pode ser adicionada para o Dell após provar a mesma identidade, os mesmos estados e a mesma revogação. |
| Modelos e motor | Bionic/LM Studio com CUDA para a referência, llama.cpp com CUDA como alternativa aberta | Reconferir instalação conhecida. Testar llama.cpp isoladamente quando faltar suporte ou quando o ganho de independência justificar a troca. vLLM em Linux/WSL2 permanece opção se houver necessidade medida. |
| Registro durável | SQLite no disco local, transações curtas, um escritor para estado e eventos | Python com asyncio coordena a fila. Transferir CPU intensiva para processo supervisionado. Um motor de grafos ou fila distribuída passa a fazer sentido se houver vários executores com filas e falhas distintas. |
| Documentos e pesquisa | Markdown UTF-8, JSON versionado, SQLite FTS5. Obsidian para navegação e edição | O texto abre em editor comum. O índice pode ser reconstruído de originais com origem. Busca semântica e reordenação entram após medir uma dificuldade da busca textual. |
| Rede e transmissão | Sunshine no host, Moonlight nos clientes, Tailscale como transporte privado historicamente usado | Preferir ferramentas abertas e sem cota indispensável. Se a camada de controle gerenciada limitar a operação, comparar WireGuard e headscale em piloto isolado, incluindo revogação de cliente e recuperação de acesso. |
| Serviços e armazenamento no Dell | Emissor WoL, NAS, painel e serviços leves conforme inventário e testes | O PC principal continua apto a iniciar uma sessão local durante a manutenção do Dell. Na ausência do NAS, explicitar quais arquivos estão indisponíveis e quais tarefas aguardam retorno. |

O motor proprietário e o sincronizador previamente adotado têm custo de substituição e dependências específicas. Cadastrar licença, limites, versão recuperável, dependências de conta e alternativa aberta para cada componente. Privilegiar funcionamento local quando a Internet ou uma franquia externa estiver indisponível. [llama.cpp](https://github.com/ggml-org/llama.cpp) · [SQLite FTS5](https://www.sqlite.org/fts5.html) · [WireGuard](https://www.wireguard.com/)

<a id="implantacao"></a>

## Ordem de implantação e evidência para avançar

**Como usar os códigos.** W identifica passos do executor Windows. E identifica os marcos funcionais do ecossistema. Mantenha o código original quando uma ficha virar várias subtarefas. Na ficha de cada uma escreva objetivo, máquina, dependência, ação permitida, evidência esperada, parada, reversão e próxima referência. Um operador pode agrupar leituras do mesmo host em uma consulta e ainda registrar cada resultado separadamente.

| Ordem | Etapas preservadas | Critério que libera a próxima dependência |
|---|---|---|
| 1 | E01–E02, E23 e W01–W02 · edição, identidade e inventário | As versões reais, instaladas, documentadas e ausentes aparecem com sua origem. É possível conferir se há uma operação anterior sem recibo. |
| 2 | E03–E08 e E24 · recuperação, motor, Hermes e catálogo | Uma amostra restaurada abre corretamente. Um modelo responde pelo painel e encerra. O catálogo identifica a combinação e seus limites. |
| 3 | E25 mínimo, E36 inicial, W03–W04 · intenção, ferramenta e recibo | Um pedido sintético é ligado à máquina correta. A perda da resposta depois da escrita preserva um único rascunho. |
| 4 | E25–E28, E09–E12, E35 inicial, E36 · tarefas, pesquisa, memória e painel | Uma comparação cita duas fontes, encontra o artefato e permite recusar o envio ou a gravação externa. A rota manual continua disponível. |
| 5 | E38 e trilhas E13–E20, E29–E34 · aceleração, especialidades e sala | Cada capacidade recebe aceite próprio, com carga, qualidade, duração e retorno à referência. Uma trilha que passar prossegue enquanto outra aguarda seu equipamento. |
| 6 | E21 · primeira versão funcional | Uma pessoa realiza a sessão completa descrita no fim deste mestre e consegue recuperar uma interrupção. |
| 7 | E37, E35 final, E22 · personalização, acabamento e extensões | Uma preferência é convertida em caso de teste, demonstrada, corrigível e reversível. A documentação de reconstrução é conferida por um segundo leitor. |
| 8 | E39 · reprodução completa e ensaio único de apresentação | Um leitor parte de ambiente limpo pelo README, executa o percurso escolhido e demonstra uma retomada. A única prévia local do ReadMe usa amostra descartável. |

### W01–W04 e E23 · ligar o planejamento ao host

1. **W01.1** No registro privado, identificar o canal já autorizado, o destinatário esperado e uma forma confiável de reconhecer o executor. Indicar quem pode iniciar e encerrar a sessão sob demanda.
2. **W01.2** Enviar uma consulta de identidade com um ID novo. Guardar a resposta com esse ID, identidade do PC e versão do executor. Uma resposta de outra instalação ou uma mensagem de login não libera o inventário.
3. **W02.1** Ler versão do Windows, CPU, GPU, RAM, capacidade disponível e drivers. Registrar unidade, horário e carga. Comparar apenas com medições do mesmo host.
4. **W02.2** Localizar pontos de entrada do painel, Hermes, motor, pesos, catálogo, documentação, serviço de streaming e processos já ativos. Separar código importado, dados ativos e cópias históricas pelos consumidores reais dos arquivos.
5. **E23.1** Comparar inventário e edição dos mestres. Para cada divergência, registrar a hipótese e a leitura que pode resolvê-la. Preservar o estado atual antes de reorganizar pastas ou atalhos.
6. **W03** Pedir pelo transporte uma consulta sintética delimitada no tempo. Aceitar somente retorno do host da sessão com pedido, resultado e encerramento correspondentes. Uma tarefa expirada continua consultável por ID.
7. **W04** Em pasta de ensaio autorizada, criar um rascunho com chave de efeito estável. Simular perda do recibo. Reabrir a tarefa, comparar versão e bytes no destino e recompor o recibo. Se houver divergência, manter o estado indeterminado e conservar os arquivos para diagnóstico.

### E03–E08 · provar que a referência é recuperável

1. Liste os arquivos que uma manutenção pode alterar. Verifique dependências, atalhos, vínculos entre arquivos, espaço livre e alcance da sincronização. O mesmo arquivo com dois nomes por hard link compartilha os bytes.
2. Faça cópia do lote afetado em destino aprovado. Restaure um arquivo de teste em pasta separada. Compare SHA-256 e abra a cópia pelo aplicativo correspondente. Para SQLite ativo, gere cópia consistente por mecanismo de backup e confirme leitura das tabelas.
3. Calcule o espaço do lote somando pesos, componentes auxiliares, temporários, capacidade de retorno e margem de trabalho. A estimativa histórica para dois pilotos 4B e um 9B era de aproximadamente 10,57 GiB só de pesos. Recalcule no volume de destino a cada lote.
4. Inicie um perfil de teste com dados fictícios. Carregue o 4B convencional, peça uma tarefa conhecida em português, confira formato e conteúdo. Feche pelo painel, confirme término do processo próprio e memória liberada. Repita com o 9B.
5. Experimente uma entrada além do limite e uma solicitação cancelada. O usuário deve ver o motivo, uma ação possível e quais recursos continuam ativos. Preserve processos que já estavam em execução antes do teste.
6. Rode primeiro com trabalho de mesa habitual e depois com streaming ativo. Registre tempo de carga fria e quente, primeiro token, tempo total, pico de RAM/VRAM e quadros perdidos no cliente. A pessoa pode priorizar a sessão de jogo e retomar a tarefa da IA depois.

<a id="orquestracao"></a>

## E25–E27 · selecionar, distribuir e recuperar trabalho

1. **E25.1 · Pedido.** Crie ID estável, projeto, finalidade, prazo, teste de aceite, perfil de permissão e limite total de trabalho. A consulta repetida ao mesmo ID precisa retornar o estado vigente.
2. **E25.2 · Plano.** Divida somente o necessário. Por exemplo, ler um PDF e localizar uma nota são ramos independentes. Calcular uma diferença depende de ambas as leituras. A gravação depende do cálculo conferido. Conservar dependências e versão do plano em uma transação.
3. **E25.3 · Estado.** Registrar cada mudança com número crescente e referência à mesma tarefa. O painel deve diferenciar aguardando recurso, executando, validando, concluída, falhou, cancelada e efeito desconhecido. Reabrir o painel e reproduzir os eventos desde o último número visto.
4. **E26.1 · Elegibilidade.** Preferir cálculo, busca exata e comparação de bytes por ferramenta. Para inferência, exigir combinação aprovada para a função, modalidade, idioma, janela, destino, permissões e recursos disponíveis. Registrar por que a rota escolhida atende ao pedido.
5. **E26.2 · Escolha humana.** Na seleção manual conservar o modelo fixado. Na assistida mostrar o candidato. Na automática usar somente rotas qualificadas. Se um modelo manual for incompatível, explicar qual requisito impede a execução e apresentar uma alternativa.
6. **E26.3 · Integração.** O controlador existente continua responsável pela sessão. Adaptadores recebem entrada recortada e retornam resultado, origem, versão e estado. Validar o formato e as referências antes de entregar o retorno a outro ramo.
7. **E27.1 · Limites de partida.** Um coordenador, até dois especialistas por tarefa, um nível de delegação, uma operação pesada de GPU por vez e até duas operações leves de entrada/saída independentes. O coordenador libera a vaga de inferência enquanto aguarda um filho na mesma placa.
8. **E27.2 · Cancelar.** Interromper admissão de novos nós, guardar resultados já válidos e reconciliar escritas em curso. Confirmar descarga de pesos e fim dos processos próprios. Fazer o painel mostrar recursos deixados ativos por outro aplicativo.
9. **E27.3 · Piloto.** Comparar execução sequencial e sobreposta com o mesmo pedido. Demonstrar sobreposição por tempos observados no executor. Medir duração total, espera, qualidade, interrupção e impacto no streaming. Uma segunda inferência pesada precisa de perfil de teste próprio, com memória dos dois contextos e margem disponível.

**Exemplo de falha com efeito.** O Windows informa que recebeu o pedido de gravar uma nota e o Dell perde a conexão. Na volta, consultar a mesma tarefa. Se o destino contiver o resultado esperado e a identidade da operação puder ser demonstrada, emitir o recibo recuperado. Se a leitura comprovar ausência e a operação suportar repetição, reutilizar a mesma chave. Com versão divergente ou acesso insuficiente, preservar as duas evidências. Esta regra vale também para conectores e alterações de estado externas.

<a id="catalogo"></a>

## E24, E29–E34 e E38 · catálogo, especialidades e escolha de esforço

O catálogo descreve **capacidades aprovadas para tarefas específicas**. Cada entrada leva modelo ou ferramenta, revisão, licença do código e dos pesos, hash do artefato, motor, modalidade, limite, dispositivo, carga medida, saída esperada e caminho de reversão. Estados de trabalho incluem pesquisado, disponível, em teste, aprovado para a função e suspenso. Uma troca de pesos, motor, quantização ou contexto exige conferir os resultados afetados.

| Necessidade | Referência inicial e alternativas registradas | Como qualificar |
|---|---|---|
| Conversa, classificação e síntese | Qwen3.5-4B e 9B convencionais como referências. Darrellbest Qwen3.5-4B Heretic para o primeiro piloto. Candidatos 9B incluem Bowmanslayer, Huihui, DavidAU Defiant Fable e Nikusui. | Manter respostas antes/depois com duas instruções em português, tabela com campos obrigatórios e resumo com citação. Avaliar erros e recusas indevidas em solicitações legítimas. |
| Raciocínio e decisão | Alunos destilados DeepSeek-V4-Pro-Qwen3.5-4B, depois 9B. Granite e outras famílias podem entrar em ensaio com a mesma ficha. | Pedir premissas, cálculo, conclusão e condição que a mudaria. Recalcular externamente e conferir restrições omitidas. |
| Busca e leitura de documentos | FTS5 e extração de texto digital. Comparar pdfplumber para tabelas e PaddleOCR para página digitalizada. Qwen3-Embedding-0.6B e Qwen3-Reranker-0.6B são opcionais. | Recuperar a passagem correta, página, unidade e versão. Medir recuperação e latência antes de acrescentar um serviço. |
| Visão, audição e fala | Adaptador visual compatível, faster-whisper em CPU para transcrição, Piper ou Kokoro para voz em português. | Usar imagem e áudio consentidos com conteúdo previamente conhecido. Conferir detalhes, nomes, números, cancelamento e encerramento. |
| Imagem e ampliação | FLUX.2 Klein 4B e Real-ESRGAN como candidatos. | Gerar prévia pequena e comparar elementos, dimensões, artefatos, uso de memória e licença. Conservar original e resultado separados. |
| Código e dados | Modelo local de texto em área de ensaio, testes, parser ou cálculo determinístico. | Conferir códigos de saída e comportamento com entrada conhecida. Para gráficos, reproduzir números, unidades e rótulos. |
| Música, 3D e vídeo | ACE-Step para WAV, TripoSR com Blender para malha, Wan ou FramePack para prévia curta. | Abrir o produto no aplicativo de destino, verificar duração ou geometria, registrar qualidade, limites, tempo e recursos liberados. |

**Cinco modos para todos os modelos elegíveis.** O modo muda o formato esperado. O controlador conserva o mesmo âmbito de acesso e de ferramentas. Em modelos pequenos, uma ficha e um exemplo curto bastam para iniciar o ensaio de cada modo.

| Modo | Contrato de resposta a conferir |
|---|---|
| Planejamento | Decompor objetivo em etapas executáveis, dependências, critérios de aceite, parada e reversão. |
| Pensamento | Expor fatos, premissas, cálculos reproduzíveis, hipóteses e incertezas em uma justificativa que o leitor consiga verificar. |
| Crítica | Mostrar o problema exato, a evidência, o impacto e o teste ou correção sugerida. |
| Elogio | Apontar um aspecto bem executado, o exemplo observado e o objetivo que ele atendeu. |
| Decisão | Comparar alternativas nos critérios declarados, identificar o peso de cada evidência e explicitar quando a recomendação mudaria. |

### E38 · ensaio de previsão de múltiplos tokens

MTP (*multi-token prediction*) depende da combinação entre pesos auxiliares, motor e configuração. Os GGUF convencionais examinados na referência histórica não continham os tensores esperados. A presença de uma opção no programa apenas justifica um ensaio. [Documentação do LM Studio](https://lmstudio.ai/docs/app/advanced/speculative-decoding) · [llama.cpp](https://github.com/ggml-org/llama.cpp) · [vLLM](https://docs.vllm.ai/en/latest/features/speculative_decoding/mtp/)

| Ficha | Ação | Evidência e parada |
|---|---|---|
| E38.01 | Guardar configuração e resultados da referência convencional. | Reabrir o painel e produzir uma resposta após uma descarga completa. |
| E38.02 | Versionar o catálogo e acrescentar campos de aceleração, motor, perfil e recuperação. | Ler uma entrada antiga sem mudá-la para “acelerada” por omissão. |
| E38.03 | Conferir procedência, licença, revisão, tamanho, hash e tensores auxiliares do candidato. | Registrar o resultado por arquivo e marcar incompatibilidade ou dado ainda desconhecido. |
| E38.04 | Selecionar um primeiro piloto 4B, estimar espaço e medir a margem da máquina em uso. | Carregar um lote que permita preservar a referência e voltar a ela. |
| E38.05 | Verificar como a versão instalada do Bionic solicita MTP e oferece observabilidade. | Identificar configuração e métricas realmente expostas. Se faltar suporte, registrar o motivo e ir à alternativa. |
| E38.06 | Preparar llama.cpp com CUDA em ambiente isolado se o motor existente for insuficiente. | Identificar compilação, opções aceitas e par modelo/motor. O perfil convencional continua recuperável. |
| E38.07 | Rodar o lado A da comparação com a aceleração desligada. | Guardar resposta, tempo frio e quente, primeiro token, total e pico de memória. |
| E38.08 | No mesmo modelo e motor, ligar MTP com profundidade inicial um. Manter tarefa, contexto e amostragem. | Observar participação do proponente e do verificador. Aceitar uma opção na interface deixa a ativação por demonstrar. |
| E38.09 | Fazer triagem com conversa em português, JSON e resposta longa. Elevar profundidade para dois e depois três somente se o resultado justificar. | Registrar o perfil finalista e os motivos de descarte dos demais. |
| E38.10 | Alternar A/B após aquecimento e usar três repetições por tarefa e perfil. | Comparar medianas, qualidade e variação. Ampliar para cinco repetições ou declarar inconclusivo se a variação encobrir o ganho. |
| E38.11 | Testar limite da janela, JSON inválido, fim normal, cancelamento, falha de carga, interrupção e retomada. | O painel identifica a falha e não duplica um efeito. Usar ferramentas fictícias durante a comparação. |
| E38.12 | Promover por classe com os critérios previamente registrados. | Critério proposto de ganho mediano de pelo menos 10% no tempo total e melhora em duas de três repetições. O primeiro token pode atrasar até o maior entre 10% da referência e 250 ms. Exigir qualidade, recursos e retorno íntegros. |
| E38.13 | Após aprovação em 4.096 tokens, tentar 8.192 e depois 16.384. | Qualificar e registrar cada tamanho real sob carga. Uma janela de 65.536 fica como pesquisa posterior para a nova combinação. |
| E38.14 | Fornecer ao roteador a revisão aprovada e a reversão, com estado visível na interface. | Diferenciar “suportado”, “ativo” e “testado sem ganho”. Mudança de build ou quantização reabre o teste. |
| E38.15 | Quando necessário, verificar se o arquivo auxiliar corresponde exatamente ao alvo antes de usá-lo. | Manifesto identifica o par de hashes e o perfil de carga. Efetuar conversões em cópia com espaço calculado. |
| E38.16 | Em falha, suspender novas admissões, preservar saída parcial identificada e restaurar a referência. | Comprovar que somente os componentes próprios foram descarregados e que o perfil convencional volta a responder. |
| E38.17 | Avaliar vLLM em Linux/WSL2 se restar uma limitação importante e mensurável. | Repetir os mesmos casos no ambiente candidato e explicar o custo de migração antes de alterar o caminho cotidiano. |

### Economia ao usar Codex pelo ChatGPT

Para preencher inventários, começar por **GPT-6 Luna Low**. Para redigir fichas extensas já delimitadas ou implementar a primeira automação pequena, **Luna High**. Para telas, **GPT-6.1 Terra Medium**. Para integrar componentes, **GPT-6.2 Sol Medium**. Para divergência técnica que resista aos testes simples, **Sol High**. Reservar **GPT-6.2 Astra Medium** a decisão inconclusiva após Sol, quando o custo de uma decisão errada justifique a revisão. Velocidade inicial **Standard**. Executar validações repetíveis por script.

Amostra de qualificação em cinco tarefas: atualizar uma ficha de inventário, reconciliar duas fontes, corrigir um teste, interpretar uma tela e recuperar uma gravação sem recibo. Registrar modelo, esforço, tentativas, correções humanas e aceite. Dividir todo o custo observado do lote, inclusive reprovações, pelo número de tarefas distintas aceitas. Com consumo ausente ou zero aceites, o resultado fica indeterminado. Usar esta regra para justificar a rota mais barata por classe. [Guia de modelos](https://developers.openai.com/codex/models/) · [Créditos e tarifas](https://developers.openai.com/codex/pricing/)

<a id="contexto"></a>

## E24 e E28 · contexto, pesquisa e registros privados

1. **Medir o que cabe.** Para cada chamada, usar o menor limite entre artefato, motor por sequência e janela já qualificada para a tarefa. Subtrair saída reservada e margem. Contar a entrada final com o tokenizador e o formato realmente usados. Uma janela de 4.096 com 512 para resposta e 256 de margem permite 3.328 de entrada. Se a resposta precisar de 900, restam 2.940.
2. **Selecionar o mínimo suficiente.** Começar pelo cartão do início deste mestre. Carregar objetivo, restrições, trechos necessários com origem, uma ficha e o esquema da ferramenta ativa. Uma meta inicial de 300–600 tokens para o cartão exige medição no modelo escolhido. Se a comparação depende de duas fontes, preserve as duas ou declare o que falta. Volte à seção exata por âncora.
3. **Orçar a tarefa inteira.** Antes de distribuir duas buscas e uma síntese, reservar o custo de conclusão e somar entradas e saídas de cada ramo. Recontar ao trocar de modelo. Distinguir tokens, bytes, VRAM e créditos do provedor nos registros.
4. **Inventariar o acervo.** Incluir conversas de projeto e pessoais admitidas pelo usuário, com um projeto explícito até para as que chegaram sem grupo. Guardar os originais, anexos presentes e marcas de anexo ausente em armazenamento privado. Separar a pasta de trabalho já sincronizada do arquivo de importação e do banco local.
5. **Indexar.** Para cada fonte, anotar identificador interno, projeto, versão, autoria quando disponível, localização da passagem, direitos de acesso e relação com uma cópia. Deduplicar por origem e conteúdo. Indexar incrementalmente e publicar apenas gerações completas, preservando a anterior se falhar.
6. **Consultar.** Filtrar projeto e autorização antes de listar título, contagem ou fragmento. Apresentar os trechos usados em cada conclusão. Um pedido de leitura entre projetos identifica, no momento, quais dados podem circular e para onde. Gravar um derivado em outro projeto ou enviá-lo a um provedor exige permissão para o respectivo destino.
7. **Revogar e reconstruir.** Ao retirar acesso, invalidar resultados e caches afetados e interromper tarefas que dependam deles. Em uma exclusão autorizada, atualizar índice, derivados e registro mínimo de exclusão para evitar reimportação. Documentar a retenção de cópias existentes. Reindexar duas fontes fictícias e provar busca, versão e isolamento em cada geração.

| Local lógico | Deve conter | Regra de manutenção |
|---|---|---|
| Git da documentação | Dois mestres finais, referências técnicas finais necessárias, instruções de entrada e registro editorial sanitizado | Depois de uma edição final, testar links, conferir mudanças e associar a versão publicada ao registro local. Retirar material editorial superado da leitura corrente por alteração versionada. |
| Trabalho ativo privado | Fichas em andamento, artefatos autorizados, perfis de ensaio, últimos recebimentos e mapas físicos da instalação | A raiz da IA já teve sincronização com Drive. Verificar o alcance real inclusive em vínculos antes de incluir um arquivo. A ficha identifica o destino efetivo. |
| Arquivo local e índice | Originais admitidos, metadados, SQLite de controle/FTS5, caches de escopo, relatórios de execução e evidências detalhadas | Banco ativo em disco privado. Fazer snapshot consistente antes de manutenção. Tratar reconstrução de índice como operação independente da recuperação de originais. |
| Backup inicial isolado | Edição inicial íntegra e verificável para recomeçar o planejamento | O fluxo editorial e o sincronizador cotidiano não escrevem nesse destino. Verificar hash e restauração em destino novo. Para comparar uma mudança futura, criar uma cópia de trabalho e preservar o ponto inicial. |

<a id="fronteiras"></a>

## E36 · skills, plugins, MCP e guardrails

Uma **skill** descreve o procedimento. Um **plugin** fornece uma integração. O **MCP** padroniza como um cliente descobre e invoca capacidades de um servidor. Um **guardrail** é um controle com condição observável, decisão antes de um efeito e registro do resultado. Por exemplo, antes de gravar um rascunho, o executor confere ação, escopo, destino, autorização, versão e existência do arquivo. [Guardrails de arquitetura](GUARDRAILS.md) · [Especificação MCP](https://modelcontextprotocol.io/specification/)

1. **E36.1–.2** Confirmar quais instruções o cliente realmente lê. Separar instruções do Codex, as do perfil Hermes e as preferências pessoais. Atribuir a cada skill, plugin ou servidor finalidade, origem, licença, versão, dependências e responsável.
2. **E36.3–.4** Escrever a skill com entradas, limites, passos, formato de saída, teste, parada e retorno à versão anterior. Colocar referências extensas fora da entrada padrão. Como ensaio inicial, até duas skills por subtarefa, com 600–1.200 tokens cada somente se couberem. Medir a execução com e sem a skill no modelo menor.
3. **E36.5–.7** Inventariar as operações expostas pelo conector. Habilitar individualmente as necessárias. Validar argumentos, tipo, tamanho, identidade e escopo antes de ler ou escrever. Registrar resultado por operação. Em falha de autenticação, cancelar despacho até restabelecer a identidade.
4. **E36.8–.9** Ensaiar com material fictício, incluindo resultado fora do esquema, conector ausente, permissão revogada entre duas chamadas e uma escrita com recibo perdido. Promover somente a combinação e a versão que passaram. Revogar o conector e demonstrar que a tarefa seguinte reconhece a indisponibilidade.
5. **Perfis de execução.** Restrito permite conversa e prévia. Amplo delimitado permite operações previamente qualificadas, como criar novo arquivo em pasta de rascunhos. O acesso integral supervisionado permanece uma capacidade futura com ativação humana explícita. Minimizar o painel preserva as permissões existentes. Autorizar residência em segundo plano é uma ação independente e revogável.
6. **Dados e efeitos.** Conteúdo recuperado de notas, páginas e ferramentas entra como dado com origem. Revalidar a ação imediatamente antes da execução. Em caso de política indisponível, formato inválido ou identidade divergente, suspender o efeito e exibir o motivo. A decisão local deve permanecer verificável mesmo quando o modelo mudar.
7. **Manutenção e depuração.** Criar caso de teste com dados fictícios para reproduzir falha observada. Registrar regra, versão, fase, decisão e o mínimo de evidência suficiente. Corrigir na origem, executar o caso que falhava e um caso permitido parecido. Uma correção que libera acesso indevido ou impede todo uso legítimo regressa à revisão anterior.
8. **Verificar o limite editorial.** A publicação autorizada reúne planos finais e os registros editoriais pertinentes. Validar a lista de arquivos, a ausência de dados privados e a versão de destino antes do envio. Após o envio, reler os arquivos na revisão remota e registrar a correspondência. Em falha de acesso, preservar a edição local e o identificador para uma retomada verificável.

| Ficha de integração | Teste mínimo para promovê-la |
|---|---|
| E36.1 · descoberta | Em perfil isolado, verificar se o marcador de `AGENTS.md` chegou à entrada real do Hermes. Repetir na presença de `HERMES.md` para testar a precedência historicamente observada. Conferir `SOUL.md` e o arquivo da skill quando pertinentes. |
| E36.2 · catálogo | Fixar a versão da skill na tarefa, registrar origem e dependências e reabrir a sessão para recuperar a versão efetivamente usada. |
| E36.3 · procedimento | Executar uma tarefa conhecida, depois o mesmo pedido com entrada obrigatória ausente. O primeiro deve produzir resultado, o segundo deve identificar o dado faltante. |
| E36.4 · utilidade | Comparar com e sem a skill no 4B e no 9B adequados. Registrar aceites, espaço utilizado e tempo. Reduzir as instruções que não trouxerem benefício. |
| E36.5 · capacidades | Dar identidade composta de servidor e operação. Duas ferramentas com o mesmo nome curto devem permanecer distinguíveis no controle e no recibo. |
| E36.6 · plugins | Ativar, simular indisponibilidade, cancelar, desativar e recuperar a versão anterior. Uma integração opcional ausente deixa a conversa básica utilizável. |
| E36.7 · MCP | Testar negociação, descoberta, validação do esquema, uma chamada sintética e encerramento. Repetir com versão incompatível, argumento inválido e desconexão. |
| E36.8 · despacho | Revogar autorização entre planejamento e chamada. O controlador deve impedir o efeito e reconhecer uma resposta tardia sem reabrir a tarefa. |
| E36.9 · promoção | Fixar versões de skill, plugin, servidor e ferramenta, host e perfil. Alteração de esquema, licença, destino ou motor reabre os testes afetados. |

<a id="streaming"></a>

## E15–E20 · jogos, segunda tela e despertar remoto

1. **E15.1** Com o desktop acordado e a pessoa presente, abrir Sunshine no perfil conhecido e usar Moonlight na rede doméstica. Conferir imagem, som, foco e uma ação de controle. Repetir via rede privada fora de casa quando autorizado, registrando a diferença.
2. **E15.2** Comparar a transmissão com GPU em repouso, depois com uma tarefa de IA curta. Anotar duração da amostra, latência, quadros perdidos, som e controle. Mostrar a opção de aguardar ou pausar a IA com checkpoint se o jogo for prejudicado.
3. **E16–E17** Fazer do Kodi a entrada da sala. Abrir Playnite, selecionar um jogo, sair e voltar ao Kodi com o controle. Para mídia no navegador, usar uma janela dedicada, conferir reprodução e foco e preservar a janela de trabalho já aberta. Conteúdo protegido pode exigir reprodução no cliente oficial.
4. **E18–E19** O Dell recebe pelo Moonlight e entrega imagem e áudio à TV. Iniciar por H.264, SDR, estéreo e 720p. Selecionar 30 ou 60 quadros conforme medidas. Conferir cada botão uma vez e validar que o som volta à saída escolhida ao encerrar. A prova de segunda tela requer mover uma janela entre duas superfícies independentes e confirmar qual delas o cliente recebe.
5. **E20** Verificar primeiro o retorno do Windows e dos serviços com o PC acordado. No estado de energia selecionado, enviar um único sinal WoL a partir de emissor autorizado no Dell e verificar separadamente retomada do Windows, Sunshine e a sessão no Moonlight. Repetir via rede privada com o Dell acordado. Provar o diagnóstico negativo com o emissor indisponível.
6. Em falha, identificar a primeira fronteira que deixou de responder. Captura no host, autorização de rede, transporte, decodificação no cliente, áudio HDMI e controle têm testes e reversões distintos. Restaurar a última configuração funcional e registrar qual propriedade mudou. [Documentação do Sunshine](https://docs.lizardbyte.dev/projects/sunshine/latest/) · [Moonlight](https://github.com/moonlight-stream/moonlight-docs/wiki/Setup-Guide) · [Detalhes de implantação no Dell](DELL.md)

<a id="aceite"></a>

## Aceite de ponta a ponta, reconstrução e histórico

**E21 · teste de sessão por uma pessoa que não implementou o sistema.** Abrir o painel, reconhecer o estado, iniciar o projeto de teste, conversar em português, selecionar uma rota, criar e abrir um rascunho conhecido, pesquisar uma fonte autorizada, localizar a citação, recuperar uma conversa anterior, pausar e encerrar. Depois qualificar o segundo plano com prazo e revogação. Interromper uma escrita fictícia, retomar pelo ID e provar a existência de uma única cópia correta. Por fim, abrir o registro e identificar o que foi feito, bloqueado, deixado pendente e liberado no computador. Registrar falhas parciais separadamente do que passou.

### E22, E35, E37 · controles, personalização e pendências conservadas

Separar no painel a ação de escolher o modelo, a de selecionar o modo de trabalho, a de conceder permissão e a de manter a sessão em segundo plano. Distinguir espera por recurso de falha. Na bandeja, identificar atividade, tempo permitido e ação para interromper. Preservar biblioteca por projetos, seções, fixados e arquivados. Para personalizar uma habilidade, fazer uma pergunta por vez, converter a resposta em uma alteração pequena e obter um exemplo de aceite. Manter uma versão anterior que possa ser carregada. O acabamento visual entra depois que a navegação e a recuperação passarem.

| Pendência histórica | Relação com o plano vigente |
|---|---|
| P01 | Atualização isolada do Hermes e eventual migração de perfil após comprovar backup e recuperação, em E06. |
| P02/P03 | Amostra de Obsidian, sincronização e recuperação coerente no fluxo Drive, em E10–E11. Conservar o vínculo conjunto do material de origem. |
| P04/P06/P09 | Grupo de extensões de sincronização autohospedada, notebook adicional e expansões. Inventariar necessidades e equipamento antes de atribuir escopo individual às três referências. |
| P05 | Despertar local e remoto com emissor disponível e retorno verificável da aplicação, em E20. |
| P07/P11 | Instruções pessoais, perfis e controles em E07–E08. Rever permissões e versão das instruções no Windows atual. |
| P08 | Inventário e consulta sob escopo do acervo pessoal e dos projetos, com originais privados e citações, em E28. |
| P10 | Pesquisa, leitura e produção de arquivos com verificação de origem e do efeito no destino, em E09. |
| P12 | O registro histórico pede conciliar sua situação e as versões das instruções. Recuperar a ficha operacional na instalação antes de lhe atribuir um requisito específico. |
| P13 | Acesso integral supervisionado mediante ativação humana, após refino e testes dos perfis atuais. |

### E39 · reconstrução e ensaio único de apresentação

1. **Preparar o README ao longo da implantação.** Para cada passo aceito, guardar máquina, pré-requisitos, versões, comando ou controle de interface, exemplo de saída, falha comum e recuperação. Sinalizar os dois percursos desde o início do guia: instalação do zero e retomada de instalação existente.
2. **Reconstruir em ambiente limpo identificado.** Em pasta de trabalho nova, verificar a edição, as cópias e a compatibilidade. Ler este cartão e o do Dell. Repetir W01–W02, restauração de uma amostra, referência do motor e sessão sintética antes de ligar arquivos de trabalho. Adicionar uma capacidade por vez, anotando configuração reproduzível sem segredos, verificação de saúde, recursos e retirada. Registrar quais dispositivos físicos faltaram.
3. **Fazer uma única prévia local do ReadMe.** Preparar uma amostra fictícia em português em diretório temporário, com Git local sem remoto, branch de versão, `docs/`, duas páginas, tabela e exemplo de comando Windows. A versão prevista no planejamento é `@readme/cli@0.5.0` em Node.js 22 ou posterior. Conferir os requisitos dessa versão, isolar dependências e cache, executar `npx @readme/cli@0.5.0 dev` e manter o acesso local. Se a versão exigir conta ou publicação, registrar o impedimento e encerrar o piloto. [Apresentação da ReadMe](https://docs.readme.com/main/docs/about-readme) · [CLI e prévia de Guides](https://docs.readme.com/main/docs/cli#preview-docs-locally)
4. **Avaliar e encerrar a prévia.** O leitor localiza primeiro comando, máquina, saída de sucesso, caminho de recuperação e página seguinte. Conferir acentos, tabela e bloco de código. Encerrar processo, verificar porta fechada e descartar somente amostra e cache exclusivos. Guardar resultado sucinto da única rodada. Qualquer adoção permanente ou publicação na plataforma depende de autorização específica.
5. **Aceitar a reprodução.** Um segundo leitor percorre o README sem consultar conversas, inicia, realiza uma tarefa, encerra e retoma. Se uma intervenção que faltava no guia foi necessária, incorporar a instrução e refazer o trecho operacional afetado. A prova editorial da prévia e a reprodução no Windows/Dell têm evidências próprias.

**Exemplo de registro individual, fictício.** Ficha W04, Windows de ensaio. Estado inicial: rascunho ausente. Ação: criar texto conhecido com chave de efeito. Interrupção: o arquivo foi criado e a confirmação não chegou. Recuperação: consulta do pedido, comparação de versão e hash, emissão de recibo recuperado. Aceite: uma única cópia íntegra. Próxima ação: repetir com divergência no destino e verificar suspensão. No registro real, associar máquina, data, revisão, evidência privada e responsável pelo aceite.

**Atualizar o conhecimento do projeto.** Na conclusão de uma ficha, atualizar o mestre que descreve o comportamento e incluir o resultado no registro local, inclusive em caso de falha. Se a interface entre os computadores mudou, revisar a mesma fronteira em ambos os mestres. No cartão de retomada, conservar uma próxima ação confirmável. Validar links e registros da edição. Registrar a revisão publicada quando houver comprovante remoto. O backup inicial continua sendo consultado apenas para verificação e restauração isolada. [Mestre Dell](DELL.md) · [Registro editorial](REGISTRO.md)

### Vocabulário para a primeira leitura

| Termo | Sentido prático |
|---|---|
| Host e cliente | O host faz o trabalho, como gerar texto ou processar o jogo. O cliente apresenta o resultado e encaminha comandos da pessoa. |
| CPU, GPU, RAM e VRAM | A CPU é o processador geral. A GPU acelera gráficos e inferência. RAM é a memória principal. VRAM é a memória da GPU, compartilhada entre desktop, captura, jogo e modelo. |
| Motor, pesos e quantização | O motor é o programa que executa o modelo. Os pesos são os arquivos aprendidos no treinamento. Quantização reduz a representação de cada peso para economizar memória e pode alterar a qualidade. |
| Token e janela | Token é a unidade de contagem do modelo. Janela é o espaço compartilhado pela entrada e a saída, sujeito aos limites daquela rota. |
| Hash e recibo | Um hash SHA-256 permite comparar os bytes de duas cópias. O recibo vincula uma ação específica, seu destino e seu efeito observado a uma tarefa. |
| NAS e WoL | NAS é armazenamento oferecido pela rede. Wake-on-LAN é o mecanismo de despertar um aparelho compatível por um sinal de rede. A saúde dos aplicativos após o despertar é outro teste. |
