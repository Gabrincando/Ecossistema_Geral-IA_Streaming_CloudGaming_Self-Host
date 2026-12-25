# Arquitetura da Oliv’IA

[Guia](navigation.md) · [Vista técnica](../diagramas/oficiais/tecnico/o02.md) · [Contratos](cadernos/a1.md) · [Instalação futura](cadernos/a6.md)

![Controle, decisão local e destinos da Oliv’IA](../diagramas/oficiais/tecnico/o02.svg)

Uma conversa pode desaparecer. O próximo responsável precisa descobrir a meta, a autoridade, a versão válida, o último efeito confirmado e a primeira ação segura. O projeto conserva esse estado em registros legíveis. Os modelos são recursos substituíveis.

## Uma decisão em quatro perguntas

1. **O dado pode circular?** Identifique origem, finalidade, destinatário, local efetivo de gravação, observadores e acesso ainda vigente.
2. **A evidência é suficiente?** Exija uma versão aplicável, sujeito, data, condição, sinal, valor e trecho. Desafie a conclusão com uma fonte contrária.
3. **Há autoridade para executar?** Registre a intenção, os parâmetros, o limite e a posse exclusiva. Revalide a ordem antes de produzir o efeito.
4. **O destino confirmou?** Diferencie envio, resultado, leitura e aceite. Com resultado incerto, preserve a intenção e interrompa a repetição.

O exemplo A17 começa com duas aves cadastradas. A equipe confere as unidades e o sábado. Só depois envia a reserva. Perder a resposta desloca a pergunta de disponibilidade para conciliação. O último recibo válido e a fonte financeira respondem a perguntas diferentes.

## Sete vistas do mesmo modelo

| Vista | Pergunta de engenharia | O que deve sobreviver |
|---|---|---|
| V1 · Contexto | Quem pode pedir ou interromper? | Projeto, titular, origem, ordem, revogação |
| V2 · Aplicações e dados | Qual registro decide cada assunto? | Estado do projeto, provas no destino, índices derivados |
| V3 · Componentes | Que responsabilidade cabe a cada parte? | A01 a A13, entradas, saídas e falhas |
| V4 · Sequência | Em que momento o efeito ficou incerto? | Chave da intenção, parâmetros e contadores |
| V5 · Implantação | O que pode falhar ao mesmo tempo? | Dependências físicas, cópias independentes, guia sem rede |
| V6 · Ciclo documental | O que uma correção invalida? | Versão anterior, procedência, acesso e derivados |
| V7 · Decisões | Por que seguir, reduzir ou aguardar? | Alternativa, regra, teste de refutação e retorno |

## Persistência e portabilidade

O modelo proposto separa estado durável, trilha de evidências e estruturas reconstruíveis. A autoridade sobre fatos continua no domínio que os produz. Uma resposta do modelo é derivada.

| Elemento | Portador proposto | Reconstrução ou transferência |
|---|---|---|
| Missão | Registro com versão, dono, prazo, orçamento e última ordem | Carregar sob a política atual e retomar só a parte elegível |
| Efeito | Intenção e comprovante próprios do destino | Comparar identidade e parâmetros antes de nova tentativa |
| Conhecimento | Texto com revisão, licença, trecho e localizador | Reindexar por área, sem importar credenciais |
| Ferramenta | Contrato de capacidades e limites | Testar o novo adaptador com o mesmo caso positivo e negativo |
| Equipamento | Perfil de recursos medidos e rotas alternativas | Refazer o inventário no destino e repetir a prova com carga representativa |
| Recuperação | Kit técnico, dados por domínio e autoridade separada | Restaurar isoladamente e conferir o que cada pessoa pode fazer |

### Uma missão por intenção

O trabalho pronto passa à execução por atribuição exclusiva. Ele pode aguardar uma pessoa, um evento ou uma reconciliação. **Suspensão** impede novos efeitos abrangidos. **Cancelamento** encerra a continuação e preserva o que já aconteceu. A conclusão exige provas do estado final. O próximo agente pode receber uma ficha de trabalho sem receber credenciais, poderes de escrita ou histórico irrelevante.

Uma fonte nova retorna à ideia original. Uma hipótese concorrente recebe cópia de trabalho, revisão-base e teste próprios. Uma correção do responsável invalida somente o que dependeu do fato substituído. A promoção exige revisão dos conflitos. [Regras de coordenação](coordination.md)

## Como sair do zero

| Etapas | Objetivo | Prova mínima |
|---|---|---|
| P00 a P03 | Inventariar, proteger a referência, definir áreas e persistir intenções | Recuperar uma tarefa sem a conversa original e rejeitar o escritor antigo |
| P04 a P08 | Reconstruir busca e projetos, qualificar ferramentas, autonomia e primeiros usos | Retomar aprendizagem, pesquisa e programação com provas separadas |
| P09 | Qualificar notebook, rede, mídia e serviços domésticos | Medir no próprio equipamento sem herdar valores do PC |
| P10 e P11 | Sobreviver à perda da sede e proteger a operação comercial | Restaurar a área isolada e impedir nova obrigação sem proteção |
| P12 a P14 | Estender, manter e substituir o necessário | Repetir o percurso com uma peça trocada e reverter sem perder trabalho humano |

O caderno [A6](cadernos/a6.md) contém as etapas e suas saídas. Uma distribuição portátil e um instalador para Windows são alternativas para a implantação futura. Esta entrega oferece artefatos locais e um gerador reproduzível. Não inclui instalador executável, chaves, modelos, dados administrativos ou serviços implantados.

## Arquitetura implementada nesta edição

- O gerador em Python combina o [modelo](../fontes/contratos.json) com os desenhos vetoriais, textos e estilos locais. Uma compilação separada produz a apresentação sem acesso aos cadernos técnicos.
- O HTML executa um [motor determinístico](../fontes/motor.js). O histórico é uma sequência de comandos sintéticos repetíveis. Uma cópia opcional pode permanecer na sessão da aba.
- O laboratório usa diretórios temporários, processos separados e SQLite local. A simulação isola o comportamento observável. Não comprova infraestrutura distribuída, autenticação no sistema operacional ou disponibilidade permanente.
- O Markdown e o PDF preservam o percurso sem depender de execução. O [manifesto](../manifesto.json) identifica a edição. [Como reconstruir](../laboratorio/reproducao.md)
