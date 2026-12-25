# Oliv’IA · IA local, hospedagem e streaming em dois computadores

O PC principal fornece inferência de IA e transmite a área de trabalho e os jogos. O projeto do Dell usa o notebook como servidor doméstico, NAS, emissor de Wake-on-LAN e cliente de segunda tela. Os dois planos abaixo são os pontos de entrada permanentes para pessoas e modelos.

## Explore a Oliv’IA

[Comece em dois minutos](olivia/README.md) · [12 diagramas independentes](olivia/diagramas/README.md) · [Arquitetura](olivia/docs/architecture.md) · [Ensaios e limites](olivia/verificacao/cobertura.md) · [Recuperação offline](olivia/docs/recovery.md)

Uma reserva foi enviada e a resposta se perdeu. A [demonstração](olivia/diagramas/oficiais/apresentacao/o01.md) permite decidir como continuar. Na [edição técnica](olivia/diagramas/oficiais/tecnico/o02.md), acompanhe as responsabilidades, o que pode circular e a última prova disponível. Para interagir, salve o HTML localmente. A simulação usa somente dados fictícios.

## Planos dos computadores

| Qual é a tarefa? | Mestre | Primeira medição no aparelho |
|---|---|---|
| IA, modelos especialistas, executor Windows, contexto, GPU ou transmissão do desktop | **[PC principal](PC-PRINCIPAL.md)** | W01, confirmar pelo transporte a identidade e a versão do executor. Depois, W02 para inventário. |
| Começar a implementação no Windows | [Primeira leitura do PC principal](windows/Inicio-PC.md) | Gerar a resposta W01. Após conferir o alvo, coletar W02 sem iniciar os componentes. |
| Linux, discos, NAS, backup de dados, energia, Wake-on-LAN, Moonlight ou TV | **[Outro computador · Dell](DELL.md)** | D01, conferir hardware e estado do próprio Dell em leitura. |
| Assistir na TV pelo Kodi e continuar no iPhone com o Windows desligado | **[Jellyfin no NAS · JF01–JF08](DELL.md#jellyfin)** · [Percursos de mídia e jogos](PC-PRINCIPAL.md#jellyfin) | JF01, medir o Dell. O piloto usa o complemento JellyCon e uma biblioteca de teste. |
| Alterar uma regra de acesso, memória, execução de ferramenta ou publicação | [Guardrails e provas de aceite](GUARDRAILS.md) | Começar pelo ponto onde o programa recebe a permissão para produzir um efeito. |
| Saber o que já foi feito e onde retomar | [Registro das edições](REGISTRO.md) | Localizar a última evidência e o próximo teste da máquina correta. |

## Retomar sem carregar todo o projeto

1. Comece pelo [cartão para os modelos](AGENTS.md). Identifique o host e o código da etapa.
2. Abra o mestre indicado. Use a busca do editor para o código, por exemplo `W01`, `E39`, `D01` ou `GR01`. Envie ao modelo o trecho, as fontes pertinentes e o critério de aceite.
3. Se a tarefa tocar nas duas máquinas, registre a parte de cada uma, o identificador comum e a evidência que o outro lado precisa devolver. Registre “pendente” quando o aparelho estiver indisponível.

## Atualizar os planos e os registros

Use um clone deste repositório e Python 3.9 ou posterior com Git. No Windows, `py -3` substitui `python3`. A etapa de publicação requer acesso de escrita ao repositório.

| Momento | Comando na raiz do clone | Resultado esperado |
|---|---|---|
| Antes de editar | `python3 sincronizar.py --atualizar` | Receber edições de `main` por avanço direto. Em divergência, preservar o trabalho para conciliação. |
| Ao concluir uma ficha | Atualizar seu mestre e o [registro](REGISTRO.md) | A revisão contém a decisão, o teste executado, o estado observado e o próximo passo. |
| Antes da publicação | `python3 sincronizar.py --check` | Conferir conjunto de arquivos, links locais, verificações de conteúdo e testes de guardrails. Corrigir o primeiro erro e repetir. |
| Quando a edição estiver finalizada | `python3 sincronizar.py --publicar --mensagem ../mensagem-edicao.txt` | Gravar a explicação no commit, enviar a edição a `origin/main` e conferir o identificador recebido. |
| Ao retomar um envio de um commit já criado | `python3 sincronizar.py --publicar` | Com o clone limpo, comparar as revisões, conferir os commits pendentes e confirmar a entrega da mesma edição. |

O mesmo fluxo atende inclusão, revisão e retirada de conteúdo obsoleto. Exclua a parte substituída da versão corrente, ajuste as referências e registre o motivo. O histórico do Git conserva a edição anterior. Em caso de alterações concorrentes, compare os commits, concilie os dois resultados, repita os testes e só então publique. Os testes de GitHub Actions rodam em cada push e pull request. O clone mantém as edições e o histórico também no disco local. [Histórico de commits](https://github.com/Gabrincando/Ecossistema_Geral-IA_Streaming_CloudGaming_Self-Host/commits/main) · [Execuções de validação](https://github.com/Gabrincando/Ecossistema_Geral-IA_Streaming_CloudGaming_Self-Host/actions/workflows/validar.yml)

## Como ler e escrever um commit do projeto

No GitHub, abra **Commits**, escolha uma revisão pelo título e leia a descrição acima das diferenças entre os arquivos. No clone, `git log -1 --format=%B` mostra o título e o corpo da última revisão. Para consultar uma revisão anterior, use `git show -s --format=%B SHA`, substituindo `SHA` pelo identificador do commit. O registro organiza o histórico por etapa e por máquina. [Histórico no GitHub](https://github.com/Gabrincando/Ecossistema_Geral-IA_Streaming_CloudGaming_Self-Host/commits/main) · [Registro das edições](REGISTRO.md)

Quem prepara a edição, inclusive o agente que a publica, redige a mensagem em português a partir das alterações finais e dos testes observados. Use um título que identifique a entrega, deixe uma linha em branco e escreva cada um dos cinco cabeçalhos abaixo em linha própria. Desenvolva cada seção o suficiente para que alguém que não acompanhou o chat consiga entender a decisão e retomar o trabalho.

| Cabeçalho no corpo do commit | O que explicar ao leitor |
|---|---|
| **Etapa e objetivo** | Identifique a ficha ou a atividade editorial, o estado alcançado e o problema que motivou o trabalho. Quando a entrega for planejamento, indique a decisão tomada e a condição para executá-la. |
| **Alterações e motivos** | Relacione cada mudança relevante ao arquivo, componente ou procedimento afetado. Explique o comportamento anterior, o que passou a acontecer e a razão técnica. Se retirou algo, explique o motivo e onde ficou o procedimento vigente. |
| **Impacto no ambiente** | Explique o efeito prático para quem usa ou mantém o projeto. Identifique os ambientes envolvidos e suas dependências, como Windows, Dell, nuvem, rede, dados ou GitHub. Defina termos técnicos quando forem necessários à compreensão. |
| **Verificação e evidências** | Indique onde o teste rodou, qual comando ou procedimento foi usado, o resultado esperado e o observado. Para uma revisão de plano, identifique as fontes e as verificações editoriais. Se faltou testar no aparelho, registre qual evidência falta. |
| **Pendências e próximo passo** | Indique o que precisa acontecer em seguida, quem ou qual máquina pode executar a ação e como reconhecer o aceite. Quando a mudança afetar serviços ou dados, inclua o procedimento de recuperação pertinente. |

**Exemplo aplicado ao piloto do Windows.** Este exemplo descreve a preparação entregue em `0505bcc` e ilustra a diferença entre preparar um teste e obter o seu resultado no computador do responsável.

~~~text
Preparar E23/E03 para identificar a instalação e testar o restauro no Windows

Etapa e objetivo
O inventário confirmou o hardware do PC principal. E23 precisa descobrir qual
instalação o atalho da pessoa realmente abre. E03 exige provar que uma cópia
de ensaio pode ser recuperada antes de experimentar um perfil de IA.

Alterações e motivos
O roteiro em windows/Piloto-PC.md orienta a abrir o kit no mesmo Windows que
gerou W01. O coletor observa o destino do atalho e lista os pesos encontrados.
Um nome de arquivo, sozinho, é insuficiente para afirmar qual modelo está em uso.

Impacto no ambiente
A preparação faz leituras no PC e grava uma amostra temporária para o restauro.
Quem já utiliza o motor pode continuar a sessão. A carga do modelo de 4B tem
uma etapa própria, após identificar o perfil e os recursos disponíveis.

Verificação e evidências
No Windows de ensaio do GitHub, windows/Testar-Piloto-PC.ps1 verificou um
atalho de teste, a recusa de uma identidade diferente e a abertura da cópia
restaurada com o SHA-256 esperado. Essa soma compara o conteúdo dos arquivos.

Pendências e próximo passo
Executar Preparar-PC.cmd no desktop do responsável e conferir o recibo E23/E03.
O aceite exige localizar o controlador em uso e comprovar o restauro nesse PC.
~~~

Guarde a mensagem daquela edição em um arquivo UTF-8 fora do clone e passe o caminho a `--mensagem`. No envio de vários commits, cada um leva sua própria explicação. Isso vale também para um commit final criado por integração de branches. Se houver uma nota de revisão da proposta, indique onde consultá-la. Antes de publicar, compare a mensagem com as diferenças nos arquivos e com a saída dos testes. O publicador confere as cinco seções e aplica à mensagem os mesmos filtros de privacidade dos arquivos. Use o acervo privado para recibos identificáveis e o cofre apropriado para credenciais.

Para trabalhar em uma branch de proposta, confira os arquivos selecionados com `git diff --cached` e crie o commit com `git commit -F ../mensagem-edicao.txt`. Na revisão que contém o novo verificador, `python3 sincronizar.py --conferir-mensagens BASE HEAD` examina cada commit da proposta antes do envio. Substitua `BASE` pela referência atualizada da branch de destino, por exemplo `origin/main`, e envie a branch de trabalho ao seu pull request. O comando `--publicar` do quadro anterior tem como destino a `main`.

O GitHub Actions repete a conferência após o envio nas branches que contêm o fluxo atualizado e nas propostas cujo fluxo de validação já o incorpora. Os onze commits das três propostas abertas em 4 de dezembro de 2026 conservam o formato em que chegaram ao GitHub. A transição identifica cada um pelo código completo. Todo novo commit dessas propostas segue o padrão acima. As sete revisões já integradas à `main` têm um índice que reconstrói o que cada uma entregou. [Histórico das primeiras publicações](REGISTRO.md#historico-publicacoes)

## Recomeçar

Para reproduzir um plano, comece em W01 ou D01 no mestre correspondente e avance somente com a evidência de cada etapa. O README de reconstrução de ponta a ponta, previsto em E39, depende das medições reais e do ensaio em instalação limpa. A cópia inicial de recuperação é privada e fica fora da rotina de sincronização. O procedimento de restauro acompanha o kit de backup entregue ao responsável.

Nesta edição, o kit privado promove o plano Jellyfin ao destino de recuperação original e preserva a edição `297b795` numa pasta irmã. Cada geração deve abrir os dois mestres ao restaurar em pasta vazia. A recuperação do catálogo do servidor, do progresso e da mídia pessoal tem um percurso próprio em JF08.

## Ensaios reproduzíveis sem os computadores físicos

O teste de autorização exercita um recurso fictício. Os ensaios de contexto, de busca e de custo usam exemplos ou a amostra editorial já revisada. Execute os comandos a partir da raiz. O ensaio de busca usa SQLite com a extensão FTS5.

~~~sh
python3 testar_guardrails.py --check
python3 ensaios/calibrar_contexto.py --check
python3 ensaios/ensaio_busca.py --check
python3 ensaios/economia_codex.py --check
python3 ensaios/amostra_codex.py --check
python3 ensaios/economia_codex.py resumir ensaios/registro-codex.csv
~~~

Para consultar qual modelo deve escrever uma ficha, use `python3 ensaios/economia_codex.py rota ficha`. O projeto confiável no Codex pode carregar a preferência Luna High Standard da [configuração](.codex/config.toml).


### Conferir uma distribuição dos diagramas

A [edição 1.3.2](olivia/CHANGELOG.md) tem inventário fechado. A conferência local inclui o manifesto, seus hashes e a lista de arquivos. Ao preparar uma nova edição, revise as saídas, a privacidade, a lista de caminhos, o hash do manifesto em `sincronizar.py` e o registro. Preserve arquivos manuais e use uma área nova para reconstruir. [Guia de reprodução](olivia/laboratorio/reproducao.md)

Um sincronizador anterior pode recusar os caminhos novos por não conhecê-los. Nesse caso, preserve a cópia e suas mudanças. Confira a revisão remota em uma cópia de trabalho nova e reconcilie antes de prosseguir. Não desative as verificações.
