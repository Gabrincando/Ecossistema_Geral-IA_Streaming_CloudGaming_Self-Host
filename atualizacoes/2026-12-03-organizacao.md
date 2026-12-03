---
data: 2026-12-03
tipo: organizacao
estado_da_mudanca: aplicada_e_conferida_com_excecoes
revisao_do_usuario: pendente
pull_request_da_operacao_original: null
commit_da_operacao_original: null
---

# Organização das pastas e migração do controlador

## Efeito para o usuário

O ecossistema passou a separar planejamento, código, dados de conversas, modelos, kits e registros de execução. Cada uma das três raízes tem um README curto como entrada. O controlador Oliv’IA e seus dados foram migrados em conjunto, mantendo o atalho de uso e a identificação das sessões anteriores.

A mudança facilita encontrar o plano, as conversas e as evidências antigas. A validação realizada cobre esta reorganização; não equivale à conclusão de todas as funções de IA ou à qualificação de um novo modelo.

## Por que foi feita

A organização anterior misturava documentos extensos, instalações, arquivos de execução e históricos. Algumas pastas aparentemente antigas ainda eram usadas pelo controlador ou pelo Windows. A migração separou esses usos antes de arquivar os conjuntos substituídos.

## O que mudou

| Área | Mudança | Estado |
|---|---|---|
| Planejamento | Manuais, pesquisas, estado e histórico ganharam áreas próprias; os textos anteriores foram preservados | Aplicado e conferido |
| Controlador Oliv’IA | Código, ferramentas e dados passaram a ter destinos separados; referências e atalho foram atualizados | Aplicado e conferido sem nova inferência |
| Sessões | As 56 sessões anteriores conservaram sua identificação e seus conjuntos de arquivos | Preservação conferida |
| Backup de planejamento | Duas gerações foram separadas dos kits e recuperadas em destinos de ensaio | Recuperação demonstrada para esses pacotes |
| Fontes e protótipos | O código-fonte do TaskTrove e um protótipo antigo de controle do Sunshine foram classificados e movidos | Aplicado e conferido |
| Modelos | Cinco arquivos GGUF foram identificados por hash em catálogo comum | Conferido sem carga dos modelos |
| Aplicativos registrados | Instalações dependentes do Windows e caminhos de mídia foram preservados como exceções | Sem migração indiscriminada |

Os [mestres do PC](../PC-PRINCIPAL.md) e do [Dell](../DELL.md) continuam identificando as duas frentes do projeto. A organização local tem seus relatórios próprios; esta nota não significa que todos os arquivos locais foram publicados no repositório.

## Como foi conferido

| Verificação realizada | Resultado registrado | Limite |
|---|---|---|
| Cobertura do inventário anterior | 76.126 arquivos regulares e seis links de teste localizados; nenhum original sem destino de preservação | Não é leitura semântica de cada biblioteca, modelo ou conversa |
| Navegação integrada | 386 referências locais examinadas, sem âncora ausente e com uma lacuna documental anterior conhecida | Os históricos preservam seus caminhos e contexto de origem |
| Controlador e entrada real | Painel e atalho abriram sem carregar modelo e encerraram seus recursos de teste | Não comprova desempenho ou qualidade de inferência |
| Recuperação de planejamento | Duas gerações recuperadas separadamente, com 72 e 73 arquivos conferidos | Não constitui backup operacional completo do ecossistema |
| Recusa de recuperação insegura | Hash incorreto e destino ocupado foram recusados nos ensaios | Não autoriza restaurar sobre dados novos |
| Estado histórico | 24 coleções preservadas, incluindo 1.009 artefatos e 28 autorizações com seus valores anteriores | Nenhuma autorização consumida foi reativada |
| Serviços e recursos ao término | Recursos de IA dos testes encerrados; Sunshine e Tailscale observados ativos | Disponibilidade no iPhone não foi testada novamente nesta rodada |

Cinco diferenças de tamanho apareceram entre o inventário inicial e o encerramento normal da sessão. Elas foram reconciliadas usando os arquivos fechados, as cópias e os destinos. Não se afirma que exista uma cópia integral de cada estado anterior ao encerramento.

## Correções e pontos para revisão

Durante os ensaios, uma recuperação tentou atualizar uma cópia de um estado legado. O resultado foi preservado no registro do teste, os bytes fechados foram restabelecidos e a recuperação foi ajustada para não reescrever esse legado. Dois testes específicos passaram, cobrindo o legado e as sessões novas.

Um teste sintético de caminho longo excedeu seu tempo de espera. A tentativa original foi preservada e a correção ficou limitada ao ensaio; isso não alterou o limite de inferência usado em produção.

Permanecem estas exceções:

- Algumas instalações e pacotes mantêm os caminhos exigidos pelos registros do Windows ou pelos programas.
- Um documento já referenciado na pesquisa não foi encontrado na origem. A lacuna continua registrada; nenhum substituto foi inventado.
- Pastas vazias e estruturas de testes não foram removidas em massa. Uma remoção adicional de pasta vazia foi recusada pela política automática da ferramenta e não foi tentada por outro meio.
- A sincronização existente do Drive foi mantida. Esta execução não comprova sincronização remota nem recuperação independente contra falha do disco.

## Recuperação

Os relatórios locais incluem cópias anteriores, hashes, mapa de origem e destino e recuperação por fase. O procedimento do controlador foi conferido sem ser aplicado; outras recuperações documentais foram demonstradas em pastas isoladas.

Uma reversão precisa começar pela comparação do estado atual com o registro da migração. Deve preservar sessões e alterações posteriores, interromper diante de divergências e jamais substituir dados novos por uma cópia antiga sem reconciliação.

## Próxima ação

Retomar **E23/E03**: conferir a rota real do atalho até o modelo e a recuperação necessária para a próxima alteração. Um piloto de inferência depende dessa conferência; a organização não instala modelos, ativa MTP ou amplia permissões.

## Origem e revisão

Fonte: relatório local **“Reorganização do ecossistema — registro da execução”**, de 03/12/2026, incluindo os relatórios e resultados das fases A a F. Esta nota contém uma síntese para revisão; os registros completos permanecem no acervo local autorizado.

**Revisão do usuário: pendente.** Não há pull request ou commit identificado para a operação local original. O pull request que introduz esta nota registra sua publicação documental, separada da publicação dos arquivos operacionais e da sincronização entre destinos.
