# Decisões que orientam a edição

[Guia](navigation.md) · [Critérios anteriores à implementação](criterios.md) · [Histórico](../CHANGELOG.md)

A revisão de arquitetura **r6** reuniu o planejamento e os pareceres anteriores. A autorização posterior definiu a execução completa dos três lotes e a publicação no acervo local e no repositório privado. A versão dos simuladores e a da base de conhecimento são independentes.

| ID | Decisão | Alternativa considerada | Motivo e contraprova |
|---|---|---|---|
| D01 | Dois oficiais independentes | Uma aplicação única com uma aba restrita | Uma aba oculta ainda poderia carregar dados indevidos. Alterar um marcador privado deve deixar a apresentação idêntica. |
| D02 | Dois oficiais funcionais antes dos lotes | Construir todas as opções ao mesmo tempo | A referência permite atribuir mudanças a cada lote sem misturar o aceite dos oficiais. |
| D03 | Dez experimentos em três lotes | Selecionar só os estudos mais pontuados | Uma nota alta pode esconder uma decisão incorreta. Exigir prova positiva e negativa. |
| D04 | Modelo comum com saídas separadas | Manter três descrições independentes | A apresentação e a engenharia devem mudar da mesma forma quando uma regra compartilhada muda. |
| D05 | Controle humano por missão | Duração fixa universal | Uma tarefa pode terminar por meta, prazo, orçamento ou ordem. A perda de canal não renova permissões. |
| D06 | Autonomia por área e hipótese | Replicar uma fila para cada ideia | Fontes novas entram na mesma ideia. Hipóteses paralelas têm cópias de trabalho e promoção explícita. |
| D07 | Continuidade protegida da loja | Bloquear tudo por padrão ou operar sob risco silencioso | Catálogo e carrinho provisório podem continuar. Obrigações novas exigem proteção ou exceção delimitada. |
| D08 | Recuperação por domínio | Restaurar todos os dados com uma credencial comum | Uma ajuda de emergência pode recuperar uma loja sem acesso pessoal. Testar recusas laterais. |
| D09 | Implantação progressiva com suspensão integral disponível | Atualizar com estado remoto desconhecido | A parte compartilhada aguarda confirmação. No modo integral até a preparação espera. |
| D10 | Origem, intenção, efeito e leitura separados | Presumir sucesso por mensagem enviada | A confirmação pode atrasar ou se referir a outro objeto. Testar zero, um, dois e divergência. |

## Quando uma loja perde a segunda cópia

O padrão preserva consulta e carrinho provisório e impede nova venda, reserva ou cobrança. Na suspensão comercial integral, mantenha apenas aviso e catálogo seguro se permitido. Perda de controle ou integridade requer parada.

**Exceção desligada por padrão.** Apenas o titular pode autorizar risco previamente delimitado. A escolha deve avisar que pedidos ou cobranças podem deixar de ser recuperáveis. Defina loja, canal, janela, quantidade e valor. Reserve vaga e valor de forma conjunta. Pare na primeira restrição atingida, na perda de medição, na revogação, na suspensão ou no retorno da proteção. Não renove automaticamente. Uma tentativa incerta continua ocupando os limites.

A prova de laboratório usa números fictícios. Não há valor real de risco, regra de recuperação sem contato ou limite de indisponibilidade comercial definido nesta entrega.

## O que mudou em A17

A frase preliminar sobre duas aves disponíveis foi corrigida. O estado inicial comprova apenas o cadastro. A solicitação sem resposta acontece em outro instante. A confirmação de uma intenção de cobrança também foi separada da comprovação do efeito.

## Como revisar uma decisão

Preserve a revisão anterior, seu motivo e a origem da mudança. Identifique todos os derivados atingidos. Teste a condição que deveria continuar válida e a condição que deveria passar a ser negada. Atualize somente depois de conferir se o destino manteve o trabalho humano.

[Modelo reutilizável](../templates/README.md) · [Escopo de cada prova](../verificacao/cobertura.md)
