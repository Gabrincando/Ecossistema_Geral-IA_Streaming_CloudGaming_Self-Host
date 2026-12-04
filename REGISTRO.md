# Registro de decisões e provas da Oliv’IA

**Próximas ações nos aparelhos.** No Windows, W01 identifica o executor sob demanda e a promoção do backup exige os recibos do próprio host. No Dell, D01/JF01 inventaria a unidade antes do piloto de mídia da sala. [Mestre do PC principal](PC-PRINCIPAL.md) · [Mestre do outro computador](DELL.md)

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

## 03/12/2026 — Notas de atualização e revisão

Criada a área `atualizacoes/` com índice, modelo e sínteses da organização das pastas e da revisão local de Aprendizagem/guias. As notas distinguem funções planejadas, resultados observados e revisão pendente. Acrescentado modelo de pull request. A lista de publicação inclui somente os cinco novos arquivos exatos; as verificações de conteúdo privado e links continuam vigentes. Notas futuras exigem inclusão explícita nessa lista.

O Obsidian é o destino autorizado das notas do projeto; o registro local de publicação deve comprovar a gravação e informar o pull request real. Esta proposta não publica os novos mestres completos, não muda a configuração dos computadores e não comprova sincronização com outros aparelhos. [Consultar o índice](atualizacoes/README.md).


## 04/12/2026 — Pacote de continuidade para novo chat

Preparada a passagem para um novo chat organizado: contexto detalhado, cobertura de pedidos, fontes/lacunas, mensagem inicial e recuperação. A fonte de estado e os mestres continuam no projeto; o pacote é uma fotografia datada. A seleção solicitada é GPT-6.2 Astra, ausente do catálogo de criação consultado. O seletor gráfico não foi inspecionado: nenhum chat foi criado por outra rota e a transferência permanece pendente de seleção manual e recebimento conferido.

Esta proposta depende da área de atualização do PR nº 1. Acrescenta [nota de transição](atualizacoes/2026-12-04-transicao-chat.md), índice e o caminho exato da nota à lista de publicação. Não publica o pacote privado completo nem os mestres locais e não incorpora mudanças em main automaticamente. O processo local mantém recibos distintos para documentação, Obsidian e GitHub.

## 04/12/2026 — Coordenação Work/Codex

A estratégia de transferência definitiva foi substituída pela divisão Work planeja/revisa e Codex executa/consolida. Chat criado pelo usuário e cadastro conferido, modelo informado por ele, contexto enviado pela ferramenta. Protocolo e mensagem autocontida foram preparados; validação local dos documentos sem erro. Recebimento, retorno, autorizações de execução e resultados têm provas distintas. Nenhum monitor permanente ou redirecionamento do botão de execução foi implantado. [Revisão da continuidade](atualizacoes/2026-12-04-transicao-chat.md).

Recebimento conferido: o Work devolveu a proposta inicial E23, lida pelo Codex. A comunicação comprovada usa envio ao Work e consulta da resposta pelo executor; retorno direto permanece não comprovado. Nenhuma inspeção funcional E23 foi executada nesta entrega documental.

## 04/12/2026 — Canal local de Plugins e Skills

Criado e conferido o executor local temático, com modelo menor e primeira resposta de recebimento. O Work de origem planeja/revisa; o executor temático trata fichas autorizadas e o executor geral consolida os mestres. Cada entrega identifica efeitos no sistema, proteção, testes proporcionais, evidências, recuperação e destino GitHub. A revisão do Work confirmou envio direto ao executor temático pela fila oficial e leitura da primeira resposta e da consulta de distribuição GitHub durante a tarefa, sem push automático ou monitor. As falhas anteriores do trajeto executor geral → Work permanecem históricas. Esta revisão documental conserva PC/Dell e E03; não instala Plugins, Skills ou modelos. [Nota e limites](atualizacoes/2026-12-04-canal-plugins-skills.md).
