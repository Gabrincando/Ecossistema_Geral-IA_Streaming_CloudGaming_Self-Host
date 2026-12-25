# Registro de decisões e provas da Oliv’IA

**Próximas ações nos aparelhos.** Com W01/W02 reconciliados, E23/E03 pede a identificação da instalação ativa e a prova de restauro no PC principal. A promoção do backup exige recibos do próprio Windows. No Dell, D01/JF01 inventaria a unidade antes do piloto de mídia da sala. [Preparar o piloto do PC](windows/Piloto-PC.md) · [Mestre do outro computador](DELL.md)

## Edição inicial do repositório · 2 de dezembro de 2026

| Decisão ou entrega | Evidência disponível | Próxima verificação |
|---|---|---|
| Publicar e manter os dois planos completos no GitHub | A publicação de edições finais foi solicitada nesta data. README e AGENTS apontam aos mesmos dois caminhos. As decisões de planejamento para o Dell e sua distribuição foram recuperadas da conversa do projeto. | A cada edição, conferir os testes, o commit remoto e o registro do clone. |
| Priorizar Debian 13 com Xfce no Dell | Escolha de arquitetura sujeita a testar a unidade física com a imagem live. O nome do modelo Dell é insuficiente para aprovar disco, codec ou placa de rede. | Registrar D01 e o resultado da sessão live antes de discutir gravação no disco. |
| Usar guardrails em cada destino que pode produzir um efeito | O capítulo contém GR01–GR22. A suíte local exercita dados fictícios, autorizações, proteção da base e tratamento de recibo perdido. | Provar a mesma regra no adaptador autorizado e no destino real quando ele estiver acessível. [Guardrails](GUARDRAILS.md) |
| Usar os modelos do Codex por classe de tarefa | Preparados e ensaiados localmente as rotas, o cálculo de créditos e cinco casos de comparação. A tentativa de serviço da edição anterior recebeu HTTP 401 antes de entregar resposta ou medição. | Retomar a comparação em sessão autenticada. A escolha econômica ainda depende do custo observado por tarefa aceita. |
| Preservar a base inicial fora do ciclo de trabalho | Definidos instalação única, soma SHA-256 e restauro em pasta nova. O instalador e o conteúdo privado seguem em um kit independente. | Verificar fisicamente o destino Windows e conservar o recibo no registro local. |

## Como registrar uma nova edição

Acrescente a data, a máquina, o ID da etapa, o que foi concluído ou retirado, a prova reproduzível, a pendência e o próximo teste. Vincule a mudança ao mestre no mesmo commit. Use `git log --oneline -- PC-PRINCIPAL.md DELL.md REGISTRO.md` para localizar a versão anterior. Para ler um documento antigo sem mudar o checkout, use `git show COMMIT:DELL.md`, substituindo `COMMIT` pelo identificador encontrado.

## Documentação de cada publicação · 4 de dezembro de 2026

**Entrega editorial.** As sete primeiras revisões usaram o mesmo título automático. Para que o responsável consiga entender cada envio diretamente no GitHub, o agente passa a escrever a explicação no próprio commit. O README ensina a localizar a mensagem e usa o piloto E23/E03 como exemplo. O cartão dos modelos remete ao mesmo procedimento. [Formato, conteúdo e exemplo](README.md#como-ler-e-escrever-um-commit-do-projeto)

**Prova na nuvem.** Em repositórios Git temporários, a suíte comparou o corpo recebido com o texto original, inclusive acentos e quebras de linha de um arquivo escrito no formato do Windows. Também exercitou a recusa de mensagem ausente, incompleta ou com credencial fictícia, a identificação de um commit intermediário sem explicação e a repetição de um envio interrompido. O último caso exige que a nova tentativa entregue exatamente a revisão já criada. Para reproduzir, execute `python3 -B testar_sincronizacao.py`. O teste físico que dá continuidade ao PC está indicado no início desta página.

**Transição das propostas abertas.** Na adoção, onze commits já publicados fora de `main` pertenciam às propostas de notas de atualização, continuidade entre conversas e canal de execução. Seus identificadores formam a lista histórica fechada do publicador. As verificações de privacidade continuam aplicáveis a essas mensagens. Cada commit posterior precisa documentar a própria entrega, inclusive quando amplia uma dessas propostas. [Notas de atualização](https://github.com/Gabrincando/Ecossistema_Geral-IA_Streaming_CloudGaming_Self-Host/pull/1) · [Continuidade](https://github.com/Gabrincando/Ecossistema_Geral-IA_Streaming_CloudGaming_Self-Host/pull/2) · [Canal de execução](https://github.com/Gabrincando/Ecossistema_Geral-IA_Streaming_CloudGaming_Self-Host/pull/3)

<a id="historico-publicacoes"></a>
## Histórico das sete primeiras publicações

Cada entrada abaixo foi reconstruída a partir das diferenças nos arquivos e do registro que acompanhou a edição em `main`. O identificador abre a revisão original para conferir tanto o conteúdo quanto a sequência das decisões.

| Entrega, em ordem de publicação | O que mudou e por quê | Evidência e limite da etapa |
|---|---|---|
| Primeira edição dos dois mestres | Publicou os planos do Windows e do Dell, as regras de acesso, o cartão dos modelos e os ensaios de contexto, busca e custo. O publicador restringiu os arquivos elegíveis para manter o acervo pessoal separado. | A edição estabeleceu uma base consultável e reproduzível. As medições dos dois computadores dependiam de inventários próprios. [07b7fd2](https://github.com/Gabrincando/Ecossistema_Geral-IA_Streaming_CloudGaming_Self-Host/commit/07b7fd20c0a856a020bd1c3a5cc5418c996450db) |
| Cobertura do mestre do PC | Incorporou as fichas de orquestração, contexto e recuperação ao mestre. O publicador passou a exigir que uma alteração nos planos ou nos guardrails atualize o registro na mesma edição. | A suíte passou a exercitar a recusa de uma edição com registro ausente ou tardio. A revisão também documentou a confirmação da primeira publicação no espelho. [297b795](https://github.com/Gabrincando/Ecossistema_Geral-IA_Streaming_CloudGaming_Self-Host/commit/297b7958c0c9d56205d24aa31ea0113a996f353e) |
| Planejamento de mídia JF01–JF08 | Ligou o Jellyfin no NAS ao JellyCon no Kodi. Os dois mestres passaram a descrever como usar a sala com o Windows desligado, como testar a retomada no iPhone e como recuperar o catálogo. | A entrega foi o roteiro de qualificação e de promoção do backup editorial. Reprodução por HDMI e restauro no equipamento requeriam recibos físicos. [e352868](https://github.com/Gabrincando/Ecossistema_Geral-IA_Streaming_CloudGaming_Self-Host/commit/e3528685c12ff209bcbff8ea6d4cd18f7707942f) |
| Ensaio de mídia em Linux | Acrescentou ao registro o ensaio de um servidor Jellyfin isolado para verificar se uma conta comum conseguiria ler a amostra e guardar o progresso. | O servidor entregou 1.024 bytes solicitados e devolveu a posição de 22 segundos registrada pela API. A imagem e o som na TV continuavam por testar no Dell. [f3e7405](https://github.com/Gabrincando/Ecossistema_Geral-IA_Streaming_CloudGaming_Self-Host/commit/f3e74050fde4e788e2e6a11bea0b2595d5aa770e) |
| Coletor W01/W02 | Entregou o programa PowerShell, o roteiro de execução e o teste no Windows hospedado. A primeira leitura identifica a instalação. A segunda recolhe o inventário vinculado a ela. | O ensaio verificou a correspondência dos pedidos e a recusa de um alvo divergente. Os recibos do desktop do responsável ainda precisavam chegar. [ea54dae](https://github.com/Gabrincando/Ecossistema_Geral-IA_Streaming_CloudGaming_Self-Host/commit/ea54daec620bd52989ddf123f06de0031eea30a7) |
| Reconciliação de inventário e recibo perdido | Acrescentou o confronto entre os dois recibos e um ensaio W04 para verificar o que acontece quando uma escrita termina e a confirmação se perde. | No laboratório, pedidos repetidos convergiram para um rascunho e o conteúdo divergente foi preservado. O transporte até o desktop continuava pendente. [0297d11](https://github.com/Gabrincando/Ecossistema_Geral-IA_Streaming_CloudGaming_Self-Host/commit/0297d116668f2039bb4b007f1c217e9cce228e33) |
| Inventário recebido e preparação de E23/E03 | Registrou o resultado da coleta manual do desktop e entregou o kit para localizar o atalho, observar os recursos disponíveis e provar a recuperação de uma amostra antes da primeira inferência. | W01/W02 passaram na reconciliação. O kit foi exercitado em Windows hospedado. O recibo E23/E03 e o resultado da geração do modelo de 4B pertencem ao PC principal. [0505bcc](https://github.com/Gabrincando/Ecossistema_Geral-IA_Streaming_CloudGaming_Self-Host/commit/0505bcc75cce930d335e28e0df712e178017ee3d) |

## Verificação da primeira publicação e revisão de cobertura · 2 de dezembro de 2026

Os mestres do PC e do Dell chegaram à `main` no commit `07b7fd2`. A validação do GitHub Actions passou e o espelho editorial gravou o recibo após conferir os cinco arquivos contra o commit remoto. Foram exercitados avanço direto, conflito, edição já recebida, tentativa com arquivo privado e repetição sem nova gravação. [Primeira execução da validação](https://github.com/Gabrincando/Ecossistema_Geral-IA_Streaming_CloudGaming_Self-Host/actions/runs/47017618540)

A revisão seguinte amplia no mestre do PC as fichas de orquestração, contexto e recuperação que antes exigiam abrir capítulos separados. A publicação de uma mudança de conteúdo nos mestres ou no capítulo de guardrails exige que a mesma edição atualize este registro. As etapas físicas W01 e D01 continuam pendentes.

## Edição Jellyfin · biblioteca do NAS na TV

| Decisão | Evidência de planejamento | Prova física pendente |
|---|---|---|
| Pilotar Jellyfin no Debian do Dell e entrar pelo JellyCon no Kodi local | JF01–JF08 ligam instalação, montagem segura, reprodução direta, carga e restauro ao plano D01–D14. O Windows mantém os perfis de jogos e segunda tela. | Reproduzir pela HDMI com o desktop desligado e retomar no iPhone com a mesma conta. [Fichas](DELL.md#jellyfin) |
| Avaliar o produto por uma sessão independente | A transcrição de Lucas Montano embasa um roteiro com usuário comum, resultado observável na sala, evidência mínima e versões para reproduzir regressões. | Um avaliador consegue controlar o filme, identificar a faixa de áudio, ler a legenda e reencontrar o ponto de reprodução. [Percurso](PC-PRINCIPAL.md#jellyfin) |
| Promover a edição nova e arquivar a anterior | O responsável escolheu manter o caminho de recuperação principal e preservar a base pré-Jellyfin em pasta irmã. A promoção tem escopo único. | Conferir no Windows o recibo de restauro de cada geração, separado dos respectivos arquivos de recuperação. |

## Início da implementação no PC principal

E01/E02, na parte editorial, usam o README, o mestre do PC e o registro de decisões como entrada de uma mesma revisão. W01/W02 ganharam um coletor PowerShell de leitura. Ele devolve o ID da solicitação, uma identidade derivada da instalação Windows, a versão do executor e as medições disponíveis. O teste em executor Windows hospedado verifica o contrato da ferramenta. A nuvem ainda não recebeu uma resposta autenticada do desktop do responsável.

O primeiro resultado do desktop será confrontado com o hardware e as versões históricas do mestre. E23 continua pendente da localização dos consumidores reais do painel, Hermes, motor, modelos e streaming. Um processo ausente ou um campo indisponível orienta uma leitura posterior. [Procedimento e limites da primeira leitura](windows/Inicio-PC.md)

**Ensaio do servidor em Linux isolado.** O Jellyfin Server 12.4.0 com FFmpeg 8.1.3 iniciou em ambiente de laboratório com rede limitada ao próprio processo de teste. Uma conta comum encontrou a amostra sintética no catálogo. A rota estática entregou 1.024 bytes com HTTP 206, a resposta a uma solicitação parcial do arquivo. Uma posição de 22 segundos foi registrada e recuperada pela API. JF03, JF05–JF07 mantêm seus critérios no Dell, no Kodi e na reprodução física. [Critérios do piloto](DELL.md#jellyfin)

## Continuidade no PC principal · 3 de dezembro de 2026

| Etapa | Entrega e próxima evidência |
|---|---|
| W01/W02 → E23 | O reconciliador verifica identidade, IDs, versão, ordem temporal e medições nos dois recibos. Compara a GPU, CPU e RAM com o relato do desktop e indica lacunas. Nesta rodada, o desktop ainda precisa devolver os recibos. [Primeira leitura e reconciliação](windows/Inicio-PC.md) |
| W04 · laboratório | O ensaio temporário exercita a recuperação do recibo após a gravação. Também comprova a preservação de conteúdo divergente e que tentativas simultâneas do mesmo pedido convergem para um rascunho. A prova pelo transporte e pelo executor do desktop continua pendente. [Ensaio](ensaios/ensaio_recibos.py) |

## Inventário recebido e primeiro piloto

Na coleta manual de **3 de dezembro de 2026, às 03h39 em São Paulo**, os recibos W01/W02 têm IDs distintos, mesma identidade da instalação e ordem temporal coerente. Os originais e as somas de verificação foram guardados no acervo privado. O canal autenticado para despacho remoto permanece pendente.

| Item | Observação do PC principal no momento de W02 |
|---|---|
| Sistema e CPU | Windows 11 Pro build 26200 e Intel Core i5‑9600K |
| RAM | 31,92 GiB no total, 13,71 GiB livres |
| GPU | GeForce RTX 4060 Ti, 8.188 MiB no total e 5.681 MiB livres |
| Volume C: | 205,36 GiB livres de 930,23 GiB |
| Serviços e arquivos | Sunshine e Tailscale em execução. As duas raízes previstas e os três arquivos de referência foram localizados. Seis processos corresponderam aos nomes do motor. O estado desses modelos e seus consumidores ainda depende do exame E23. |

O kit complementar confere a referência W01, observa o atalho e a capacidade disponível, ensaia restaurar uma amostra e oferece amostragem de recursos para o teste pelo painel. A restauração no desktop e a geração do Qwen3.5‑4B aguardam a coleta local e a confirmação do perfil. [Preparar o piloto](windows/Piloto-PC.md)


## Oliv’IA · Diagramas e laboratório · 25 de dezembro de 2026

A [edição privada 1.3.2](olivia/README.md) corresponde ao plano r6 e à base técnica 1.2.1. Os mestres de operação mantêm a autoridade sobre as máquinas. A documentação é uma entrega de arquitetura e de simulação.

| Entrega | Evidência disponível | Próxima verificação |
|---|---|---|
| [Dois oficiais](olivia/diagramas/README.md) | Apresentação independente e engenharia com sete vistas. A identidade da intenção é exigida na conferência do recibo. | Avaliar retorno por leitor independente após interrupção. |
| [Dez experiências em três lotes](olivia/atlas/resultados.md) | Origem nos vinte estudos e incorporação de comparações, autoridade e sucessão. | Medir compreensão com tarefa inédita. |
| [Laboratório e recuperação](olivia/verificacao/cobertura.md) | Mesma máquina, diretório novo, 48 saídas reproduzidas e 141 casos na correção. | Repetir offline em outro equipamento autorizado. |

A publicação preserva os PDFs como binários. O validador confere o conjunto completo e o hash do manifesto desta edição. As cópias de recuperação e os registros particulares permanecem fora do repositório.
