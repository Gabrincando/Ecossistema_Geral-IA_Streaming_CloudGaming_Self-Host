# Como uma regra chega aos arquivos

[Arquitetura](../docs/architecture.md) · [Mapa entre recurso e código](../docs/feature-map.md) · [Reconstruir](../laboratorio/reproducao.md)

A fonte editável para produzir as quatro saídas é o conjunto de dados e funções desta pasta. As notas Markdown distribuídas também contêm um desenho Mermaid editável. Mudanças feitas em uma cópia de leitura precisam voltar à origem antes de gerar outra edição.

| Camada | Entrada | Saída |
|---|---|---|
| História | [Apresentação](apresentacao.py), [regra](reserva.cjs), [máquina de estados](motor.js) | Pedido A17 e efeitos separados |
| Engenharia | [Sete vistas](arquitetura.py), [contratos](contratos.json), cadernos de implantação e inventário e tabelas do Atlas | Funções, provas e pesquisa da versão técnica |
| Alternativas | [Seleção](experimentos.py), [grupo 1](grupo1.py), [grupo 2](grupo2.py), [grupo 3](grupo3.py) | Um desenho independente para cada hipótese |
| Apresentação visual | [Geometria](grafico.py), [estilo](tema.css), [painel](painel.js), [página](pagina.py) | SVG, controles e HTML sem recursos externos |
| Leitura | [Edições](edicoes.py) | PDF com texto pesquisável e MD com Mermaid e tabelas |
| Montagem | [Gerador](gerar.py) | Árvore nova, sem substituir uma anterior |

## Estrutura de uma vista

Cada vista possui título, pergunta, legenda, regiões, elementos, ligações e notas. Um elemento tem identidade, posição, ícone, título, responsável, prova e resposta à falha. Uma ligação nomeia origem, destino, dado enviado, dado omitido, autorização, confirmação e retorno. A identidade é local à vista. Use o número da vista e o ID em conjunto. As funções A01 a A13 conservam significado entre vistas.

O01 é uma entrada explicitamente enumerada pelo gerador. O pacote de apresentação é montado sem os dados de O02. [Prova de isolamento](../laboratorio/reconstruir.py)

## Intercâmbio entre ambientes

[Esquema JSON](esquema.json) · [Exemplo fictício](../laboratorio/retomada.json) · [Validação](../laboratorio/intercambio.py) · [Segundo leitor](../laboratorio/reler.cjs)

O esquema v1 representa o recorte de uma missão, uma cadeia de decisões, suas provas e uma tentativa. A regra adicional de consistência exige uma única área, revisão aplicável, histórico sem ciclo, referências válidas e nenhuma autorização efetiva importada. É um formato de exercício, limitado a uma tentativa e a um destino de laboratório. A permissão de gravar no exemplo é sempre falsa.

No ensaio, uma cópia v0 usa `envios`. A migração cria outra estrutura com `tentativas`. O leitor em outro processo recupera os mesmos 26 campos na ordem original, após inversão das listas e após migração. Uma quarta leitura reconhece o recibo sem gravar. Outros dezesseis exemplos são recusados.

## Regra para mudanças

Produza em diretório novo. Confira um caso válido e um caso que deve falhar. Refaça o isolamento da apresentação. Atualize a explicação, os critérios e os resultados. Compare os hashes por destino antes de substituir uma edição ativa. [Procedimento de paridade](../verificacao/paridade.md)
