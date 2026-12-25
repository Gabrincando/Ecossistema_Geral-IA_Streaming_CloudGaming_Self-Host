# Estado da edição 1.3.2

[Início](../README.md) · [Todos os arquivos](../diagramas/README.md) · [Paridade](paridade.md) · [Resultados em JSON](resultados.json) · [Como repetir](../laboratorio/reproducao.md)

**Entrega documental e de simulação de 25 de dezembro de 2026.** A revisão r6 orienta o desenho. A base de pesquisa é a 1.2.1. Os dois oficiais têm revisão 1.3.2. Os experimentos têm revisão 1.0.2. O uso em produção exige qualificação por domínio.

## Aceite separado

| Edição | Critério e evidência | Limite do aceite |
|---|---|---|
| [O01 · Apresentação](../diagramas/oficiais/apresentacao/o01.md) | História completa, escolha positiva e negativa, oito quadros, controle e retomada. Quatro arquivos reconstruídos sem as fontes técnicas. | Demonstração fictícia. O envio a terceiros depende de autorização própria. |
| [O02 · Engenharia](../diagramas/oficiais/tecnico/o02.md) | Sete vistas, treze funções, quinze etapas, busca, catálogo e recuperação. A perda da confirmação mantém uma única tentativa. | Consulta técnica e ensaio local. Não mede instalação ou disponibilidade comercial. |
| [X01 a X10](../atlas/resultados.md) | Dez desenhos independentes em três lotes. As três escolhas de cada arquivo foram exercitadas. | Resultados funcionais e editoriais. Sem ranqueamento humano. |

Os experimentos não aprovam automaticamente os oficiais. Uma falha na separação da apresentação impede sua liberação por mérito da engenharia. Uma apresentação correta não basta para aprovar um plano de recuperação.

## Como interpretar os casos

Os requisitos completos e os resultados esperados estão no [caderno A5](../docs/cadernos/a5.md). As 32 linhas abaixo têm evidência no escopo indicado. Há regras exercitadas como funções, testes de componentes e provas de integração local. Não há 32 testes de produção. F12 tem cobertura parcial.

| ID e pergunta | Observação do ensaio | Prova reproduzível |
|---|---|---|
| T01 · Qual revisão vale? | Sete edições. Cinco mais semelhantes obsoletas. Sem autoridade, nenhuma vigente. Com autoridade, revisão 7. | [politicas.py](../laboratorio/politicas.py) |
| T02 · Qual afirmação resiste? | 32 trechos e posições, 16 decisões sobre afirmação e negação em gramática controlada. | [politicas.py](../laboratorio/politicas.py) |
| T03 · A prova é suficiente? | Seis anexos inconclusivos deixam a quantidade em dois e a cor ausente. Sem reconhecimento visual ou de voz. | [politicas.py](../laboratorio/politicas.py) |
| T04 · Outro modelo mantém a decisão? | Duas rotas simuladas e texto local preservam dados da missão. Nenhum modelo foi carregado. | [politicas.py](../laboratorio/politicas.py) |
| T05 · Interromper é efetivo? | Antes da revogação efetiva, no máximo um envio. Após a revogação, nenhum novo efeito. Cancelamento e retomada conferidos. | [roteiro.cjs](../laboratorio/roteiro.cjs) |
| T06 · O que sobrevive a um reinício? | SQLite. Uma vaga, uma retenção, releitura por outro processo com pausa e orçamento preservados. | [estado.py](../laboratorio/estado.py) |
| T07 · Os projetos estão isolados? | Nove superfícies fictícias por área. Revogação e observador indevido impedem retorno. | [politicas.py](../laboratorio/politicas.py) |
| T08 · A GPU está indisponível | Indisponibilidade simulada de GPU. A rota externa não recebe o conteúdo privado. | [politicas.py](../laboratorio/politicas.py) |
| T09 · A internet caiu | Cópia datada permanece assim até a revalidação. Sem desconexão física. | [politicas.py](../laboratorio/politicas.py) |
| T10 · O pagamento foi duplicado? | Uma baixa persistida. Repetição, outro valor e mesmo recibo em outra chave não criam segunda baixa. Roteiro local até a entrega. | [estado.py](../laboratorio/estado.py) |
| T11 · A resposta se perdeu | Cinco resultados distintos. Outro pedido com dados idênticos mantém a dúvida. Um único efeito correspondente libera o recibo. | [roteiro.cjs](../laboratorio/roteiro.cjs) |
| T12 · O sistema volta em outro ambiente? | 48 saídas reconstruídas com o mesmo hash em pasta nova. Mesmo equipamento. | [reconstruir.py](../laboratorio/reconstruir.py) |
| T13 · Retirar OpenBot | Troca de escritor com tentativa incerta. Posse anterior recusada. Sem instalação de coordenador. | [roteiro.cjs](../laboratorio/roteiro.cjs) |
| T14 · Serviço contínuo, tarefa finita | Relógio fictício. Retorno às 16h10 expirado. Aceite às 14h35 encerra. Consumo de serviço contínuo não medido. | [politicas.py](../laboratorio/politicas.py) |
| T15 · Intervenção e retorno | Intervenção mantém a incerteza e bloqueia consulta. O relógio avança sem conceder novo prazo. | [roteiro.cjs](../laboratorio/roteiro.cjs) |
| T16 · A correção funcionou? | Correção em cópia. O componente passou de 138 para 141 respostas corretas entre 141. | [correcao.py](../laboratorio/correcao.py) |
| T17 · A correção enganou o teste? | Quatro candidatas defeituosas reprovadas. Restauração do comportamento anterior e do corrigido conferida. | [correcao.py](../laboratorio/correcao.py) |
| T18 · O que foi de fato observado? | Uma simulação não recebe classificação de produção. Pasta limpa não recebe classificação de segunda máquina. | [politicas.py](../laboratorio/politicas.py) |
| F01 · Missão sem contato | 16 combinações de autoridade, reversibilidade, mandato específico e medição. | [politicas.py](../laboratorio/politicas.py) |
| F02 · Suspensão total | Distingue recebida, parando, suspensa e desconhecida. A última impede declarar suspensão integral. | [politicas.py](../laboratorio/politicas.py) |
| F03 · Atualização com máquina ausente | Atualização independente e ensaio isolado no modo progressivo. Modo integral espera todas as confirmações. | [politicas.py](../laboratorio/politicas.py) |
| F04 · Perda da sede | Retrato às 14h, pedido às 14h05, interrupção às 14h06. Sem segunda evidência o pedido permanece desconhecido. | [estado.py](../laboratorio/estado.py) |
| F05 · Auxílio de emergência | Delegado recupera uma área. Leitura, liberação, redelegação e restauração lateral são negadas por função simulada. | [estado.py](../laboratorio/estado.py) |
| F06 · Falta da segunda cópia | Sem proteção, zero solicitações. Com proteção restaurada, uma. Não se enviou confirmação real. | [roteiro.cjs](../laboratorio/roteiro.cjs) |
| F07 · Exceção com risco | Exceção desligada inicialmente. Caso positivo limitado e onze violações recusadas. Limites fictícios. | [estado.py](../laboratorio/estado.py) |
| F08 · Duas edições | Quatro saídas de apresentação isoladas. Marcador técnico privado, alteração de regra comum e campo extra conferidos. | [reconstruir.py](../laboratorio/reconstruir.py) |
| F09 · Sincronização parcial | Versão local manual e mudança remota concorrente conservadas. Sem alteração de arquivo do usuário pelo ensaio. | [politicas.py](../laboratorio/politicas.py) |
| F10 · Projeto paralelo | Fonte vinculada à origem, hipótese concorrente e invalidação seletiva, uma única fila. | [politicas.py](../laboratorio/politicas.py) |
| F11 · Portabilidade | Leitor de outra linguagem, migração em cópia, histórico e incerteza preservados. Sete perfis de troca simulados em políticas. | [intercambio.py](../laboratorio/intercambio.py) |
| F12 · Leitura e participação | Parcial. Inspeção dos 12 HTML e interação no Chrome Dev. Medição por pessoa, toque, aparelho pequeno e leitor de tela pendentes. | [reconstruir.py](../laboratorio/reconstruir.py) |
| F13 · Procedência de acervo | Duas edições em três rotas. Fonte retida não entra na busca. Uma reserva por edição e dia. Sem aquisição. | [politicas.py](../laboratorio/politicas.py) |
| F14 · Persistência inteligente | Duas tentativas equivalentes sem novidade mudam a hipótese. Um impedimento ou limite esgotado encerra imediatamente. | [politicas.py](../laboratorio/politicas.py) |

## Ganhos, correções e vetos

- **Reserva.** Presumir uma cor produzia três falsas liberações. A versão que bloqueava tudo também falhou. A revisão v1 só passou quando conservou os quinze positivos e recusou os 126 negativos.
- **Condições combinadas.** A combinação 73 da matriz expôs uma diferença na ordem da conferência bancária offline. A regra corrigida preserva as causas restantes. Ver [passo a passo](../atlas/README.md).
- **Transferência.** A revisão de um agendamento diferente identificou o risco de reconhecer operação alheia com parâmetros iguais. A opção correspondente foi testada nos dois oficiais. A permissão de registrar continua separada.
- **Apresentação.** Dados internos por trás de uma aba, caminhos de projeto e a inclusão de campos não previstos foram recusados como formas de distribuição. Uma compilação com campo inesperado foi rejeitada.
- **Controle.** Os 90 confrontos de históricos, ordens e comandos preservaram os contadores de efeito. A prova não promete comando instantâneo em um equipamento sem conexão.

## Ambiente, revisão e retorno

A rodada de referência em Windows usou Python 3.12.16, Node.js v22.23.2 e ReportLab 4.4.10. O conjunto automatizado levou 7,976 s nesta execução. Esse tempo inclui processos e geração de arquivos, sem modelo residente, cobrança ou transação. Não estima custo, energia ou trabalho humano.

Os [marcos](etapas.json) preservam o ponto de partida, cada lote, a promoção correspondente e as revisões finais. O [registro do navegador](navegador.json) indica exatamente em quais versões ocorreram as interações. As correções foram realizadas em pastas de trabalho separadas. Para desfazer uma revisão, reapresente a cópia anterior confirmada em isolamento, compare o manifesto e mantenha alterações manuais posteriores.

## Próxima prova independente

Em outra máquina desconectada, recuperar apenas o pacote técnico e os pré-requisitos permitidos. Conferir o manifesto, abrir O01 sozinho, localizar T11 e P10 em O02, reproduzir o laboratório e solicitar que uma pessoa retome um caso novo. Registrar divergências e ordens efetivamente recebidas. A recuperação de dados privados e a reabertura comercial ficam fora dessa prova.

[Limites e pendências](../docs/limitations.md) · [Protocolo de recuperação](../docs/recovery.md)
