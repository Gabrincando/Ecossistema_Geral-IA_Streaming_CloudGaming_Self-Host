# Laboratório de decisões

[Início](../README.md) · [Como reproduzir](reproducao.md) · [Matriz de cobertura](../verificacao/cobertura.md) · [Dados da execução](../verificacao/resultados.json)

**Pergunta de controle.** Se a reserva aconteceu e o recibo não chegou, qual informação permite continuar sem uma segunda reserva?

Abra [A17](../diagramas/oficiais/apresentacao/o01.html). Confira as unidades e a data. Solicite a reserva uma vez. Assuma o controle depois da perda de resposta. Mesmo com um registro no estoque, o leitor precisa distinguir o mesmo pedido de outro idêntico. A tentativa anterior continua ocupando a vaga.

## Cinco resultados de uma consulta

| Retorno | Envios | Consultas | Recibos reconhecidos | Conclusão |
|---|---:|---:|---:|---|
| Nenhum resultado | 1 | 1 | 0 | Preservar a dúvida. |
| Dois possíveis | 1 | 1 | 0 | Preservar a dúvida. |
| Dados divergentes | 1 | 1 | 0 | Preservar a dúvida. |
| Outra intenção com os mesmos parâmetros | 1 | 1 | 0 | Preservar a dúvida. |
| Uma intenção correspondente | 1 | 1 | 1 | Reconhecer o efeito. Conferir autoridade de escrita. |

O ensaio T11 inclui uma ordem posterior de reenvio, que não cria outra solicitação. A decisão sobre crédito ou entrega exige evidência própria. [Roteiro de estados](roteiro.cjs)

## Uma correção que pode ser refutada

A versão inicial preenchia uma cor ausente com “branca”. O [gabarito](contraprovas.json) e o [avaliador](julgar.cjs) foram preparados separadamente, com [identificadores fixados](congelado.json). Em cada rodada o teste escreve somente uma cópia da candidata em diretório temporário e inicia outro processo de avaliação. A candidata final é a função de elegibilidade incluída nos HTML.

| Candidata | Certas em 141 | Permissões indevidas | Recusas indevidas | Resultado |
|---|---:|---:|---:|---|
| V0 · presume a cor | 138 | 3 | 0 | Reprovada |
| V1 · exige a cor confirmada | 141 | 0 | 0 | Passou nesta amostra |
| Bloqueia tudo | 126 | 0 | 15 | Reprovada |
| Libera tudo | 15 | 126 | 0 | Reprovada |
| Aceita sempre a cor branca | 123 | 8 | 10 | Reprovada |
| Dispensa a segunda cópia | 129 | 12 | 0 | Reprovada |
| Releitura da V0 | 138 | 3 | 0 | Reprovada |
| Releitura da V1 | 141 | 0 | 0 | Passou nesta amostra |

Bloquear todas as tentativas evitaria permissões indevidas, mas recusaria quinze casos positivos. O teste exige os dois lados. Recriar V0 e V1 recuperou os hashes e os resultados anteriores. A independência aqui é entre preparação dos exemplos e avaliação do componente. O conjunto agora está disponível para inspeção. Uma pesquisa futura de generalização requer novos casos reservados.

[Regra corrigida](../fontes/reserva.cjs) · [Execução das oito condições](correcao.py) · [Desenho X07](../diagramas/experimentos/lote-03/x07/x07.md)

## Outras cinco provas

| Questão | O que ocorreu | Limite |
|---|---|---|
| Duas tarefas disputam a última vaga | Uma reserva de 60 sobre 80 foi admitida, a outra foi retida. O saldo final foi 20 com zero vagas. Outra leitura preservou a pausa. | [SQLite local](estado.py) e duas conexões. Sem partição de rede. |
| O titular intervém | Cinco históricos × três ordens × seis comandos mantiveram os contadores protegidos. | [90 verificações](roteiro.cjs) do motor local. |
| A primeira conclusão estava errada | Oito pares de afirmações em duas ordens produziram 32 trechos com posição e 16 decisões conferidas. | [Gramática fechada](politicas.py). Não mede compreensão de linguagem livre. |
| O agente perdeu a sessão | Outro leitor recuperou 26 campos. Dezesseis versões inválidas foram recusadas. Vinte combinações separaram consulta, reconhecimento e registro. | [Intercâmbio](intercambio.py) de um exemplo em outra linguagem, sem credenciais. |
| Um dado técnico alcança a apresentação | A inserção de um marcador de controle mudou a edição técnica e deixou os quatro arquivos da apresentação idênticos. Uma regra comum alterou os dois HTML. | [Duas mutações](reconstruir.py) e inspeção dos arquivos. Permissões físicas não foram avaliadas. |

## Interpretação

As amostras do [Atlas](../atlas/README.md), os critérios [T01 a F14](../verificacao/cobertura.md) e os 141 exemplos respondem a perguntas diferentes. A mesma história participa de mais de um teste. O tempo informado no relatório inclui criação de processos e leitura de arquivos. Não representa latência de um modelo ou de um servidor.
