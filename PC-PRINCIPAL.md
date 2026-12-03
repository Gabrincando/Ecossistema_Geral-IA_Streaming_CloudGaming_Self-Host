# PC principal · mestre da Oliv’IA, da inferência local, dos jogos e do streaming

O computador Windows executa o assistente, os modelos de maior porte, os jogos e a captura de imagem e som. O **Dell** tem um projeto próprio para NAS, serviços domésticos, despertar do desktop, segunda tela e recepção do streaming. Uma tarefa pode atravessar as duas máquinas. Cada medida, autorização e resultado pertence à máquina em que foi obtido. [Mestre do outro computador](DELL.md)

## Retomar em uma tela

| Campo | Informação de trabalho |
|---|---|
| Objetivo da primeira entrega | Abrir a Oliv’IA pelo painel, conversar em português, consultar uma fonte permitida, criar um rascunho, recuperá-lo depois de uma interrupção e liberar a GPU para jogar. |
| O que já foi observado | O histórico do Windows documenta conversa, criação delimitada de Markdown/HTML, seleção de Qwen, biblioteca e bandeja. O responsável confirmou imagem, som e toque no iPhone em Wi-Fi e em dados móveis. |
| O que está em planejamento | O executor Windows autenticado sob demanda, a qualificação atual dos modelos, a fila durável e os guardrails exigem prova no destino. Na sala, o próximo piloto é assistir pelo Kodi com JellyCon no Dell e retomar no iPhone enquanto o Windows continua desligado. |
| Próxima ação física | **E23/E03.** Os recibos W01/W02 chegaram por coleta manual. No mesmo Windows, conferir o atalho e os componentes em uso e provar o restauro de uma amostra. O despacho remoto ainda depende do canal autenticado. [Preparar o piloto](windows/Piloto-PC.md) |
| Quando parar | Host divergente, autorização ausente, resposta sem vínculo com a solicitação ou escrita anterior sem efeito conhecido. Conservar a evidência e reconciliar por leitura antes de repetir. |
| Onde achar a mudança mais recente | O registro da edição acompanha os dois mestres. Conferir o commit ou a revisão de origem e abrir somente a seção da próxima ficha. [Registro](REGISTRO.md) |

**Atalhos por assunto.** [Estado conhecido](#evidencia) · [Montagem e ordem](#implantacao) · [Orquestração](#orquestracao) · [Modos e modelos](#catalogo) · [Contexto](#contexto) · [Integrações e guardrails](#fronteiras) · [Jogos e streaming](#streaming) · [Aceite e reconstrução](#aceite)

**Mídia do NAS.** [Jellyfin, Kodi e teste na sala](#jellyfin) · [Fichas JF01–JF08 no Dell](DELL.md#jellyfin) · [Avaliação independente com a técnica do vídeo](#avaliacao-sala)

**Implementação inicial.** A coleta W01/W02 enviada pelo responsável permitiu reconciliar o equipamento com o histórico. Agora, o kit complementar usa o mesmo Windows para observar o atalho, os componentes, a capacidade e a restauração antes do primeiro teste de inferência. [Primeira coleta](windows/Inicio-PC.md) · [Preparar e observar o piloto](windows/Piloto-PC.md)

**Fichas de implementação.** [A · contratos, estados e recibos](#contratos-execucao) · [B · seleção e reservas por recurso](#admissao-recursos) · [C · janela, orçamento e revisão integral](#calibracao-contexto) · [D · ingestão, busca e restauração](#ensaio-acervo) · [E · promoção e diagnóstico no Windows](#promocao-orquestracao). Para uma tarefa pequena, abra apenas a ficha que responde à pergunta.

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
| Biblioteca multimídia | Jellyfin é o servidor livre preferencial para o piloto no Dell. Kodi com JellyCon no próprio Dell leva o filme à TV por HDMI. | O Windows pode acessar a mesma biblioteca como cliente. O catálogo, o progresso e a entrega da mídia ficam no Dell. Verificar que escolher um filme mantém o desktop desligado. [Percursos de mídia e jogos](#jellyfin) |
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

**Autorização operacional desta integração.** O responsável autorizou o acesso amplo ao PC para inventário, configuração rotineira, testes, depuração e registros do projeto. Ao identificar o host por W01, essas tarefas podem seguir sem pedir nova confirmação a cada ação. Solicitar acesso específico quando for preciso abrir conteúdo extremamente sensível, como cofre de senhas, chave privada ou material íntimo. Uma conta comum e mídia de ensaio bastam para validar a jornada da sala. Guardar credenciais no mecanismo do cliente e manter no recibo apenas o resultado verificável. A disponibilidade do transporte e o aceite físico continuam registrados por máquina.

1. **W01.1** No registro privado, identificar o canal já autorizado, o destinatário esperado e uma forma confiável de reconhecer o executor. Indicar quem pode iniciar e encerrar a sessão sob demanda.
2. **W01.2** Enviar uma consulta de identidade com um ID novo. Guardar a resposta com esse ID, identidade do PC e versão do executor. Uma resposta de outra instalação ou uma mensagem de login não libera o inventário.
3. **W02.1** Ler versão do Windows, CPU, GPU, RAM, capacidade disponível e drivers. Registrar unidade, horário e carga. Comparar apenas com medições do mesmo host.
4. **W02.2** Localizar pontos de entrada do painel, Hermes, motor, pesos, catálogo, documentação, serviço de streaming e processos já ativos. Separar código importado, dados ativos e cópias históricas pelos consumidores reais dos arquivos.
5. **E23.1** Comparar inventário e edição dos mestres. Para cada divergência, registrar a hipótese e a leitura que pode resolvê-la. Preservar o estado atual antes de reorganizar pastas ou atalhos.
6. **W03** Pedir pelo transporte uma consulta sintética delimitada no tempo. Aceitar somente retorno do host da sessão com pedido, resultado e encerramento correspondentes. Uma tarefa expirada continua consultável por ID.
7. **W04** Em pasta de ensaio autorizada, criar um rascunho com chave de efeito estável. Simular perda do recibo. Reabrir a tarefa, comparar versão e bytes no destino e recompor o recibo. Se houver divergência, manter o estado indeterminado e conservar os arquivos para diagnóstico.

A prova de laboratório de W04 abre um banco SQLite e escreve um rascunho sintético em pasta temporária. Depois de simular a perda do recibo, uma nova conexão comprova o efeito por SHA-256 e recupera a confirmação. O ensaio cobre também tentativas simultâneas, alteração da intenção, destino divergente e remoção posterior do arquivo. A aceitação de W04 no desktop exige o mesmo percurso pela entrada normal do executor. [Ensaio reproduzível](ensaios/ensaio_recibos.py)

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
| Backup editorial isolado | Base de recuperação do planejamento e arquivo independente da revisão anterior | A edição com Jellyfin tem uma promoção específica autorizada. Ensaiar o restauro do novo pacote, arquivar e verificar a base inicial anterior e promover a nova ao caminho original. Manter um recibo de cada restauro fora das bases. Os próximos commits usam o fluxo de trabalho habitual. A proteção da mídia e do banco do servidor pertence a JF08. |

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
3. **E16–E17** Para jogos, usar o Kodi do Windows, abrir Playnite, selecionar um jogo, sair e voltar ao Kodi com o controle. Para filmes do NAS, abrir o Kodi local do Dell e escolher JellyCon. Para mídia no navegador do Windows, usar uma janela dedicada, conferir reprodução e foco e preservar a janela de trabalho já aberta. Conteúdo protegido pode exigir reprodução no cliente oficial.
4. **E18–E19** Ao transmitir o desktop ou um jogo, o Dell recebe pelo Moonlight e entrega imagem e áudio à TV. Iniciar por H.264, SDR, estéreo e 720p. Selecionar 30 ou 60 quadros conforme medidas. Conferir cada botão uma vez e validar que o som volta à saída escolhida ao encerrar. A prova de segunda tela requer mover uma janela entre duas superfícies independentes e confirmar qual delas o cliente recebe.
5. **E20** Verificar primeiro o retorno do Windows e dos serviços com o PC acordado. No estado de energia selecionado, enviar um único sinal WoL a partir de emissor autorizado no Dell e verificar separadamente retomada do Windows, Sunshine e a sessão no Moonlight. Repetir via rede privada com o Dell acordado. Provar o diagnóstico negativo com o emissor indisponível.
6. Em falha, identificar a primeira fronteira que deixou de responder. Captura no host, autorização de rede, transporte, decodificação no cliente, áudio HDMI e controle têm testes e reversões distintos. Restaurar a última configuração funcional e registrar qual propriedade mudou. [Documentação do Sunshine](https://docs.lizardbyte.dev/projects/sunshine/latest/) · [Moonlight](https://github.com/moonlight-stream/moonlight-docs/wiki/Setup-Guide) · [Detalhes de implantação no Dell](DELL.md)

<a id="jellyfin"></a>

### Jellyfin no NAS · qual computador precisa estar ligado?

O piloto acrescenta ao Kodi a opção de abrir o JellyCon, complemento que consulta o catálogo do Jellyfin. A tela inicial e a biblioteca atual do Kodi permanecem disponíveis. O Jellyfin é software livre e a reprodução pode ser autohospedada sem assinatura. O servidor passará a serviço permanente após os testes no equipamento. [Jellyfin](https://jellyfin.org/) · [Documentação do servidor](https://jellyfin.org/docs/) · [Complementos oficiais para Kodi](https://jellyfin.org/docs/general/clients/kodi/)

| O que a pessoa quer fazer | Percurso previsto | O que deve acontecer com o Windows |
|---|---|---|
| Assistir a um filme do NAS na sala | Controle → Kodi no Dell → JellyCon → Jellyfin no Dell → HDMI da TV | Pode ficar desligado. Uma escolha de título ou tentativa de conexão não dispara WoL. Se a biblioteca estiver indisponível, diagnosticar o Dell. |
| Continuar no telefone | Cliente Jellyfin do iPhone → mesmo servidor e conta do piloto. Usar a LAN primeiro e, depois, a VPN privada já prevista. | Permanece desligado. O ponto de retomada pertence à conta no servidor. Evitar expor uma porta pública para passar o teste. |
| Reproduzir o mesmo título na mesa | Kodi do Windows → JellyCon → Jellyfin no Dell | O desktop está acordado como cliente. Seu player pode usar a GPU para decodificar. Transcodificação do servidor, quando solicitada, consome recursos do Dell. |
| Jogar, usar uma segunda tela ou pedir inferência | Kodi/Playnite e Sunshine no Windows → Moonlight no Dell para a imagem do desktop. Para IA, usar a rota de inferência do PC. | O despertar pertence à intenção específica de jogo, desktop ou IA e segue E20. Abrir JellyCon não cria uma tarefa de inferência nem uma sessão Sunshine. |

**Progressão antes de mudar o padrão da sala.** Os passos, a parada e a recuperação de cada ficha ficam reunidos no [mestre do Dell](DELL.md#jellyfin).

| Fichas | Evidência que interessa também ao PC principal |
|---|---|
| JF01 · medir o Dell / JF02 · preparar a biblioteca | Identificar os recursos da unidade e o volume real. A conta do serviço lê a coleção piloto. O banco e o cache usam destinos próprios. Não atribuir ao Dell a placa gráfica ou o espaço livre do desktop. |
| JF03 · qualificar o servidor / JF04 · simular disco ausente | Após o reinício, o catálogo fica acessível antes do login gráfico. Ausência ou perda do volume interrompe varredura, evita escrita no diretório vazio e preserva os itens e o progresso até verificar a remontagem correta. |
| JF05 · integrar o Kodi / JF06 · medir reprodução | Na TV real, iniciar por H.264 SDR, áudio AAC e legenda SRT, com uma sessão por vez. Conferir no painel se ocorreu reprodução direta, troca de contêiner, conversão de áudio ou transcodificação do vídeo. Uma tela sem som exige testar o áudio que sai da TV. |
| JF07 · retomada e concorrência / JF08 · restaurar | Guardar o ponto de pausa e observar o ponto oferecido ao iPhone. Repetir a mesma cena acrescentando SMB, backup e transmissão de jogo, uma carga de cada vez. Para a transmissão, ligar o Windows deliberadamente e repetir E15.2 com uma tarefa curta de IA. Por fim, demonstrar catálogo, progresso e reprodução na instância restaurada. |

Se a reprodução direta engasgar, medir vazão, decodificação do cliente e áudio HDMI. Se o servidor converter o conteúdo, registrar o motivo apontado pelo painel, a versão do cliente e a trilha escolhida. Repetir alterando só o contêiner, o áudio ou a legenda. Verificar o suporte real de GPU, driver e codec antes de considerar aceleração no Dell. Uma alteração nos parâmetros da RTX ou no Sunshine precisará de evidência do percurso de jogos ou desktop. [Transcodificação no Jellyfin](https://jellyfin.org/docs/general/post-install/transcoding/)

Para levar filmes e séries às seções nativas da tela inicial, a alternativa futura é *Jellyfin for Kodi* em perfil dedicado. Esse complemento sincroniza as bibliotecas selecionadas com o banco local do Kodi. Registrar o perfil e ensaiar sua recuperação antes de adotá-lo. O acesso nativo a arquivos via SMB ou NFS exige uma justificativa medida e permissões próprias. O piloto começa com JellyCon e conta comum. [Opções de integração](https://jellyfin.org/docs/general/clients/kodi/)

<a id="avaliacao-sala"></a>

### Do vídeo ao aceite da sala

A análise de *como vibe codar corretamente*, de Lucas Montano, usa a transcrição pública do vídeo. A coluna do meio registra o processo que o autor descreveu para um aplicativo. A última coluna descreve como exercitá-lo no ecossistema da casa. [Vídeo original](https://www.youtube.com/watch?v=KIX9IL1jP8Y) · [Transcrição com tempos](https://www.withtranscript.ai/video/KIX9IL1jP8Y/transcript.md)

| Trecho | Processo relatado pelo autor | Decisão para a Oliv’IA |
|---|---|---|
| 00:52 | Medir a tarefa antes de escolher o esforço do modelo. | Usar scripts para versões, hashes e integridade do pacote. Encaminhar ao modelo de integração a falha que exigir conciliar evidência do servidor, do player e da rede. |
| 04:55–08:23 | Comparar três direções de design e ver o antes e o depois com ferramenta de desenho integrada por MCP. | Experimentar a entrada padrão pelo complemento. Se o controle dificultar a navegação, prototipar três caminhos no painel próprio, inclusive o atual. Contar pressões do controle e erros de foco desde “Sala” até retomar o título. |
| 10:35–15:23 | Definir a chegada fora do código, entregar uma versão utilizável e usar um agente-cliente separado para procurar falhas. | Separar a sessão que prepara o servidor daquela que recebe a conta comum e testa a sala. A saída esperada inclui som ouvido na TV, legenda visível e retomada da posição correta no telefone. |
| 15:38–20:36 | Encurtar o ciclo de uso e correção, levantar os consumidores afetados antes de alterar componentes e versionar o que passou. | Usar biblioteca de ensaio, guardar a combinação Jellyfin/Kodi/JellyCon/driver e registrar a primeira fronteira em falha. Após uma alteração, repetir a mesma cena na TV e no iPhone. Usar a revisão conhecida para isolar uma regressão. |

**Roteiro para a sessão avaliadora.** Receber um título fictício identificável com áudio, legenda e uma cena de referência perto da metade. Registrar as versões e o estado inicial dos aparelhos. A sessão usa apenas a conta comum do piloto.

1. Confirmar que o Windows está desligado e que o Dell está disponível. Com o controle, partir da tela inicial do Kodi no Dell e chegar ao título pelo JellyCon.
2. Ver a imagem na TV, ouvir a fala, alternar a trilha ou legenda disponível e conferir o foco ao voltar ao player. Vincular a observação física ao modo de reprodução visto no painel do servidor pela sessão de configuração.
3. Parar perto da cena de referência, registrar o tempo e abrir o mesmo título no iPhone na mesma conta. Anotar a posição oferecida e a diferença entre os tempos. Conferir que a pessoa pode continuar sem procurar manualmente a cena.
4. Confirmar o estado final do Windows. Se o desktop tiver acordado, registrar o momento e conferir os eventos do emissor WoL antes de atribuir a causa. Devolver versão, ação, saída esperada, saída observada e evidência sanitizada. Indicar o que dependeu de uma pessoa na sala. Corrigir na origem e repetir o percurso completo.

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
| P13 | Perfil de acesso integral supervisionado do produto Hermes, previsto para depois da qualificação dos perfis e de ativação humana. A autorização operacional desta integração foi dada ao assistente do projeto. Não ativa P13 para os modelos locais, clientes Jellyfin ou agentes de teste. |

### E39 · reconstrução e ensaio único de apresentação

1. **Preparar o README ao longo da implantação.** Para cada passo aceito, guardar máquina, pré-requisitos, versões, comando ou controle de interface, exemplo de saída, falha comum e recuperação. Sinalizar os dois percursos desde o início do guia: instalação do zero e retomada de instalação existente.
2. **Reconstruir em ambiente limpo identificado.** Em pasta de trabalho nova, verificar a edição, as cópias e a compatibilidade. Ler este cartão e o do Dell. Repetir W01–W02, restauração de uma amostra, referência do motor e sessão sintética antes de ligar arquivos de trabalho. Adicionar uma capacidade por vez, anotando configuração reproduzível sem segredos, verificação de saúde, recursos e retirada. Registrar quais dispositivos físicos faltaram.
3. **Fazer uma única prévia local do ReadMe.** Preparar uma amostra fictícia em português em diretório temporário, com Git local sem remoto, branch de versão, `docs/`, duas páginas, tabela e exemplo de comando Windows. A versão prevista no planejamento é `@readme/cli@0.5.0` em Node.js 22 ou posterior. Conferir os requisitos dessa versão, isolar dependências e cache, executar `npx @readme/cli@0.5.0 dev` e manter o acesso local. Se a versão exigir conta ou publicação, registrar o impedimento e encerrar o piloto. [Apresentação da ReadMe](https://docs.readme.com/main/docs/about-readme) · [CLI e prévia de Guides](https://docs.readme.com/main/docs/cli#preview-docs-locally)
4. **Avaliar e encerrar a prévia.** O leitor localiza primeiro comando, máquina, saída de sucesso, caminho de recuperação e página seguinte. Conferir acentos, tabela e bloco de código. Encerrar processo, verificar porta fechada e descartar somente amostra e cache exclusivos. Guardar resultado sucinto da única rodada. Qualquer adoção permanente ou publicação na plataforma depende de autorização específica.
5. **Aceitar a reprodução.** Um segundo leitor percorre o README sem consultar conversas, inicia, realiza uma tarefa, encerra e retoma. Se uma intervenção que faltava no guia foi necessária, incorporar a instrução e refazer o trecho operacional afetado. A prova editorial da prévia e a reprodução no Windows/Dell têm evidências próprias.
6. **Incorporar o servidor de mídia qualificado.** Depois de JF08, reproduzir a versão testada do servidor e do complemento, as permissões sobre a coleção e a configuração de montagem. Restaurar catálogo e progresso isoladamente e repetir o [aceite da sala](#avaliacao-sala) com o desktop desligado. Arquivos de mídia e perfil Kodi têm cobertura operacional separada da cópia editorial dos planos. Registrar versão, resultado e pendência física quando houver. [Restauro do servidor](https://jellyfin.org/docs/general/administration/backup-and-restore/)

**Exemplo de registro individual, fictício.** Ficha W04, Windows de ensaio. Estado inicial: rascunho ausente. Ação: criar texto conhecido com chave de efeito. Interrupção: o arquivo foi criado e a confirmação não chegou. Recuperação: consulta do pedido, comparação de versão e hash, emissão de recibo recuperado. Aceite: uma única cópia íntegra. Próxima ação: repetir com divergência no destino e verificar suspensão. No registro real, associar máquina, data, revisão, evidência privada e responsável pelo aceite.

**Atualizar o conhecimento do projeto.** Na conclusão de uma ficha, atualizar o mestre que descreve o comportamento e incluir o resultado no registro local, inclusive em caso de falha. Se a interface entre os computadores mudou, revisar a mesma fronteira em ambos os mestres. No cartão de retomada, conservar uma próxima ação confirmável. Validar links e registros da edição. Registrar a revisão publicada quando houver comprovante remoto. A promoção especial desta edição arquiva a base inicial verificável. As publicações seguintes preservam os pontos de recuperação. [Mestre Dell](DELL.md) · [Registro editorial](REGISTRO.md)

### Vocabulário para a primeira leitura

| Termo | Sentido prático |
|---|---|
| Host e cliente | O host faz o trabalho, como gerar texto ou processar o jogo. O cliente apresenta o resultado e encaminha comandos da pessoa. |
| CPU, GPU, RAM e VRAM | A CPU é o processador geral. A GPU acelera gráficos e inferência. RAM é a memória principal. VRAM é a memória da GPU, compartilhada entre desktop, captura, jogo e modelo. |
| Motor, pesos e quantização | O motor é o programa que executa o modelo. Os pesos são os arquivos aprendidos no treinamento. Quantização reduz a representação de cada peso para economizar memória e pode alterar a qualidade. |
| Token e janela | Token é a unidade de contagem do modelo. Janela é o espaço compartilhado pela entrada e a saída, sujeito aos limites daquela rota. |
| Hash e recibo | Um hash SHA-256 permite comparar os bytes de duas cópias. O recibo vincula uma ação específica, seu destino e seu efeito observado a uma tarefa. |
| NAS e WoL | NAS é armazenamento oferecido pela rede. Wake-on-LAN é o mecanismo de despertar um aparelho compatível por um sinal de rede. A saúde dos aplicativos após o despertar é outro teste. |

<a id="contratos-execucao"></a>

## Apêndice A · contratos e transições da execução

**Quando consultar:** E25, E26, E27 ou W04 ao implementar o controlador, o adaptador ou a recuperação. Os exemplos são propostas e usam dados fictícios. A prova no Windows exige testar a mesma operação pela entrada normal do painel.

| Entidade persistente | Campos que precisam sobreviver à queda | Invariante para testar |
|---|---|---|
| Pedido | ID estável, projeto, versão, modalidade, modo de trabalho, seleção, permissões, aceite, prazo e limites | Consultar de novo o mesmo ID recupera o trabalho. Uma mudança de destino ou de finalidade cria outra revisão e invalida o aceite afetado. |
| Nó do plano | Função, dependências, versões de entrada, esquema de saída, recursos, efeito, destino lógico e critério de falha | Um ciclo, uma referência ausente ou um dependente sem entrada válida impede admitir aquele plano. |
| Manifesto da chamada | Nó, tentativa, rota, versão do montador, fontes e intervalos, autorização, margem, entrada prevista/observada, reserva de saída e cobertura | Reconstruir a entrada exige versões compatíveis e a autorização vigente. O especialista recebe somente o subconjunto admitido. |
| Tentativa e reserva | Número da tentativa, executor, geração da reserva, recurso ativo, último sinal de vida, prazo e consumo | Um resultado atrasado da geração anterior fica identificável. Somente a geração vigente pode concluir o nó ou pedir um efeito subsequente. |
| Concessão de acesso | Solicitante, projeto de origem e de destino, ação, finalidade, dados liberados, duração, versão da política, revogação | Revalidar antes da leitura, da chamada e da entrega. Um retorno que chegou após revogação deixa de ser elegível para cache, gravação e síntese. |
| Fonte e artefato | Identidade, revisão, localização privada, intervalo ou página e hash quando aplicável | A citação permanece localizável após síntese e troca de modelo. Reabrir a fonte também passa pelo controle de acesso. |
| Intenção e recibo | Chave única do efeito, versão prevista do destino, bytes esperados ou hash, fase, identificador da confirmação e evidência | Retentar a mesma operação reutiliza a chave. Uma tentativa nova não cria direito a uma segunda escrita. |
| Evento | Sequência crescente, instante UTC, nó, tentativa, revisão, transição, motivo e referência ao comprovante | O mesmo commit local de banco contém mudança de estado e evento. O painel, ao reconectar, lê a partir de seu último evento confirmado. |

**Sequência de estados.** Um nó começa **planejado**. Fica **pronto** após validar entradas e dependências, **reservado** após obter recursos, **executando** quando o adaptador confirma início, **validando** quando há saída e **concluído** após o aceite. Identificar à parte a causa da espera, como recurso, autorização, fonte ou revisão. Um pedido pode encerrar parcialmente com uma lista de nós válidos. Um cancelamento deve identificar efeitos já iniciados.

| Transição excepcional | Como reproduzir com dados de teste | Comportamento que permite retomar |
|---|---|---|
| Espera → pronto | Produzir B com atraso enquanto A já terminou. | O dependente de ambas aguarda. A pode participar de outro nó que dependa apenas dela. |
| Executando → saída inválida | Fazer o adaptador devolver tabela sem unidade obrigatória. | Guardar requisito reprovado. Fazer uma correção delimitada dentro do prazo, se prevista. Preservar os ramos aceitos. |
| Executando → reconciliação | Interromper o trabalhador depois de uma gravação e antes da resposta. | Congelar a reserva e consultar estado do efeito e dos processos. Expirar o prazo impede uma confirmação tardia. A ocupação física da GPU requer verificação separada. |
| Executando → cancelamento | Cancelar depois da primeira leitura e antes da gravação. | Impedir novos despachos, propagar cancelamento a filhos e confirmar parada dos próprios processos. Registrar se algum adaptador chegou a iniciar um efeito. |
| Concluído → reavaliação | Editar uma das fontes depois da síntese. | Marcar a versão alterada e os descendentes dependentes como obsoletos. Manter ramos independentes que ainda satisfaçam versão, permissão e aceite. |
| Perfil → suspenso | Reproduzir falta de memória ou ausência do motor sob carga. | Preservar diagnóstico, suspender novos despachos na combinação, retornar ao perfil conhecido e exigir novo ensaio antes da promoção. |

### Escrever um rascunho e recuperar após queda

1. O controlador resolve pasta autorizada, nome, operação e versão de destino. O gerador fornece o conteúdo. O único escritor registra a intenção e a chave no banco antes de tocar no destino.
2. Gravar temporário no mesmo volume do destino, fechar e conferir bytes. Para arquivo novo, usar instalação que falhe se o nome já estiver ocupado. Para edição, exigir versão esperada e mecanismo de controle de concorrência do adaptador. Guardar as duas versões em caso de conflito.
3. Após instalar, ler o destino e comprovar a correspondência. Registrar recibo e liberar os dependentes na mesma atualização do estado do controlador. Entre gravar o arquivo e gravar o recibo existe uma janela de falha, pois arquivo e banco têm confirmações independentes.
4. Após queda, consultar pelo ID da tarefa e pela chave de efeito. Resultado correspondente com vínculo comprovado permite emitir o recibo recuperado. Ausência demonstrada permite reaplicar somente operação repetível. Divergência, sincronização em curso ou destino ilegível mantém o efeito em reconciliação. Repetir em pasta fictícia com os três resultados.

<a id="admissao-recursos"></a>

## Apêndice B · escolher o executor e reservar recursos

Antes do primeiro despacho, filtrar por função, formato, origem permitida e destino. Depois aplicar escolha manual ou catálogo qualificado, janela disponível, perfil de carga, custo e tempo de troca. Por último, conferir novamente a disponibilidade no host. O jogo pode ocupar mais VRAM entre a leitura do inventário e a carga real. O catálogo deve permitir auditar **por que um candidato foi descartado**.

| Tipo de trabalho | Reserva a contabilizar | Condição de convivência |
|---|---|---|
| Leitura de duas fontes locais independentes | Até duas vagas leves de entrada/saída no piloto | Pode sobrepor busca com inferência se o ramo que vai gerar já tiver as entradas dele. Limitar pool, tamanho de retorno e tempo. Medir bloqueio do escritor SQLite. |
| Geração textual 4B ou 9B, visão ou geração de imagem | Uma vaga pesada no perfil inicial. Somar pesos residentes, cache por sequência, buffers, projetores e memória de captura/desktop | O coordenador libera a vaga de inferência antes de aguardar um filho. Se o filho usa outro modelo, confirmar descarga da primeira combinação e folga física antes de carregar a próxima. |
| OCR em lote, embeddings, vídeo e conversão de formatos | Limite próprio de CPU, RAM e eventualmente GPU | Fazer um lote pequeno isolado antes de combinar com geração ou streaming. Uma operação assíncrona ainda pode usar todos os núcleos do PC. |
| Escrita em nota ou configuração | Um escritor por destino lógico, conferência da versão e recibo | Leituras de outras notas podem prosseguir. A segunda escrita no mesmo destino aguarda e revalida a versão que estava prevista. |
| Executor Dell ou provedor externo | Identidade, concessão para os dados, estado da rede, prazo e custo próprios | Pode executar em paralelo se for elegível. A indisponibilidade não habilita outro provedor automaticamente. Consultar o estado no destino quando a resposta se perder. |

**Ordem de admissão no piloto.** Registrar nós prontos → comprovar limites de tarefa e sessão → obter as reservas na mesma transação → confirmar a situação no motor → iniciar → liberar ao comprovar término. Manter ordem de chegada entre pedidos comparáveis e alternar sessões para impedir espera indefinida. Cancelamento e liberação têm prioridade. Agrupar duas tarefas de um mesmo modelo para aproveitar os pesos já carregados somente quando a espera das demais continuar limitada. A soma de chamadas enviadas à API não mede quantas gerações realmente ocorreram em paralelo.

**Exemplo reproduzível.** A nota A registra 10 GB decimais e a nota B, 10 GiB. A pessoa solicita comparar as medidas e preparar um rascunho. O cálculo esperado é **B menos A = 737.418.240 bytes**, pois B representa 10.737.418.240 bytes. Cada ficha deve conservar origem, versão, unidade e condição de medição.

| Nó | Esperar por | Produto e prova |
|---|---|---|
| Ler A e ler B | Permissão de leitura para cada fonte | Duas passagens identificáveis. Começar as leituras juntas quando as duas vagas leves estiverem disponíveis. |
| Extrair ficha A e extrair ficha B | Passagem correspondente | Valor, unidade, versão e citação. Uma inferência pode começar enquanto a outra leitura ainda ocorre. Se ambas as extrações forem simples, comparar com extração determinística. |
| Calcular | Duas fichas validadas | Converter para bytes em CPU e subtrair na ordem declarada. Uma unidade ausente invalida a conclusão numérica. |
| Sintetizar | Fichas, trechos e cálculo | Explicar o resultado com duas citações que sustentem as unidades. Verificar a consistência do texto com o número calculado. |
| Entregar | Conteúdo validado e perfil vigente | No Restrito, exibir prévia. Em Amplo delimitado, gravar somente no destino permitido e conferir o recibo. Planejamento entrega o plano e seus aceites. |

Se a nota B mudar, reabrir B e refazer sua ficha, o cálculo, a síntese e a validação. Um rascunho já existente mantém identidade e versão até uma nova operação autorizada. Na comparação entre soluções, testar também uma chamada única com as duas notas curtas. Escolher mais especialistas só quando houver ganho medido de qualidade ou de tempo.

**Qualificar especialidades por saída.** Para texto digital com tabelas, exigir página, cabeçalho, coluna, unidade e nota de rodapé em cada célula crítica. Para OCR, conservar região, ordem de leitura e incerteza em vírgulas decimais. Para visão, fixar o projetor correspondente aos pesos e confrontar a legenda com a imagem. Para transcrição, registrar segmentos e instantes de termos incertos. Para TTS, verificar se nomes e números foram ouvidos corretamente. A ficha de mídia guarda duração, codec ou geometria, consumo, encerramento e licença. Uma descrição plausível da imagem, do áudio ou da malha recebe aceite depois de abrir o artefato correspondente no cliente.

<a id="calibracao-contexto"></a>

## Apêndice C · orçamento de chamada, trabalho acumulado e cobertura

**C1. Calibrar por combinação.** Identificar artefato, revisão, motor, tokenizador, template de conversa, limite por sequência e modalidade. Aplicar o template ao pedido já composto com instruções, papéis, separadores, esquemas e prefixo de geração. Contar a sequência resultante. Um teto por servidor pode ser repartido entre sequências. Para imagens, áudio, embeddings e reranqueamento, usar as unidades e os limites reais do respectivo adaptador. O reranqueador precisa acomodar a pergunta e a passagem no mesmo par.

| Janela por sequência, exemplo | Reserva de saída | Margem | Entrada máxima |
|---:|---:|---:|---:|
| 4.096 | 512 | 256 | 3.328 |
| 8.192 | 1.024 | 512 | 6.656 |
| 16.384 | 2.048 | 1.024 | 13.312 |

**C2. Montar uma entrada verificável.** Em 4.096, uma alocação ilustrativa é 576 para instruções e moldura, 320 para ferramentas, 256 para o pedido, 384 para estado e restrições, 1.536 para duas passagens e 256 para resultados parciais aceitos. Total de entrada 3.328. Se a saída mínima subir de 512 para 900, a entrada terá de cair 388 tokens. Cortar exemplos repetidos ou dividir a entrega por seção. Preservar restrições, negações, anotações de medida e as duas evidências da comparação. Recontar a entrada final antes do despacho.

**C3. Medir o que o motor fez.** Registrar tokens previstos e observados, motivo de término, truncamento, tempo de processamento e saída útil. Começar com os casos de limite exato e de uma unidade acima dele. Se o motor truncar silenciosamente ou relatar uso divergente sem causa conhecida, suspender a rota automática para aquela classe. Sem contador oficial, o piloto precisa demonstrar uma estimativa superior conservadora para os tipos de entrada pretendidos.

**C4. Dividir o orçamento total antes do paralelismo.** Para um exemplo de 8.000 tokens de trabalho acumulado, reservar 2.500 para cada um de dois ramos, 2.000 para síntese, 500 para conferência e 500 para eventual correção. A reserva de cada ramo abrange suas entradas e gerações. Registrar atomicamente o comprometimento das parcelas. Se um ramo usar 1.800, seus 700 não utilizados voltam ao saldo ao confirmar o consumo. Se o consumo for desconhecido, manter a incerteza visível antes de admitir mais trabalho. Cada chamada ainda precisa caber em sua própria janela e no recurso físico disponível.

**C5. Controlar a extensão dos registros.** Metas iniciais de leitura são 120–300 tokens por ficha de tarefa, 250–500 por passagem e 100–300 para o retorno estruturado de um especialista, além das citações necessárias. O cartão do projeto tem meta de 300–600. Ajustar pelos testes do tokenizador e da tarefa. Preservar cabeçalhos de tabela, contexto de negações e versões. Em um pacote de 3.328 tokens, duas skills de 1.200 deixam 928 para todo o resto. Preferir carregar apenas a parte necessária da skill.

**C6. Revisar um documento inteiro.** Congelar a versão do conjunto a revisar. Enumerar capítulos, anexos e tabelas. Para cada unidade registrar examinada, indisponível, restrita, duplicada ou pendente com motivo. Produzir fichas parciais com citações, reabrir a origem de divergências, montar o integral fora do modelo e conferir a cobertura por ID. Um resultado importante ausente impede declarar revisão completa. Repetir apenas a faixa que mudou e seus dependentes quando for criada uma nova edição.

**C7. Retomar após compactação.** Salvar a última unidade validada, objetivo, restrições, referências versionadas, contradições, autorização e efeitos sem recibo. Ao trocar de modelo, reabrir a evidência pertinente e recontar o pacote com o novo template. Quando houver vários resumos sucessivos, recompor o cartão a partir das decisões e dos originais verificados. Um prefixo em cache ainda ocupa espaço lógico na janela. A revogação bloqueia o reaproveitamento do prefixo no escopo afetado.

<a id="ensaio-acervo"></a>

## Apêndice D · ingerir, recuperar e restaurar memória local

| Ficha | Execução em material fictício | Evidência para aceitar |
|---|---|---|
| Dado 1 · inventário | Criar dois projetos com notas de títulos iguais, uma conversa editada, um arquivo renomeado, uma cópia duplicada e referência a um anexo ausente. Identificar cada origem e sua versão no manifesto privado. | A contagem separa fonte, versão e ocorrência. Um anexo ausente permanece localizável como pendência. |
| Dado 2 · recorte | Segmentar por mensagem, seção ou página. Dividir blocos longos preservando as unidades acima. Manter localização e sobreposição rastreáveis. | Reabrir o recorte no original, inclusive com acentos. Cabeçalho e célula, ou negação e afirmação, continuam interpretáveis juntos. |
| Dado 3 · índice incremental | Publicar geração completa após validar referências e permissões. Reimportar o mesmo lote e simular parada na metade do próximo. | Reimportação idêntica não gera trecho duplicado. Consultas veem a última geração válida. A retomada conhece o último lote aceito. |
| Dado 4 · pesquisa | Avaliar FTS5 em frases exatas, nomes, acentos, flexões, paráfrases e pergunta sem resposta. Na mesma amostra, comparar a busca com embeddings e, depois, reordenação se houver motivo. | Medir passagens elegíveis corretas entre os primeiros resultados, precisão das citações, tempo frio/quente e tokens enviados. Preservar busca textual funcional quando falhar o componente opcional. |
| Dado 5 · autorização | Aquecer a busca em B, depois consultar A pelo mesmo título. Autorizar uma leitura delimitada de B e, em outra tentativa, revogar a autorização antes da entrega. | Sem acesso, A não recebe título, contagem, trecho ou confirmação de existência de B. Com acesso, aparece a origem permitida. Revogação impede reutilização em cache, nó em fila e resposta tardia. |
| Dado 6 · versões e conflitos | Modificar a unidade numa nota. Preservar afirmação original, data, nova versão e relação, como correção ou divergência. | Um resumo que usou a antiga é invalidado quando necessário. Duplicatas da mesma origem não contam como corroboração independente. |
| Dado 7 · restauração | Restaurar banco e originais de uma amostra em área distinta. Aplicar exclusões e revogações vigentes, depois reindexar. | Uma informação removida após o snapshot permanece indisponível. Uma concessão temporária, uma fila executável e um cache antigos precisam de revalidação antes do uso. |

**Ordem da consulta.** Resolver identidade, projetos e concessões vigentes antes de obter candidatos, sugestões ou contagens. Uma separação inicial de índices por projeto simplifica o teste. Ao usar embeddings, fixar modelo, dimensão e versão. Para combinar busca textual e semântica, fundir posições após escopo e deduplicação. Comparar as listas no mesmo conjunto de perguntas e com o mesmo teto de trechos. Se a passagem correta nunca foi selecionada, o erro está na recuperação. Se apareceu e o texto final distorceu a citação, investigar montagem e geração.

**Chave de cache e revogação.** Incluir projeto, identidade autorizada, escopo, geração de política, concessão e validade, revisão da fonte e do índice, consulta e combinação do modelo quando aplicável. Conferir antes da busca, antes de despachar e antes de entregar. Registrar o que já foi entregue sem reintroduzir conteúdo depois da revogação. Para um pedido de consulta cruzada de A a B, um link encontrado para C continua exigindo seu próprio escopo.

**Recuperar após perda.** Índice perdido e originais íntegros permitem reconstrução pelo manifesto. Originais perdidos exigem restauração de cópia independente. Se o material restaurado for anterior a uma exclusão, o registro atual de bloqueios deve ser preservado em cobertura separada. Conferir integridade, escopos e amostras antes de liberar a busca. Cada cópia no Drive, telefone ou NAS tem estado e política de retenção próprios. A proteção contra falha física do disco depende de um destino independente cuja restauração tenha passado.

<a id="promocao-orquestracao"></a>

## Apêndice E · qualificar o automático e investigar regressões

1. **Simulação.** Usar adaptadores fictícios e relógio controlado. Provocar fila cheia, dependência pendente, cancelamento, expiração da concessão e interrupção entre escrita e recibo. Comparar o registro efetivo com a transição esperada da ficha A. Uma recusa precisa indicar a causa.
2. **Modo sombra.** Uma pessoa escolhe a rota. O seletor registra o que teria escolhido e a justificativa, sem reservar GPU nem iniciar tarefa. Classificar divergências com um gabarito, distinguindo preferência da pessoa, erro e caso sem evidência.
3. **Manual e assistido.** Fixar 4B e depois 9B. Testar aceitar sugestão, escolher outra e recusar. Verificar modelo efetivamente carregado, uso de ferramentas e encerramento. Cruzar os cinco modos com Restrito e Amplo delimitado nas classes de texto candidatas.
4. **Automático de ensaio.** Usar apenas combinações aprovadas e casos reservados que o ajuste inicial não viu. Incluir operação sem Internet, GPU ocupada, modelo em falta, resposta inválida, retorno após revogação e uma escrita que perdeu recibo. Um componente opcional indisponível permite resultado parcial quando a ficha prevê isso.
5. **Comparação serial e sobreposta.** Alternar pares A/B e B/A com mesmos modelos, entradas e gabaritos. Medir separadamente partida fria e quente, inclusive o estado do cache de disco, intervalo do clique ao resultado verificado, tempo em fila, qualidade, primeiro resultado útil, RAM/VRAM e tempo para liberar a GPU. Incluir três pares iniciais por condição para identificar falhas de funcionamento.
6. **Interpretar as medições.** Para decisão baseada em p95, o plano propõe acumular pelo menos 100 observações por alternativa e condição em rodadas separadas. Ordenar durações e usar a posição arredondada para cima de 0,95 × N. Informar também todas as tentativas, falhas e exclusões justificadas. Três pares funcionais ainda deixam a cauda da distribuição incerta.
7. **Promover por classe.** Critérios iniciais propostos para a sobreposição: mediana de conclusão pelo menos 10% menor, p95 até 10% acima da referência, qualidade aprovada, zero violações de autorização, zero gravações duplicadas e encerramento íntegro. Um especialista mais lento pode ser qualificado para um perfil de qualidade se houver ganho verificado e custo aceito. Preservar a rota serial diante de empate ou medições inconclusivas.
8. **Reverter e entregar o diagnóstico.** Diante de mudança de memória disponível, erro de driver, efeito desconhecido ou conflito com jogo, suspender novos despachos. Restaurar a revisão funcional do catálogo, validar uma conversa curta em seleção manual e conferir os processos. Registrar combinação, condição, primeiro desvio, teste que distingue as causas, resultado e próxima ação.

| Sinal observado | Medição que localiza a falha |
|---|---|
| “Dois especialistas rodando”, mas nenhuma economia | Confrontar horários de reserva e execução no motor. Medir esperas e troca de pesos. Duas solicitações em fila interna podem estar processando uma de cada vez. |
| Perda de fluidez no jogo | Comparar a mesma cena sem IA e com a carga autorizada. Separar tempo de geração, captura e estatísticas de recepção e decodificação no cliente. |
| Citação do estudo errado | Conferir escopo e versão do índice, trecho selecionado, unidade preservada e entrada realmente entregue ao gerador. Corrigir a primeira fronteira em que a evidência mudou. |
| Pausa exibida, memória continua ocupada | Consultar modelo residente e proprietário do processo. Distinguir liberação da vaga lógica, encerramento da inferência e descarga dos pesos. |
| Texto completo, arquivo ausente | Comparar saída de validação, intenção persistida, operação permitida e consulta ao destino. Admitir outro despacho somente após reconciliar o último efeito. |
