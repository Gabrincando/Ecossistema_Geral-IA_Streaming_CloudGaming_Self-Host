# Projeto do outro computador · mestre do Dell Inspiron 5458

**Objetivo.** Deixar o notebook disponível em casa como servidor leve, armazenamento de arquivos na rede (NAS), emissor de Wake-on-LAN e cliente de IA e streaming. Na sala, a primeira opção de mídia a qualificar é abrir o Kodi no próprio Dell, entrar no JellyCon e assistir pela HDMI à biblioteca do NAS com o desktop desligado. Para jogos e área estendida, o Dell continua recebendo imagem e áudio do desktop pela rede.

**Estado desta edição.** O planejamento está consolidado. O modelo do Dell, o destino na TV AOC T2965MS e a intenção de usar controles Dobe compatíveis com DualShock 4 vêm do histórico. O streaming pelo iPhone funcionou em uma rodada anterior. Faltam inventário direto, ensaio de distribuição Linux e teste físico de cada serviço no Dell. Memória, GPU, disco, saúde da bateria, consumo e velocidades de rede ou decodificação continuam desconhecidos nesta unidade. Os exemplos deste documento são critérios de teste.

**Para retomar.** Um operador com o Dell em mãos pode começar pelo inventário em leitura. Para qualquer ação no Windows pelo executor, a primeira condição é W01, que devolve a identidade da máquina e o ID do pedido. W02 permite o inventário em leitura após essa correspondência. Um serviço iniciado no Linux e um modelo escolhido no Codex têm permissões independentes. [Mestre do PC principal](PC-PRINCIPAL.md) · [Guardrails da arquitetura](GUARDRAILS.md) · [Registro das edições finais](REGISTRO.md)

**Decisão técnica.** A primeira distribuição escolhida é Debian 13 Stable amd64 com Xfce. O Dell manterá os arquivos, a busca textual, a fila, o painel e o emissor de despertar mesmo quando o desktop estiver suspenso. O desktop executará toda inferência. O primeiro passo físico é **D01.01**, confirmar a identidade e a arquitetura da unidade.

## Acesso rápido

| Objetivo | Consultar |
|---|---|
| Identificar a unidade e escolher o Linux | [Distro, alternativas e inventário](#distro) |
| Saber onde cada programa roda | [Arquitetura e configuração de referência](#arquitetura) |
| Encontrar qualquer etapa ou dependência | [Roteiro D01–D14](#roteiro) |
| Executar inventário, live ou instalação piloto | [Fichas D01.01–D04.10](#fichas) |
| Qualificar NAS, backups, WoL ou segunda tela | [Operação e recuperação](#operacao) |
| Assistir pelo JellyCon na TV e continuar no iPhone | [Jellyfin no NAS · fichas JF01–JF08](#jellyfin) |
| Testar acesso à IA com o desktop suspenso | [Painel e fila](#painel) |
| Decidir se a distro foi aprovada | [Critérios de promoção](#promocao) |
| Parar uma operação, tratar falha e guardar evidência | [Guardrails, registros e continuidade](#guardrails-dell) |

<a id="distro"></a>

## Distribuição, alternativas e equipamento

| O que sabemos | Consequência para o projeto |
|---|---|
| Você identificou o equipamento como **Dell Inspiron 5458 com Windows 11** e confirmou que ele pode ser dedicado. | Preservar o Windows e os dados durante a avaliação. Registrar o procedimento de recuperação antes de considerar instalação em disco. |
| O manual da família informa **Ethernet 10/100 Mb/s**, USB 3.0, saída HDMI de áudio e vídeo, dois slots DDR3L e um compartimento interno de 2,5 polegadas. | Medir a conexão negociada e a vazão real. Prever armazenamento externo para expansão e uma cópia independente para recuperação. |
| CPU, RAM instalada, GPU, disco, saúde da bateria e capacidade livre desta unidade ainda precisam de inventário. | Os **32 GiB de RAM e a RTX 4060 Ti pertencem ao desktop**. O dimensionamento do servidor partirá das medições do Dell. |
| A TV planejada é a **AOC T2965MS**. O histórico registra painel de 1366 × 768 e controles Dobe usados na experiência atual. | Conferir os modos efetivamente anunciados por HDMI, o áudio e os comandos na unidade real. |
| O acesso ao desktop pelo iPhone já teve confirmação histórica em Wi-Fi e dados móveis. O conjunto Dell–TV ainda aguarda teste. | Usar o iPhone como referência de regressão. Dar ao Dell identidade, pareamento e evidência próprios. |

O manual do fabricante descreve as configurações oferecidas para a família. O inventário de D01 determinará quais estão presentes nesta unidade. [Manual oficial do Dell Inspiron 14-5458](https://dl.dell.com/manuals/all-products/esuprt_laptop/esuprt_inspiron_laptop/inspiron-14-5458-laptop_reference%20guide_en-us.pdf)

O Dell terá **dois ciclos de uso diferentes**. Como servidor, pode passar o dia com a tampa fechada e sem sessão gráfica aberta. O desktop principal pode estar suspenso, mas os arquivos e o botão para despertá-lo precisam continuar disponíveis. Como terminal, o Dell precisa abrir a interface da Oliv’IA, exibir uma segunda área de trabalho ou reproduzir jogos na TV. Uma distribuição que seja excelente em apenas um desses ciclos resolve metade do problema.

| Opção | Onde ela se encaixa | O que decidirá seu uso |
|---|---|---|
| **Debian 13 Stable + Xfce** | Base estável para Samba, restic, SQLite FTS5, painel Python e serviços `systemd`. O Xfce acrescenta a sessão gráfica para o uso local. Há mídia Live oficial dessa edição. | Primeira escolha. A página do Debian informa suporte regular até **9 de agosto de 2028** e LTS até **30 de junho de 2030**, com cobertura reduzida durante o LTS. Registrar a cobertura dos pacotes efetivamente usados e acompanhar os componentes obtidos fora do Debian. [Ciclo do Debian 13](https://www.debian.org/releases/trixie/) · [Imagens Live](https://www.debian.org/CD/live/) |
| **Xubuntu 26.04 LTS Desktop amd64** | Mantém Xfce e o ecossistema APT. Oferece uma segunda combinação de kernel, firmware, bibliotecas e integração gráfica para testar uma falha reproduzida no Debian. | Escolher se resolver uma falha essencial nas mesmas condições e passar em NAS, reinício e recuperação. O projeto Xubuntu informa fim de suporte em **26 de abril de 2029**. [Xubuntu 26.04](https://xubuntu.org/release/26.04/) |
| **Linux Mint 22.3 Xfce 64 bits** | Oferece ferramentas gráficas familiares para atualizações e administração cotidiana. Pode ser vantajoso se você passar a usar o Dell com frequência como computador pessoal. Há espelhos brasileiros para baixar a imagem. | Testar se houver um problema concreto de operação gráfica ou compatibilidade que as duas primeiras opções não resolveram. A série 22.x consultada tem suporte até **abril de 2029**. [Edição Xfce](https://linuxmint.com/edition.php?id=327) · [Versões e suporte](https://linuxmint.com/download_all.php) |
| **OpenMediaVault** | Faz sentido se o Dell passar a ser principalmente um NAS administrado pela rede e outro aparelho assumir TV e segunda tela. | Reabrir a decisão se esse papel mudar. Hoje, armazenamento, cliente HDMI e interface local são requisitos do mesmo equipamento. A disposição de discos também precisa ser considerada nesse notebook. [Requisitos do OpenMediaVault](https://docs.openmediavault.org/en/stable/prerequisites.html) |
| **Debian sem ambiente gráfico, TrueNAS ou Proxmox VE** | Debian sem interface serviria a um equipamento exclusivamente servidor. TrueNAS merece avaliação em hardware destinado a armazenamento. Proxmox ganha utilidade quando existem serviços que realmente precisam de máquinas virtuais independentes. | Guardar como alternativas de arquitetura. Para este Dell, essas opções deixariam por resolver a sessão gráfica local ou acrescentariam administração de discos, memória e dispositivos virtuais sem uma necessidade já demonstrada. |

O Windows 11 relatado no Dell será a **referência de recuperação e comparação**. Se a TV ficar sem áudio nas duas distribuições Linux, saber se o mesmo cabo, entrada e TV funcionam na instalação existente economiza horas de diagnóstico.

O motivo determinante a favor do Debian é a combinação de papéis. A Oliv’IA precisa que o notebook continue útil com a sessão gráfica fechada, possa ser reconstruído com pacotes e configurações documentados e ainda funcione como cliente audiovisual. **O Dell não executará modelos, embeddings, OCR por modelo ou inferência de contingência.** A distribuição será escolhida pela qualidade como servidor e terminal. A IA continuará no desktop.

Se o Linux falhar no vídeo, HDMI, controle ou energia, recuperar e comparar com o Windows existente ajuda a isolar onde surgiu o defeito. Antes de considerar manter o Windows como servidor permanente, verificar edição, atualizações e compatibilidade da instalação.

<a id="arquitetura"></a>

## Arquitetura e configuração de referência

| Função | Onde roda | Comportamento esperado |
|---|---|---|
| NAS | **Dell**, com Samba e SMB moderno | Desktop e dispositivos autorizados acessam as pastas correspondentes ao seu perfil. O Dell continua servindo os próprios arquivos com o desktop suspenso. |
| Pesquisa | **Dell**, com SQLite FTS5 | Pesquisa textual em documentos permitidos e indexados no Dell. Embeddings, OCR com modelo, reranqueamento neural e síntese são encaminhados ao desktop quando necessários. |
| Painel e fila | **Dell**, com serviço Python, interface web leve e banco local | O usuário vê a disponibilidade das máquinas, registra pedidos, acompanha a execução e encontra os resultados. A fila sobrevive ao fechamento do navegador e ao reinício do Dell. |
| IA e orquestração | **Desktop**, usando o controlador, Hermes, modelos, ferramentas e permissões da Oliv’IA | Os modos Planejamento, Pensamento, Crítica, Elogio e Decisão usam a mesma arquitetura do projeto principal. O Dell encaminha a intenção e apresenta o resultado. |
| Wake-on-LAN | **Dell**, com UpSnap, e placa de rede do desktop preparada para despertar | O Dell recebe o pedido autenticado e emite o sinal na rede doméstica. O painel verifica separadamente se o desktop acordou e se a aplicação ficou pronta. |
| Mídia da casa · piloto Jellyfin | **Dell**, com Jellyfin Server e volume de mídia local | O servidor guarda catálogo e progresso. O Kodi local do Dell abre o complemento JellyCon e entrega imagem e som à TV; o iPhone poderá retomar o mesmo item com a mesma conta. |
| Jogos, Playnite e captura | **Desktop**, com Kodi no Windows, Playnite e Sunshine | O desktop executa o jogo ou aplicativo. O Dell usa Moonlight para receber imagem e áudio e devolver os comandos. O Kodi do Windows também pode consultar a biblioteca do Dell. |
| Monitor adicional | **Desktop** cria ou reconhece a segunda saída de vídeo. **Dell** exibe essa saída | Você consegue mover uma janela do monitor físico do desktop para uma área diferente exibida no notebook ou na TV. |
| Backup | Ferramenta no equipamento de origem, repositório no **Dell** ou em destino independente conforme o conjunto | O Dell recebe backups escolhidos do desktop. Os dados cujo original está no Dell têm seu próprio destino de recuperação. |
| Acesso privado | Tailscale nos dispositivos autorizados, LAN para os serviços locais | O acesso remoto usa a rede privada. SMB, painel administrativo e serviço de despertar terão acesso delimitado por dispositivo e função. |

**Exemplo completo.** Você abre o painel no Dell enquanto o desktop dorme e pede “compare estas duas notas e produza um rascunho”. O Dell consegue localizar as notas autorizadas e guardar o pedido. O painel informa que a comparação precisa do desktop. Depois do despertar conforme a autorização vigente, o controlador do desktop recebe a tarefa, executa o modelo e devolve um recibo e a referência ao rascunho. Se a conexão cair após a gravação, o painel consulta esse recibo antes de oferecer uma nova tentativa.

O serviço do Dell será dono da **fila de encaminhamento**. O controlador do desktop continuará dono da **execução, das permissões e dos efeitos das ferramentas**. Os dois usam o mesmo identificador de operação. Cada banco SQLite permanece no disco local do respectivo serviço. Os arquivos compartilhados e as mensagens de integração atravessam a rede por interfaces explícitas.

| Componente | Escolha para o piloto |
|---|---|
| Sistema | Debian 13 Stable amd64. Usar a atualização pontual oficial vigente ao preparar a mídia. Registrar versão exata da ISO, assinatura, hash e data. |
| Interface | Xfce, navegador e Moonlight Qt. No piloto de mídia, acrescentar Kodi local com JellyCon. Configurar idioma, teclado e acessibilidade conforme o equipamento realmente utilizado. |
| Serviços permanentes | Samba, painel da Oliv’IA, fila local, busca textual FTS5, rotina de backup e emissor de Wake-on-LAN. O candidato Jellyfin inicia como serviço independente do Xfce no piloto e passa a permanente após JF08. |
| Pacotes | Preferir os repositórios estáveis da distribuição. Para Moonlight, usar o canal indicado pelo projeto para a distribuição e registrar versão do aplicativo e do runtime. Tailscale e UpSnap também terão origem e atualização próprias registradas. [Moonlight Qt](https://github.com/moonlight-stream/moonlight-qt#downloads) |
| Dados | Sistema, estado de aplicações, compartilhamentos e repositórios de backup com funções e permissões distintas. SQLite ativo no disco local do serviço. O disco de dados deverá ser identificado de forma estável antes de compartilhar ou executar backup. |
| Rede | Ethernet no primeiro ensaio. A interface integrada da família 5458 é **10/100 Mb/s**. Medir a velocidade negociada antes de atribuir lentidão à distribuição. USB 3.0 com adaptador gigabit permanece como expansão condicionada à medição. [Manual do Dell](https://dl.dell.com/manuals/all-products/esuprt_laptop/esuprt_inspiron_laptop/inspiron-14-5458-laptop_reference%20guide_en-us.pdf) |
| Acesso à IA | O painel no Dell registra o pedido. O desktop identifica a tarefa, aplica as permissões, executa os modelos e devolve o resultado. Com o desktop dormindo, o Dell mantém arquivos, pesquisa textual, estado e fila. |

Não há medição atual de RAM, CPU, GPU, saúde do disco ou bateria desta unidade. O manual descreve variantes do 5458. Por isso, **a ficha do modelo de notebook e a ficha do exemplar que você possui terão campos separados**. Esse cuidado é particularmente importante para a decodificação de vídeo.

<a id="roteiro"></a>

## Roteiro completo D01–D14

Os IDs `D01` a `D14` pertencem ao Dell. As referências `E` e `W` continuam pertencendo ao projeto geral. Cada ficha registrará máquina, objetivo, pré-requisitos, ação, resultado esperado, parada, reversão, evidência e próximo passo.

| Etapa | Passos de execução | Critério de aceite |
|---|---|---|
| **D01 · Identificar a unidade** | 1. Confirmar modelo e sistema. 2. Registrar CPU, RAM, GPU e disco físico. 3. Medir espaço e consultar saúde disponível. 4. Identificar portas, velocidade de rede, carregador, bateria e comportamento da tampa. | Inventário datado que distingue medições locais de especificações do fabricante. O relatório portátil usa nomes lógicos para os dispositivos. |
| **D02 · Preparar recuperação** | 1. Identificar arquivos, programas e configurações a preservar. 2. Obter destino independente. 3. Fazer a cópia. 4. Restaurar uma amostra em outro local. 5. Preparar e conferir o caminho para recuperar o Windows completo, inclusive a chave de recuperação se houver criptografia. | A amostra abre e confere. O responsável sabe como voltar ao sistema anterior. A troca de sistema permanece condicionada à recuperação comprovada e à autorização da alteração do disco. |
| **D03 · Qualificar Debian sem instalar** | 1. Conferir a imagem oficial. 2. Iniciar a sessão Live. 3. Testar Ethernet, Wi-Fi, USB e armazenamento de teste. 4. Testar tela interna, HDMI, áudio, controle e vídeo H.264. 5. Registrar suspensão, retomada e temperatura observável. | A tabela por periférico mostra aprovado, parcial ou reprovado. Uma falha essencial conserva o Windows disponível enquanto se investiga a causa. |
| **D04 · Instalar a base dedicada** | 1. Aplicar a escolha aprovada de disco. 2. Instalar Debian e Xfce. 3. Criar usuário cotidiano e administração separada. 4. Atualizar. 5. Verificar rede, hora, logs e reinicialização. 6. Configurar os serviços necessários para iniciar antes do login gráfico. | Após reiniciar e antes de abrir a área de trabalho, os serviços básicos respondem. A sessão gráfica consegue abrir depois sem interrompê-los. |
| **D05 · Estabelecer rede e energia** | 1. Preferir Ethernet no piloto. 2. Registrar velocidade negociada. 3. Testar LAN e acesso privado separadamente. 4. Configurar e testar a política de tampa ligada à tomada. 5. Verificar o comportamento em bateria e retorno da energia. | Fechar a tampa na condição prevista mantém os serviços. Uma queda de WAN, uma suspensão do Dell e uma queda de energia produzem estados distinguíveis. A permanência diária depende do ensaio de alimentação, ventilação e estabilidade. |
| **D06 · Implantar o NAS mínimo** | 1. Identificar o volume pelo identificador estável. 2. Criar compartilhamentos de teste. 3. Atribuir leitura e escrita por função. 4. Copiar, abrir, renomear e restaurar arquivos fictícios. 5. Repetir com usuário de leitura e usuário sem acesso. 6. Testar ausência do volume. | Conteúdo e permissões conferem após reinício. Se o volume estiver ausente, o serviço sinaliza indisponibilidade e evita gravar acidentalmente no disco do sistema. |
| **D07 · Implantar backup e restauração** | 1. Separar dados do desktop e dados originados no Dell. 2. Criar repositório de teste com restic. 3. Guardar a chave de recuperação fora do equipamento protegido. 4. Produzir duas versões de uma amostra. 5. Restaurar a anterior em pasta separada. 6. Conferir conteúdo, abertura e duração. | Uma versão antiga é recuperada sem alterar o original. Há caminho documentado para perda do disco do Dell e para perda do desktop. |
| **D08 · Acordar o desktop** | 1. Confirmar acesso com o desktop acordado. 2. Qualificar o estado de suspensão e a interface Ethernet do desktop. 3. Cadastrar manualmente o alvo no UpSnap. 4. Testar o despertar na LAN. 5. Testar iPhone em dados móveis → Tailscale → Dell → desktop. 6. Verificar retorno da IA e do Sunshine separadamente. | Há evidência de pedido recebido, sinal emitido, sistema retomado e aplicação pronta. O painel identifica o primeiro ponto que falhou. |
| **D09 · Integrar pesquisa, fila e IA** | 1. Indexar apenas uma coleção fictícia. 2. Buscar e abrir a passagem de origem. 3. Registrar pedido com o desktop dormindo. 4. Despertar conforme a política da sessão. 5. Conferir identidade e versão do executor. 6. Entregar a tarefa. 7. Receber resultado, testar cancelamento e reconciliar resposta perdida. | A busca textual funciona no Dell. A geração ocorre no desktop identificado. O rascunho final tem um efeito verificável, inclusive após interrupção. |
| **D10 · Qualificar streaming para o Dell e a TV** | 1. Parear o Dell. 2. Começar pela LAN. 3. Testar desktop, jogo com movimento e vídeo com fala. 4. Conferir HDMI, áudio e controle. 5. Sair de Kodi/Playnite e voltar à interface correta. 6. Revalidar o iPhone. | Imagem legível, áudio contínuo, uma ação por pressão e retorno correto ao desktop. Registrar duração, perdas e atraso observável. |
| **D11 · Entregar segunda tela independente** | 1. Inventariar saídas do desktop. 2. Usar saída adicional existente ou qualificar uma saída virtual compatível. 3. Selecionar **Estender** no Windows. 4. Selecionar no Sunshine a saída destinada ao Dell. 5. Mover uma janela entre telas. 6. Encerrar a sessão e conferir o monitor principal. | O monitor físico exibe A enquanto o Dell exibe B. A janela atravessa a fronteira entre ambos. O monitor local permanece utilizável e recupera a configuração prevista ao sair. |
| **D12 · Medir convivência sob carga** | 1. Medir cópia de rede isolada. 2. Repetir com Moonlight. 3. Acrescentar backup e depois pesquisa, um por vez. 4. Registrar vazão, perdas de quadros, áudio, fila e temperatura quando disponível. 5. Testar pausa e retomada do backup. | O perfil escolhido permite usar o Dell na sala e mantém as cópias íntegras. Se houver disputa, o agendamento do backup é ajustado com base na medição. |
| **D13 · Refinar a experiência de uso** | 1. Observar os percursos reais. 2. Simplificar a página inicial. 3. Dar destaque a disponibilidade, espera e erro. 4. Adaptar navegação a teclado, controle e TV. 5. Testar com leitor novo. | A pessoa consegue localizar um arquivo, acordar o PC, pedir uma tarefa, mudar de modo de tela e voltar sem terminal. O acabamento visual entra depois de a função estar comprovada. |
| **D14 · Reproduzir e entregar** | 1. Fixar versões, configurações e fontes. 2. Restaurar a configuração numa área de ensaio. 3. Repetir os percursos essenciais a partir do mestre. 4. Registrar divergências. 5. Atualizar o vínculo com E18–E20, W01–W04 e E39. | Um segundo executor consegue reconstruir os serviços e localizar os testes sem consultar os chats. O documento identifica os passos que ainda exigem presença física. |

<a id="fichas"></a>

## Fichas detalhadas para qualificar hardware, distribuição e recuperação

### D01 — Inventariar o Dell e produzir uma referência

| ID | Ação | Evidência esperada |
|---|---|---|
| **D01.01** | Confirmar modelo, CPU e suporte a x86-64. | Identificação da unidade e arquitetura adequada à imagem amd64. |
| **D01.02** | Medir RAM instalada e disponível em repouso. | Valor real para interpretar o desempenho da sessão Live e da instalação. |
| **D01.03** | Identificar GPU integrada e eventual GPU dedicada. | Modelo e identificador de cada dispositivo presente. |
| **D01.04** | Identificar disco físico, interface, capacidade, espaço livre e saúde disponível. | Mapa que distingue o disco do Dell, mídias USB e unidades de rede. |
| **D01.05** | Registrar adaptadores Ethernet e Wi-Fi e velocidade negociada por cabo. | Referência de rede para repetir depois no Linux. |
| **D01.06** | Registrar modo de inicialização, criptografia e disponibilidade da recuperação do Windows. | Procedimento conhecido para retornar à instalação atual. |
| **D01.07** | Conectar a TV com o cabo e a entrada que serão usados nos testes. | Resolução anunciada, imagem e saída de áudio observadas no sistema atual. |
| **D01.08** | Testar o controle, a alimentação e o comportamento da tampa. | Registro separado de entrada, suspensão e energia. |

### D02 — Preparar recuperação e mídia de ensaio

1. **D02.01 — Listar os dados a preservar.** Incluir documentos, configurações, licenças e arquivos que só existam no Dell.
2. **D02.02 — Fazer a cópia independente.** Registrar destino e revisar o que entrou na cópia.
3. **D02.03 — Restaurar uma amostra em outra pasta.** Abrir os arquivos e conferir os dados recuperados.
4. **D02.04 — Preparar a recuperação do sistema.** Confirmar que a mídia de recuperação inicia e que a chave necessária está acessível, caso o disco seja criptografado.
5. **D02.05 — Baixar a ISO Debian Live Xfce amd64.** Registrar versão e origem oficial.
6. **D02.06 — Verificar a assinatura do arquivo de somas.** Conferir a chave usada conforme a orientação oficial do Debian.
7. **D02.07 — Comparar o hash da ISO com a soma autenticada.** Divergência reprova a mídia.
8. **D02.08 — Gravar somente no USB identificado para o ensaio.** Conferir dispositivo e capacidade antes da gravação. Iniciar pelo menu temporário de boot e escolher a sessão Live. [Verificação oficial de imagens Debian](https://www.debian.org/CD/verify)

### D03 — Testar o que realmente diferencia as distribuições

O Live serve para descobrir incompatibilidades antes de alterar o disco. A aprovação de serviços permanentes, permissões após reinício e recuperação de falha virá na instalação de ensaio.

| ID | Ensaio no Dell | Como interpretar |
|---|---|---|
| **D03.01** | Iniciar o Debian Live com a tela interna e o disco original preservado. | Registrar versão do kernel, sessão gráfica e se algum ajuste manual foi necessário para iniciar. |
| **D03.02** | Confirmar teclado, acentos, touchpad e portas USB utilizadas. | É possível operar localmente inclusive quando a rede estiver fora. |
| **D03.03** | Conectar por Ethernet e transferir um arquivo fictício conhecido. | Registrar tempo, velocidade negociada e integridade da cópia. |
| **D03.04** | Testar Wi-Fi separadamente, caso vá ser usado. | Registrar estabilidade e eventual firmware necessário. Uma diferença de Wi-Fi não invalida o resultado do cabo. |
| **D03.05** | Conectar a AOC por HDMI e reproduzir áudio estéreo. | Registrar resolução anunciada, bordas da imagem e saída de som. Desconectar e conferir o retorno à tela interna. |
| **D03.06** | Reproduzir um arquivo H.264 conhecido armazenado localmente. | Se já houver travamentos aqui, investigar o caminho de vídeo do Dell antes de analisar Sunshine ou a rede. |
| **D03.07** | Conferir o driver efetivamente carregado e as capacidades de decodificação disponíveis. | Se a GPU usar VA-API, guardar a saída relevante de `vainfo` e o perfil H.264 anunciado. O nome do driver ou o resultado dessa ferramenta, sozinho, ainda não comprova uso pelo Moonlight. |
| **D03.08** | Abrir Moonlight com o desktop acordado e usar a mesma cena por dez minutos. | Ponto de partida histórico: **H.264, 1280 × 720, 60 quadros/s, SDR, estéreo e cerca de 10 Mb/s**. Registrar quedas, atraso de decodificação quando disponível, áudio e controles. [Estatísticas do Moonlight](https://github.com/moonlight-stream/moonlight-docs/wiki/Frequently-Asked-Questions) |
| **D03.09** | Se houver falha em 60 quadros/s, repetir a mesma cena a 30, alterando apenas esse parâmetro. | Registrar os dois resultados. Uma sessão satisfatória a 30 demonstra esse perfil e deixa o objetivo de 60 identificado como pendente. |
| **D03.10** | Testar o controle Dobe no caminho real até o jogo ou aplicativo do desktop. | Uma pressão gera uma ação. O usuário consegue sair e voltar sem perder o controle da sessão. |
| **D03.11** | Testar a segunda tela com duas janelas identificáveis. | O Windows do **desktop** reconhece duas áreas. A janela A continua no monitor principal e a janela B aparece no Dell. Se ambas exibirem A, verificar a configuração **Estender** e a saída capturada pelo Sunshine antes de trocar a distro. |
| **D03.12** | Classificar cada falha por origem provável e fazer o teste de controle correspondente. | Separar boot, firmware, rede, decodificação local, saída HDMI, captura no desktop, TV e aplicativo. Resultado inconclusivo conserva essa classificação. |

### D04 — Validar a instalação como servidor

A sequência preferida é usar **uma unidade de ensaio separada**, quando disponível, preservando o Windows e conferindo também o destino da partição de inicialização. Se houver apenas o disco original, a fase Live ainda produz um diagnóstico útil. A mudança nesse disco exige recuperação demonstrada e autorização específica.

1. **D04.01 — Instalar a base selecionada** e registrar discos, partições, versão, kernel e pacotes adicionais.
2. **D04.02 — Criar contas separadas** para administração, uso cotidiano e serviços que lidam com dados.
3. **D04.03 — Iniciar sem entrar no Xfce.** De outro dispositivo autorizado, verificar NAS, painel e emissor de despertar.
4. **D04.04 — Testar permissões SMB.** Uma conta de escrita cria o arquivo fictício. Uma conta de leitura o abre. Uma conta sem acesso recebe recusa.
5. **D04.05 — Reiniciar e repetir D04.03–04.** Registrar quais serviços retornaram sozinhos e quais dependeram de intervenção.
6. **D04.06 — Testar a ausência do volume de dados.** O painel deve sinalizar indisponibilidade. Um backup agendado deve parar antes de preencher o disco do sistema por engano.
7. **D04.07 — Criar duas versões de uma amostra e restaurar a anterior.** Conferir conteúdo e abertura em local separado.
8. **D04.08 — Fechar a tampa com o notebook na tomada.** Verificar se NAS e WoL continuam disponíveis durante a condição de uso proposta. Registrar temperatura observável, ventilação e política em bateria separadamente.
9. **D04.09 — Aplicar uma atualização de ensaio.** Reiniciar e repetir a sequência curta de rede, SMB, áudio HDMI e Moonlight. Documentar como recuperar o último estado funcional se houver regressão.
10. **D04.10 — Registrar o esforço operacional.** Contar as intervenções manuais necessárias para voltar ao serviço. Esse número pesa na escolha do sistema que ficará funcionando em casa.

<a id="operacao"></a>

## Operação e recuperação

### NAS e backup

O primeiro uso será **compartilhar novos arquivos e receber cópias versionadas de conjuntos escolhidos**. O cofre ativo do Obsidian, a pasta já sincronizada pelo Drive, os modelos e o estado operacional do desktop conservam seus responsáveis atuais. Uma futura migração de um conjunto de trabalho terá inventário, cópia, validação e retorno próprios.

| Área lógica | Conteúdo e política |
|---|---|
| `compartilhado` | Arquivos de uso doméstico ou de projeto, com acesso por grupo e escrita delimitada. |
| `entregas` | Artefatos da Oliv’IA que o usuário decidiu disponibilizar no Dell. Cada entrega conserva ID, versão e origem. |
| `midia` | Arquivos de vídeo e legendas autorizados. Leitura pela conta do Jellyfin. A gestão dos originais e a cópia de recuperação são separadas da conta de reprodução. |
| `backups` | Repositórios versionados com contas próprias. O acesso cotidiano aos compartilhamentos não concede permissão para apagar históricos de backup. |
| `aplicacao` | Estado local do painel, fila, índice e configuração dos serviços. Os bancos ativos ficam fora das pastas SMB de uso geral. |
| `registros` | Saúde, testes, versões, falhas e restaurações. O mestre portátil incorpora resumos técnicos higienizados. |

**Limite físico importante:** uma conexão negociada a 100 Mb/s tem teto teórico de **12,5 MB/s** antes das perdas de protocolo. Transferir 100 GB decimais levaria pelo menos **2 h 13 min** mesmo no limite ideal. Isso influencia o horário do primeiro backup e o teste de streaming. Um adaptador Ethernet gigabit USB 3.0 entra como opção se a medição mostrar gargalo e o restante da rede comportar a melhoria. Capacidade dos discos, crescimento, retenção e tempo real de restauração serão medidos antes de decidir compras.

Para um banco SQLite, a rotina produzirá uma cópia consistente pela aplicação ou pela API de backup. O ensaio de recuperação abrirá a cópia e executará uma consulta conhecida. Para arquivos normais, comparar tamanho, conteúdo e hash da amostra. A perda do próprio Dell será ensaiada com uma cópia em dispositivo físico independente. [Samba](https://www.samba.org/samba/docs/current/man-html/smb.conf.5.html) · [SQLite Online Backup](https://www.sqlite.org/backup.html) · [restic](https://github.com/restic/restic)

### Wake-on-LAN e disponibilidade

O Dell precisa estar **ligado, acordado e na rede doméstica** para atuar como emissor remoto. O pacote de despertar é emitido localmente pelo Dell. O iPhone alcança o serviço pela rede privada. O primeiro piloto usará cadastro manual do desktop, autenticação e acesso delimitado à função de despertar. A topologia dispensa abrir portas públicas no roteador. [UpSnap](https://github.com/seriousm4x/UpSnap) · [Arquitetura de WoL com Tailscale](https://tailscale.com/blog/wake-on-lan-tailscale-upsnap)

| Estado | Experiência disponível |
|---|---|
| Dell acordado, desktop acordado | NAS, pesquisa, painel, IA remota, segunda tela e streaming conforme os respectivos testes. |
| Dell acordado, desktop dormindo | NAS, pesquisa textual local, consulta à fila e pedido de despertar. Após qualificação, o JellyCon reproduz a biblioteca do Dell e o iPhone consulta o progresso. Assistir a um filme do NAS deixa o desktop em seu estado de energia atual. A geração de IA aguarda o desktop. |
| Desktop acordado, Dell indisponível | O desktop mantém sua IA e o percurso do iPhone já pareado. Arquivos e serviços exclusivos do Dell ficam indisponíveis. |
| Os dois dormindo | O Dell não consegue atuar como emissor até voltar. Um futuro emissor independente poderá ser avaliado em etapa própria. |
| Internet indisponível, LAN funcionando | NAS e funções locais devem ser testados pela LAN. A indisponibilidade do acesso externo recebe diagnóstico separado. |

### Jogos na TV e área de trabalho estendida

O projeto entregará **dois modos selecionáveis**. No modo **Sala**, há duas entradas. **Mídia do NAS** abre o Kodi local e o JellyCon no Dell. **Jogos e aplicativos do Windows** abre Moonlight. Para a transmissão da tela do Windows, o ponto de partida histórico é H.264, **1280 × 720, 60 quadros/s, SDR, estéreo e cerca de 10 Mb/s**. É uma configuração de ensaio do Sunshine. Se houver perdas, repetir a mesma cena a 30 quadros/s e comparar decodificação, rede e qualidade antes de mudar outra variável. Conteúdo protegido que não puder ser capturado terá seu resultado documentado por serviço.

No modo **Segunda tela**, o Windows do desktop precisa reconhecer dois monitores lógicos. A ordem de preferência será aproveitar uma saída já disponível, depois avaliar um adaptador físico de identificação de monitor ou um driver virtual compatível e com assinatura verificável. O Sunshine captura a saída escolhida. **O cabo HDMI do notebook leva a imagem do Dell à TV**. A imagem do desktop chega ao Dell pela rede. O aceite é conseguir trabalhar com conteúdos diferentes nas duas telas. Sessões simultâneas de usuários independentes são outra capacidade e exigiriam desenho próprio. [Configuração de saída do Sunshine](https://github.com/LizardByte/Sunshine/blob/master/docs/configuration.md#output_name) · [Moonlight para Linux](https://github.com/moonlight-stream/moonlight-qt#downloads)

<a id="jellyfin"></a>

## Jellyfin no NAS · da escolha do filme à retomada no iPhone

**Decisão de arquitetura.** Jellyfin é a opção preferencial de servidor de mídia a testar no Dell. É software livre, com servidor e clientes sem assinatura. No Kodi do notebook, a escolha é **Complementos → JellyCon**. O complemento navega no catálogo do servidor sob demanda, preservando a tela inicial atual. O piloto começa na LAN com uma sessão, uma conta comum e uma pequena coleção de teste. A qualificação em hardware permanece pendente. [Projeto Jellyfin](https://jellyfin.org/) · [Documentação do servidor](https://jellyfin.org/docs/) · [Guia oficial dos complementos Kodi](https://jellyfin.org/docs/general/clients/kodi/)

**Percurso físico.** O Jellyfin lê o volume de mídia do Dell. O JellyCon pede o título ao servidor, o Kodi reproduz e a HDMI do notebook leva a imagem e o áudio à TV. Ao parar a reprodução, o servidor guarda o progresso da conta. O iPhone, com essa conta e o mesmo item, consulta o ponto de retomada pela rede. Espera-se que o desktop possa ficar desligado do início ao fim. O caminho dos jogos e o teste de retorno ao Kodi do Windows estão no [mestre do PC principal](PC-PRINCIPAL.md#jellyfin).

**Outras opções registradas.** Se as seções nativas Filmes e Séries passarem a ser uma exigência, qualificar *Jellyfin for Kodi* em perfil Kodi separado. Esse complemento sincroniza bibliotecas selecionadas com o banco local do Kodi e pode conflitar com outras fontes que escrevam nele. Começar pelo modo de reprodução *Add-on*. O modo *Native* desse complemento exige que o cliente consiga abrir o caminho do arquivo diretamente, com caminhos mapeados e permissões SMB/NFS específicas. Reavaliá-lo apenas se o ensaio demonstrar uma necessidade de acesso direto. *Direct Play* descreve o tratamento do arquivo e também pode ocorrer via Jellyfin com o JellyCon.

### JF01 · Inventariar o Dell e registrar a referência

1. Executar D01/D05 no Dell identificado. Medir CPU, RAM, GPU e driver, volume e espaço livre, velocidade negociada, energia e ventilação. Anotar os modos de vídeo e áudio que a TV realmente anuncia por HDMI.
2. Reproduzir localmente um arquivo livre H.264 SDR com áudio AAC. Registrar resolução, saída de áudio, uso de CPU, temperatura disponível e funcionamento dos controles. Testar em separado a condição de tampa e tomada prevista para servir o NAS.
3. **Aceite e parada.** Guardar a ficha da unidade com a capacidade de **decodificar no Kodi** e, em campo próprio, o estado da **codificação no servidor**. Esta última continua pendente até JF06. Instabilidade térmica, de energia ou de disco suspende o ensaio; voltar à condição estável de D05.

### JF02 · Delimitar a biblioteca e os dados graváveis

1. Após D06, escolher um volume de amostra identificável pelo UUID real. Preparar um filme e um episódio livres ou sintéticos, com duração suficiente para gravar progresso no meio, faixas de áudio distinguíveis e legenda SRT. Guardar nomes lógicos, duração e SHA-256 de cada original.
2. Dar à conta dedicada do serviço leitura da raiz de mídia e travessia das pastas necessárias. Criar áreas graváveis separadas para configuração, banco local, metadados e cache de transcodificação. Manter o cache em área com limite de espaço e reserva para o sistema. O banco ativo fica em armazenamento local persistente.
3. **Aceite e recuperação.** Conferir com a identidade real do serviço que ele pode ler a amostra e gravar o próprio estado, e que uma tentativa de criar um arquivo no diretório descartável de mídia é recusada. Verificar o isolamento de áreas particulares e de backup usando dados fictícios e as permissões de diretório. Corrigir grupos e ACLs antes da importação. [Armazenamento no Jellyfin](https://jellyfin.org/docs/general/administration/storage/)

### JF03 · Iniciar o servidor sem depender da sessão gráfica

1. Com D04–D06 aceitas, instalar o pacote estável pelo repositório oficial para a versão Debian do Dell. Registrar versão, fonte do pacote, unidade do serviço e diretórios efetivos. Preparar a dependência de montagem descrita em JF04 **antes de vincular a biblioteca ou habilitar tarefas automáticas**.
2. Criar o administrador do piloto e uma conta comum restrita à coleção de teste, sem administração nem exclusão de mídia. Cadastrar apenas a raiz da amostra. Começar com metadados locais e conferir o que aparece no catálogo. Serviços externos de metadados ficam sujeitos à escolha de quais consultas podem sair da rede doméstica.
3. Reiniciar o Dell com o volume presente. Antes do login no Xfce, abrir o catálogo em outro cliente na LAN e verificar se a conta comum consegue iniciar um item. Manter o acesso doméstico restrito à LAN, sem redirecionamento no roteador. Depois do aceite local, o acesso externo pode ser provado pelo percurso VPN já autorizado.
4. **Aceite e recuperação.** Registrar início do serviço, disponibilidade do catálogo, papel da conta e versão testada com o desktop desligado. Em falha, consultar estado do serviço, montagem, permissões e conexão, nessa ordem. Desativar o piloto até corrigir a dependência. [Instalação Linux](https://jellyfin.org/docs/general/installation/linux/) · [Rede](https://jellyfin.org/docs/general/post-install/networking/)

### JF04 · Impedir varredura após perda do volume

1. No piloto, manter o monitoramento em tempo real e as varreduras/limpezas agendadas desativados até qualificar a montagem. Tarefas de manutenção podem retirar itens do catálogo quando a mídia desaparece. Fazer uma cópia consistente do estado do piloto antes do teste de falha.
2. Cadastrar a montagem do volume correto em D06. No exemplo, o ponto é `/srv/midia` e a unidade correspondente se chama `srv-midia.mount` (obtida com `systemd-escape --path --suffix=mount /srv/midia`). Um *drop-in* de `jellyfin.service` pode usar o modelo abaixo. Substituir o marcador pelo UUID medido e ajustar todos os caminhos se a montagem escolhida for outra. O diretório de montagem vazio pertence à administração e fica sem permissão de escrita para o Jellyfin.

~~~ini
[Unit]
BindsTo=srv-midia.mount
After=srv-midia.mount

[Service]
ExecStartPre=/usr/bin/findmnt --noheadings --mountpoint /srv/midia --source UUID=SUBSTITUIR_PELO_UUID_MEDIDO --output TARGET
ReadOnlyPaths=/srv/midia
~~~

3. Confirmar o *drop-in* carregado e o resultado da verificação como usuário do serviço. Testar com o volume certo, com o ponto de montagem vazio e com outro volume de teste montado no mesmo caminho. Conferir também a leitura de um pequeno arquivo de controle com hash conhecido na raiz da amostra. Um volume ainda montado pode devolver erros de leitura. Antes de cada varredura no piloto, conferir origem e leitura; diante de erro em operação, suspender manutenção e parar o serviço até apurar a falha.
4. Com armazenamento **descartável** e catálogo previamente salvo, testar a retirada controlada da montagem durante o funcionamento. Verificar que o serviço é parado pela dependência. Medir o comportamento real na perda do dispositivo e após reinício com o volume ausente. Interromper se algum teste atingir um volume de produção.
5. **Aceite e recuperação.** Um caminho vazio ou volume errado impede a abertura da biblioteca. Nenhum arquivo de mídia é gravado no disco do sistema. Remontar o UUID esperado, conferir o arquivo de controle e o estado do banco, reiniciar e comparar contagem, itens e progresso com a referência antes de autorizar nova varredura. Se o catálogo já tiver mudado, aplicar a restauração ensaiada em JF08, preservar os logs e rever a dependência. [Armazenamento](https://jellyfin.org/docs/general/administration/storage/) · [Dependências de unidades systemd](https://www.freedesktop.org/software/systemd/man/latest/systemd.unit.html)

### JF05 · Reproduzir no Kodi e na TV

1. Depois de JF03/JF04, registrar o perfil atual do Kodi no Dell. Instalar JellyCon a partir do repositório indicado pelo Jellyfin e acessar o servidor com a conta comum. Abrir o complemento a partir da tela conhecida.
2. Com o desktop desligado, escolher o filme, selecionar uma faixa e uma legenda distinguíveis, pausar, continuar e sair. Repetir com o episódio usando o controle físico. Anotar foco do menu, número de ações, legibilidade da legenda, som que saiu da TV e estado do desktop ao terminar.
3. **Aceite e recuperação.** Um segundo operador consegue repetir o percurso da sala sem intervenção administrativa. Se faltar áudio, tocar a amostra local no mesmo Kodi e conferir saída HDMI, faixa selecionada e TV antes de alterar o servidor. Se o complemento comprometer o perfil, desativá-lo e restaurar a referência guardada. [JellyCon e Jellyfin for Kodi](https://jellyfin.org/docs/general/clients/kodi/)

### JF06 · Descobrir o custo real de reprodução

1. Usar o arquivo de JF01 como referência, um cliente por vez. No painel do servidor, registrar o modo efetivamente observado, o motivo de conversão quando disponível, o tempo até o primeiro quadro, pausas, CPU, rede e pico de espaço temporário.
2. Repetir a mesma cena variando **um** fator por vez: contêiner, formato de áudio incompatível, tipo de legenda ou limite de bitrate do cliente. Em *Direct Play*, o arquivo segue sem alteração. Em *Remux*, muda o contêiner. Em *Direct Stream*, o vídeo se mantém e o áudio é convertido. Em *Transcode*, o vídeo é recodificado. A legenda pode exigir composição no vídeo conforme o formato e o cliente.
3. **Aceite e recuperação.** Conservar uma linha de medição por combinação e identificar uma referência reproduzível em *Direct Play*. Se faltar desempenho ou espaço, parar a sessão e voltar à combinação aprovada. Ensaiar aceleração de hardware separadamente, apenas após comprovar GPU, nó de renderização, driver, permissões e codecs suportados. Usar os logs do servidor para confirmar a aceleração efetiva. [Transcodificação](https://jellyfin.org/docs/general/post-install/transcoding/)

### JF07 · Retomar no iPhone e introduzir cargas concorrentes

1. Com JF05/JF06 concluídas, parar o filme perto da metade e sair da reprodução no Kodi. Registrar o tempo exibido e confirmar que o servidor guardou o progresso da conta. No iPhone, entrar com a mesma conta, na LAN, abrir o mesmo título e retomar. Anotar o segundo efetivo e conferir que continua na mesma cena. Repetir em dados móveis pela VPN só depois de passar na LAN.
2. Em D12, comparar a referência isolada com uma cópia SMB e depois com o backup, voltando à referência entre rodadas. No ensaio com Moonlight, usar o desktop acordado deliberadamente; reproduzir o item do Jellyfin no iPhone enquanto o Dell exibe a sessão Moonlight. Assim cada imagem e faixa de áudio tem um cliente identificável. Registrar pausas, perda de quadros, atraso do áudio, duração e hash da cópia quando aplicável.
3. **Aceite e recuperação.** O progresso sobrevive à troca de cliente, a leitura dos originais preserva os hashes e o registro identifica as combinações que o Dell sustenta. Se houver contenção, mudar o horário do backup ou o perfil de reprodução e repetir a cena. Uma falha de retomada pede verificar conta, item, duração mínima e percentuais de progresso configurados antes de reindexar.

### JF08 · Restaurar e decidir sobre o uso permanente

1. Registrar versões do servidor, Kodi, JellyCon e driver, montagem, permissões e caminho do catálogo. Fazer backup consistente do banco e da configuração seguindo o procedimento da versão instalada. Em cópia manual de instalação Debian nativa, parar o serviço antes de copiar `/etc/jellyfin` e `/var/lib/jellyfin`, ajustando os caminhos aos usados. Proteger esses dados como privados. As mídias originais e o perfil Kodi têm cópias próprias em D07. O cache temporário é reconstruível.
2. Restaurar o servidor da mesma versão em destino isolado, com uma cópia conferida da amostra, os caminhos lógicos esperados e escrita restrita ao estado de teste. Verificar catálogo e progresso, abrir a mídia e testar o Kodi na TV com a conta comum. Restaurar também a amostra dos originais e o perfil Kodi em destino de teste. Preservar a instalação que atende a casa durante essa verificação.
3. **Aceite e recuperação.** Registrar o tempo de restauro, versões, hashes e resultados por cliente. Só promover a permanente quando JF01–JF08 passarem no hardware real. Incorporar em D14/E39 o procedimento que funcionou. Se uma atualização quebrar reprodução, reproduzir com a combinação anteriormente aceita e sua cópia coerente de dados; uma versão antiga do executável pode ser incompatível com um banco já migrado. [Backup e restauração do Jellyfin](https://jellyfin.org/docs/general/administration/backup-and-restore/)

**Ficha de evidência de cada rodada.** Guardar localmente ID JF, data, host, versões, conta de teste por papel, estado inicial do desktop, amostra lógica, ação, modo de reprodução observado, medidas, desvio, recuperação e próximo teste. O GitHub recebe o resultado técnico higienizado. A configuração rotineira, o diagnóstico e o registro da integração já estão autorizados. Pedir acesso específico se for preciso abrir conteúdo extremamente sensível. Os testes usam mídia sintética e uma conta comum. A cópia editorial congelada e os dados operacionais da biblioteca seguem rotinas de recuperação independentes.

<a id="painel"></a>

## Painel, fila e acesso à IA

O primeiro painel será funcional e leve. A escolha inicial é **Python, FastAPI, HTML renderizado no servidor e SQLite local**, com serviços supervisionados pelo `systemd`. Reutilizar contratos e componentes do controlador principal quando forem compatíveis. Contêineres entram por serviço quando houver benefício concreto de isolamento ou distribuição.

A página inicial terá cinco ações úteis:

1. **Arquivos** — abrir os compartilhamentos e pesquisar uma coleção autorizada.
2. **Oliv’IA** — escolher um projeto e usar os modos já definidos no desktop. A interface mostra qual máquina executará o pedido.
3. **Acordar o desktop** — acompanhar as etapas “pedido recebido”, “despertar solicitado”, “desktop identificado” e “IA disponível”.
4. **Sala ou segunda tela** — abrir o Kodi/JellyCon local para mídia do NAS, o Moonlight para jogos do Windows ou a saída estendida para trabalho. Somente os percursos do Windows dependem da disponibilidade do desktop.
5. **Estado e recuperação** — ver fila, espaço livre, último backup e última restauração comprovada.

Cada pedido de IA carregará ID estável, projeto, operação, referências autorizadas, destino, validade e estado. Se o desktop voltar depois da expiração, o painel reavaliará o pedido antes do despacho. Se o resultado chegar após perda de conexão, consultará seu estado pelo mesmo ID. As respostas distinguirão **recebido no Dell**, **aguardando o desktop**, **executando no desktop**, **resultado validado**, **cancelado** e **efeito em verificação**.

O primeiro teste de ponta a ponta será feito com duas notas fictícias. A busca no Dell deverá localizar as fontes com o desktop suspenso. A comparação deverá ocorrer no desktop depois do despertar. O resultado deverá voltar ao painel com as duas citações e um único rascunho reconhecido. Esse teste reúne NAS, permissões, pesquisa, WoL, fila e IA em uma experiência que você realmente pretende usar.

<a id="promocao"></a>

## Critérios para promover uma distribuição ao uso cotidiano

A comparação seguirá uma **ordem de decisão**, sem pontuação arbitrária. Um desktop visualmente mais confortável não compensa perda de arquivos. Uma pequena melhoria de vazão também não compensa um sistema que exige login manual após cada reinício.

| Prioridade | Critério | Prova exigida |
|---|---|---|
| **1. Integridade e recuperação** | O NAS preserva conteúdo e permissões, e o backup pode ser restaurado. | Cópia íntegra, recusa de acesso indevido e restauração conferida. |
| **2. Disponibilidade** | Os serviços retornam após reinício e funcionam no regime de energia escolhido. | Acesso ao NAS e ao painel antes do login gráfico. Despertar do desktop pela LAN e, em teste separado, pelo acesso privado. |
| **3. Experiência de uso** | O Dell entrega imagem, áudio, controle e segunda área de trabalho. | Cena de referência via Moonlight e demonstração de duas janelas distintas nas duas telas. |
| **4. Convivência** | O portátil consegue servir arquivos e atender a sala no mesmo período. | Repetir a cena com uma cópia SMB em andamento e depois com backup. Conferir a cópia e comparar perdas de quadros e áudio. |
| **5. Manutenção** | O sistema pode ser atualizado, diagnosticado e reconstruído por outra pessoa. | Registro de versões, intervenções, retorno após atualização e reprodução pelo documento mestre. |

**Se o Debian passar, ele será a base definitiva desta edição do projeto.** Se houver falha essencial atribuível à sua combinação de kernel, firmware, pacotes ou integração gráfica, repetir no **Xubuntu 26.04 LTS** o caso que falhou, com o mesmo Dell, cabo, TV, controle, desktop e perfil de vídeo. Se o Xubuntu resolver o problema, ele ainda deverá passar pelos testes completos de armazenamento e recuperação antes da promoção. O Mint entra se houver uma questão técnica ou de uso concreta que justifique a terceira comparação.

Há dois resultados que merecem diagnóstico antes de qualquer troca. Se ambas as distribuições atingirem o mesmo limite em cópia de arquivos, conferir primeiro a Ethernet integrada de 100 Mb/s. Se ambas mostrarem a mesma tela duplicada, conferir primeiro a topologia de monitores do Windows e o alvo capturado pelo Sunshine. Em ambos os casos, instalar outra distribuição pode consumir tempo sem tocar na causa.

O teste que mais pesa na escolha final é simples de entender: **depois de reiniciar o Dell sem login gráfico, abrir um arquivo do NAS, acordar o desktop e usar o Moonlight na TV enquanto uma cópia de arquivo termina íntegra**. Esse percurso comprova que a distribuição serve ao conjunto do projeto.

<a id="guardrails-dell"></a>

## Guardrails, registros e continuidade

Este mestre usa a mesma política de evidência do projeto principal. Cada nova afirmação recebe uma origem reconhecível: **informada por você**, **publicada pelo fabricante**, **observada em histórico**, **medida nesta unidade** ou **hipótese a ensaiar**. A decisão sobre tecnologia levará em conta, nesta ordem, a função necessária, a compatibilidade demonstrada, a capacidade de recuperação, o consumo do equipamento e a preferência por ferramentas abertas e gratuitas. Alternativas descartadas terão motivo e condição de reconsideração.

Cada execução registrará **data, máquina, etapa D, versão, estado inicial, ação, resultado, tempo, evidência, recursos deixados ativos, recuperação e próximo passo**. Exemplos de falhas que precisam aparecer no histórico incluem disco ausente após reinício, backup íntegro que não pôde ser restaurado, pacote WoL enviado sem retomada do desktop, jogo com áudio duplicado e segundo monitor que apenas espelhou o primeiro. Nenhum desses casos contará como sucesso integral.

**Primeira ficha operacional: D01, inventário em leitura no próprio Dell.** O resultado será uma tabela com CPU, RAM, disco físico e saúde disponível, espaço livre, velocidade de rede negociada, modos HDMI, versão do Windows, alimentação e condição da bateria. Dela saem as primeiras decisões práticas: se o disco atual comporta o piloto, qual destino independente pode protegê-lo e quais periféricos o Debian Live precisa aprovar. **Esta é a primeira etapa do mestre do Dell. W01 continua sendo a identificação do executor do desktop no mestre geral.**

### Como executar as etapas sem criar dependências circulares

D03 antecipa as provas de compatibilidade da tela e do controle quando o desktop acordado e o perfil de captura estiverem disponíveis. Um monitor virtual ainda por instalar deixa apenas esse ensaio pendente. D04 instala e prova a base em mídia autorizada. D04.03 a D04.09 são critérios de aceitação cruzados com os serviços entregues por D05 a D08. Instale e qualifique cada serviço em sua própria etapa, depois retorne aos testes de reinício da D04. A aprovação definitiva da distribuição vem depois dessa rodada. O iPhone continua uma referência de regressão. A decisão de instalar o Linux é específica ao Dell.

### Guardrails aplicados aos pontos que mudam estado

Um *guardrail* verifica se uma ação está dentro do escopo e do estado esperados e decide se ela pode seguir naquele momento. O componente que efetua a gravação, o despertar ou a publicação faz a conferência final. Se o verificador ficar indisponível, deixar a operação pendente e registrar o motivo. O painel precisa oferecer uma explicação que uma pessoa consiga confirmar. [Política comum e testes de guardrails](GUARDRAILS.md)

| Etapa e ponto de controle | Ação atômica | Teste sintético e aceite | Recuperação |
|---|---|---|---|
| D01/D02 · origem e mídia | Comparar identificador e capacidade do dispositivo conectado com o alvo autorizado imediatamente antes de gravar a ISO. | Simular a troca de dois volumes de teste. A discrepância deve interromper o procedimento. | Voltar ao inventário e preservar a instalação existente. |
| D03 · diagnóstico local | Na sessão live, identificar GPU ativa, nó de renderização e driver. Consultar `vainfo` e procurar perfil H.264 com `VAEntrypointVLD`. | Reproduzir o mesmo arquivo com o mesmo perfil. Conferir o decodificador efetivamente usado pelo aplicativo e preservar as estatísticas. A capacidade anunciada pelo driver é apenas uma evidência intermediária. | Se o driver for Intel, qualificar o backend compatível segundo a GPU real. Haswell e Broadwell podem usar i965. Broadwell também consta entre os dispositivos do Intel Media Driver. Faça uma alteração restrita ao ensaio e volte ao perfil anterior. |
| D04/D05 · energia | Inspecionar carregador e bateria. Registrar ventilação, comportamento na tomada e encerramento ordenado em bateria baixa. Separar apagar a tela, bloquear a sessão e suspender o sistema. | Primeiro permanecer em corrente alternada com a tampa aberta. Depois verificar NAS, painel e WoL por outra máquina com a tela apagada e com a tampa fechada. Registrar condição e duração. | Para bateria deformada, fonte instável ou aquecimento anormal, encerrar o ensaio. Restaurar o perfil anterior de energia se o sistema suspender ou os serviços caírem. |
| D06 · montagem e escrita | Identificar o volume pelo identificador estável e exigir sua montagem antes do NAS, do indexador e do backup. Conferir dono, grupo e acesso na pasta real. | Verificar configuração Samba com `testparm -s`. Em mídia descartável, simular volume ausente e confirmar que nenhuma cópia recai no disco do sistema. Usar três contas de teste com leitura, escrita e acesso negado. | Com o volume de volta, conferir a identidade antes de reabrir as escritas. Se for outro volume, manter o serviço interrompido e preservar o histórico. |
| D07 · primeira restauração e isolamento | Registrar SHA-256 do conjunto fictício antes da cópia. Restaurar a versão antiga em pasta vazia e comparar conteúdo e permissões. | Uma conta cotidiana consegue abrir o arquivo restaurado e não consegue apagar versões do repositório. Um segundo destino permite recuperar dados originados no Dell após perda do equipamento. | Guardar a chave de recuperação fora do equipamento. Excluir do sincronizador e dos trabalhos de retenção o backup inicial e isolado dos planos. Acessar o original congelado em leitura para uma nova tentativa de reconstrução. |
| D08 · identidade e limite de despertar | Vincular a solicitação autenticada ao único desktop cadastrado. Conferir o estado inicial, impedir repetição cega e registrar separadamente o retorno de cada serviço. | Um pedido duplicado preserva o identificador da operação. Um cliente sem autorização não gera ação. Um solicitante em dados móveis alcança o Dell pelo acesso privado. | Interromper diante de identidade divergente. A presença de Wi‑Fi não garante WoL por Ethernet nem suporte a despertar sem fio. O fluxo de referência depende de o Dell alcançar a rede local do desktop e de o adaptador correto do desktop permanecer energizado. |
| D09 · limites entre projetos | Atribuir ao pedido o projeto, fontes permitidas, ação, máquina de destino, validade e ID. Revalidar ao sair da fila. Consultar o recibo no executor se houver interrupção. | Criar duas notas fictícias em projetos diferentes. Sem requisição de compartilhamento válida, os resultados se limitam ao projeto corrente. Com escopo concedido, registrar somente a passagem permitida no contexto entregue ao modelo. | Expirou a permissão ou mudou o host? Conservar a tarefa pendente com o motivo. Se o efeito de escrita estiver incerto, conferir a identidade do destino e o conteúdo antes de repetir. |
| D10/D11 · perfil de vídeo e retorno | Guardar a seleção atual de monitor e áudio no desktop antes de ativar um perfil de sala ou de tela estendida. | Apresentar janela A no monitor principal e B no Dell. Mover B entre as áreas e encerrar a sessão. Conferir disposição, áudio e janela A depois de sair. | Se só aparecer A nas duas telas, verificar o modo Estender e a saída selecionada no Sunshine. Voltar ao perfil original antes de qualificar um driver adicional. |
| D12 · disputa por recursos | Medir a mesma cena em repouso, durante leitura SMB e durante o backup. Anotar período, vazão, perdas, áudio e temperatura disponíveis. | O arquivo copiado conserva o hash e a cena continua utilizável. A fila registra os serviços que aguardam recursos. | Adiar o backup do NAS com checkpoint suportado e retomá-lo em horário diferente. No desktop, preservar a escolha do usuário sobre a inferência já em curso. |
| D13/D14 · exportação dos registros | Extrair para a edição final somente objetivo, estado, versões, medidas pertinentes, evidência e próximo passo. | Usar uma ficha fictícia com um marcador privado. A checagem do material publicável deve apontar o marcador e reter o lote antes do envio. | Corrigir o resumo, executar de novo a verificação e registrar a revisão que passou. Endereços domésticos, identificadores de hardware individual, segredos, transcrições e capturas pessoais ficam no acervo privado. |

Para a qualificação de VA-API e da restauração, conferir o procedimento da versão utilizada. [Intel libva-utils](https://github.com/intel/libva-utils) · [Intel i965](https://github.com/intel/intel-vaapi-driver) · [Intel Media Driver](https://github.com/intel/media-driver) · [Validação do Samba](https://www.samba.org/samba/docs/current/man-html/testparm.1.html) · [Restauração com restic](https://github.com/restic/restic/blob/master/doc/050_restore.rst)

### Ficha de execução pronta para preencher

Exemplo para **D08 · primeira rodada de despertar pela LAN**. Os campos abaixo se referem a um ensaio futuro.

| Campo | Valor ou instrução |
|---|---|
| Estado inicial | Planejado. Data, durações e resultado ainda sem medição. |
| Papéis | Solicitante autorizado, Dell emissor acordado e desktop receptor em estado de suspensão previamente qualificado. |
| Pré-requisitos | Inventários correspondentes às máquinas certas, identidade confirmada, D05 estável, teste do serviço com desktop acordado e autorização para o ensaio. |
| Uma operação | Registrar o ID do pedido e o estado inicial. Enviar um único pedido ao emissor. Consultar a retomada do Windows, depois a disponibilidade da IA e do Sunshine. |
| Aceite | Registrar a evidência observada para cada marco. O Windows pode ter retomado enquanto um dos serviços continua indisponível. |
| Parada | Host divergente, falta de autorização, Dell indisponível, estado incerto ou expiração interrompem o despacho. |
| Reversão | Encerrar o ensaio. Se uma opção de energia ou serviço tiver sido alterada, restaurar o valor anterior e revalidar o caminho já funcional. |
| Evidência local | ID da operação no registro privado, resultado por marco, tempo decorrido, versão e primeiro desvio. |
| Registro compartilhável | Etapa, função do host, configuração ensaiada, resultado sem identificadores privados, ação seguinte e vínculo com a edição. |
| Próxima etapa | Somente com o caminho local demonstrado, repetir o controle em dados móveis através do acesso privado. |

**Reprodução a partir do zero.** Em D14, registrar a imagem efetivamente aceita, hash autenticado, firmware e drivers usados, versões e fontes de pacotes, unidades de serviço, esquema dos volumes, rotina de recuperação e resultado dos testes. Se o Dell for instalado com Linux, substituir o relato histórico de UpSnap no Windows pela configuração Linux observada. Revalidar a cobertura de suporte e anotar a próxima revisão. Outra pessoa deve conseguir recomeçar pela mídia aprovada e demonstrar o percurso completo usando o mestre, as cópias autorizadas e os segredos recuperados separadamente. A documentação mais recente e as evidências ficam identificadas no registro de edições. [Registro de edições](REGISTRO.md)
