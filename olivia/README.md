# Oliv’IA

**Uma arquitetura de IA local para acompanhar decisões, controlar ações e recuperar trabalho interrompido.**

[Começar em dois minutos](docs/getting-started.md) · [12 diagramas](diagramas/README.md) · [Arquitetura](docs/architecture.md) · [Laboratório](laboratorio/README.md) · [Recuperação](docs/recovery.md)

[![Pedido A17. Do cadastro das duas aves à confirmação da entrega, com pausa para recuperar uma reserva.](diagramas/oficiais/apresentacao/o01.svg)](diagramas/oficiais/apresentacao/o01.md)

> **Edição 1.3.2** · Português · HTML independente · PDF vetorial · Markdown editável
>
> Esta edição contém simuladores e provas locais. A infraestrutura de produção é uma proposta com critérios de implantação.

## Experimente

Abra o [HTML de apresentação](diagramas/oficiais/apresentacao/o01.html) em um navegador local. No GitHub, baixe o arquivo individual para executar a interação. Para ler sem executar código, use o [PDF da apresentação](diagramas/oficiais/apresentacao/o01.pdf) ou o [Markdown](diagramas/oficiais/apresentacao/o01.md).

1. Uma cliente pede duas aves brancas para sábado. O que o cadastro realmente prova?
2. Confira as unidades, envie uma única solicitação e perca a resposta no simulador.
3. Assuma o controle. Compare uma consulta vazia com um recibo compatível. Observe os contadores de envios e confirmações.

**Para apresentar**, leve apenas a [pasta da demonstração](diagramas/oficiais/apresentacao/o01.md). O HTML funciona sozinho. A distribuição não contém dados reais da loja ou instruções administrativas.

## Escolha o percurso

| Quero | Abra | Resultado |
|---|---|---|
| Entender a decisão | [Apresentação](diagramas/oficiais/apresentacao/o01.md) | Separar o pedido, a prova, a reserva e o crédito |
| Construir a partir de uma máquina vazia | [Arquitetura técnica](diagramas/oficiais/tecnico/o02.md) | Ver sete perspectivas, responsabilidades e dependências |
| Avaliar uma mudança | [Atlas](atlas/README.md) | Comparar vinte estudos e dez experimentos com critérios distintos |
| Reproduzir uma falha | [Laboratório](laboratorio/README.md) | Observar uma versão defeituosa, uma correção e uma contraprova |
| Retomar com outro agente | [Guia de recuperação](docs/recovery.md) | Encontrar a última confirmação e a primeira ação segura |
| Ver o que foi verificado | [Cobertura](verificacao/cobertura.md) | Distinguir ensaio local, referência histórica e lacuna |

## O que permanece estável

- O projeto conserva a intenção, a versão, a permissão e as evidências. Outros agentes e ferramentas precisam respeitar o mesmo contrato.
- Uma ordem de pausa recebida continua valendo depois de uma troca. Uma máquina sem contato tem estado desconhecido até confirmar a ordem.
- A mesma informação pode ser encontrada por várias entradas. Sua autoridade depende da fonte e da revisão.
- Cada destino precisa de confirmação própria. Uma cópia local e uma remota podem estar em estados diferentes.

[Guia completo](docs/navigation.md) · [Mudanças](CHANGELOG.md) · [Privacidade](docs/privacy.md) · [Limites](docs/limitations.md) · [Como reconstruir](laboratorio/reproducao.md)
