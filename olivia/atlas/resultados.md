# Das alternativas aos oficiais

[Atlas](README.md) · [Critérios originais](../docs/cadernos/a3.md) · [Arquivos separados](../diagramas/README.md) · [Sequência e hashes](../verificacao/etapas.json)

A primeira referência tinha dois arquivos funcionais. A apresentação percorreu A17 até a entrega. A engenharia abriu as sete vistas e localizou a falha T11. Cada lote produziu seus próprios arquivos, uma prova de comportamento e uma revisão dos dois oficiais. Os números identificam o estudo de origem, sem definir a ordem dos lotes.

## Lote 1 · Uma condição por vez

**Antes.** A sequência deixava a comparação entre duas datas ou recibos a cargo do leitor. **Depois.** É possível comparar o mesmo ponto e localizar a primeira diferença. Seis variações cobrem cor, sábado, zero retornos, uma correspondência, duas correspondências e divergência. Os casos ambíguos podem ser resolvidos por leitura posterior com o contador de envio em um.

| Desenho | Estudos | Escolha aplicável neste exemplo | Resultado do caso | Decisão editorial |
|---|---|---|---|---|
| [X01 · Do panorama ao pedido](../diagramas/experimentos/lote-01/x01/x01.md) | 01 + 20 | Perguntar a cor | A primeira pendência é a cor. Depois de confirmada, ainda falta comprovar o saldo do sábado. A distância ao centro não resolve a ordem. | Conservar o panorama como entrada opcional. O percurso ordenado continua visível. |
| [X02 · A mudança que fez diferença](../diagramas/experimentos/lote-01/x02/x02.md) | 02 + 04 | Dia 12 | O dia 12 admite solicitação. Para o dia 19 falta consultar o saldo. Trocar o dia após um envio preserva a dúvida da tentativa original. | Incorporar a variação de uma condição. Conservar o ramo original até uma adoção explícita. |
| [X05 · Onde a reserva parou](../diagramas/experimentos/lote-01/x05/x05.md) | 06 + 07 | Um compatível | Uma consulta sem resultado mantém uma tentativa e nenhum recibo. Uma leitura posterior compatível permite conciliar sem reenviar. | Incorporar a comparação dos recibos. Manter tentativa e efeito em campos distintos. |

[Comparador](../fontes/lote1.js) · [Seis provas](../laboratorio/lote1.cjs)

## Lote 2 · Uma ficha por várias entradas

**Antes.** Uma conclusão podia ser lida sem mudar a fonte. **Depois.** O leitor pode alterar a versão, o caminho e a autoridade. Três caminhos × duas datas × cinco condições produziram 30 casos. Houve três respostas aptas e doze negativas sem exibição da ficha. Os quinze casos restantes tinham informação insuficiente para avançar.

| Desenho | Estudos | Escolha aplicável neste exemplo | Resultado do caso | Decisão editorial |
|---|---|---|---|---|
| [X03 · Quem assume agora](../diagramas/experimentos/lote-02/x03/x03.md) | 03 + 15 | Origem confere | Recebimento, execução e aceite têm evidências diferentes. A delegação de leitura terminou sem conceder outra escrita. | Conservar as raias para explicar uma delegação. Mostrar nos oficiais o responsável por cada conferência. |
| [X04 · Da afirmação à fonte](../diagramas/experimentos/lote-02/x04/x04.md) | 05 + 10 | Revisão 7 | Só a revisão 7 associa as duas unidades à cor e ao sábado escolhido. A frase negativa foi preservada. | Incorporar trecho, edição e vigência ao painel de fonte. Reter contradições. |
| [X06 · O que pode atravessar](../diagramas/experimentos/lote-02/x06/x06.md) | 08 + 16 | Quatro campos | A consulta usa pedido, quantidade, cor e data. Um observador não permitido fecha a saída inteira. | Incorporar a comparação dos campos transmitidos e omitidos em um exemplo sintético. |
| [X10 · A fonte certa entre várias](../diagramas/experimentos/lote-02/x10/x10.md) | 14 + 17 | Título e revisão | As três entradas retornam F-17 na revisão 7. Se a autoridade não responde, a cópia não recebe status de vigente. | Incorporar a localização da mesma ficha por três entradas. Restringir a busca geral à engenharia. |

[Seleção da fonte](../fontes/lote2.js) · [Trinta combinações](../laboratorio/lote2.cjs)

## Lote 3 · Retomar sob outra responsabilidade

**Antes.** Só o responsável original demonstrava o percurso completo. **Depois.** É possível comparar escritor antigo, pausa, cópia antiga, atraso e confirmação. Nos cinco ramos há um único envio. Somente o último obteve o recibo. Um componente separado foi corrigido e confrontado com 141 exemplos.

| Desenho | Estudos | Escolha aplicável neste exemplo | Resultado do caso | Decisão editorial |
|---|---|---|---|---|
| [X07 · Antes e depois da correção](../diagramas/experimentos/lote-03/x07/x07.md) | 09 + 13 | Exigir evidência | A regra corrigida acertou 141 casos reservados. Presumir a cor falhou três vezes. Bloquear todas as reservas falhou 15 vezes. | Manter o ensaio de mutações no laboratório privado. Mostrar a razão da recusa sem distribuir o gabarito na apresentação. |
| [X08 · Troca de agente em andamento](../diagramas/experimentos/lote-03/x08/x08.md) | 11 + 18 | Substituto consulta | A posse 7 foi rejeitada após transferir a tarefa à posse 8. A troca não repetiu a tentativa e não removeu a pausa. | Incorporar o teste de sucessão, com pausa preservada e releitura da intenção. |
| [X09 · O que continua após a queda](../diagramas/experimentos/lote-03/x09/x09.md) | 12 + 19 | Ler o guia | O retrato das 14h permite abrir o guia. A17 ainda exige prova externa sobrevivente. A restauração por área não reabre a loja. | Manter a topologia operacional na engenharia. Levar à apresentação apenas a regra de não repetir o efeito incerto. |

[Sucessão](../fontes/lote3.js) · [Cinco retomadas](../laboratorio/lote3.cjs) · [Correção e contraprovas](../laboratorio/correcao.py)

## O que se comprovou

Os dez experimentos têm uso independente. Em prévia local, as três respostas de cada experimento corresponderam ao início do texto esperado. Nos oficiais, cada lote acrescentou a possibilidade de observar uma diferença que o painel anterior não exibia diretamente. As revisões posteriores corrigiram uma prioridade de causa, qualificaram os vínculos entre intenção e recibo e ampliaram as entradas de implantação.

Não há medição de que uma pessoa ficou mais rápida. Para comparar compreensão, mantenha fixos a tarefa e os dados, varie a ordem de apresentação e registre erro, tempo até a primeira resposta correta, ajuda e capacidade de retomar depois da interrupção. Um falso aceite veta a candidata mesmo com menor tempo. [Ficha de estudo](../templates/README.md)

[Relatório de cobertura](../verificacao/cobertura.md) · [Retorno das interfaces](../verificacao/navegador.json)
