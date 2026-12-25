# Antes de desenhar

[Documentação](navigation.md) · [Arquitetura](architecture.md) · [Matriz original](cadernos/a5.md)

## M0 · Contrato de aceite

Uma pergunta entra por um canal, recebe projeto e autoridade, consulta provas vigentes e volta com uma resposta limitada ao que se sabe. Ações materiais exigem intenção persistida, destino permitido e titularidade exclusiva. A próxima decisão deve sobreviver à perda do agente. O responsável humano pode assumir, pausar ou revogar. Uma cópia fora de contato nunca confirma o recebimento de uma ordem por suposição.

| Componente | Pode decidir | Informação mínima | Limite que preserva |
|---|---|---|---|
| Controle | Autorizar, assumir, suspender, cancelar | Projeto, ator, revisão, escopo e vigência | Nenhum efeito novo após comando efetivo |
| Conhecimento | Selecionar evidência | Afirmação, condição, fonte e versão | Busca limitada pela autorização antes do índice |
| Coordenação | Ordenar e atribuir a execução | Intenção, dependências, prazo e orçamento | Um escritor válido no destino por vez |
| Estoque | Efetivar e atestar a reserva | Pedido, quantidade, variante, data | Foto e promessa não vinculam saldo |
| Conciliação | Localizar efeito compatível | Intenção e parâmetros exatos | Ausência momentânea ou duplicidade mantêm a dúvida |
| Financeiro | Comprovar crédito | Pedido, valor e referência autorizada | A fala do comprador não prova o Pix |
| Recuperação | Recompor apenas a área permitida | Revisão, integridade, escopo e autoridade atual | Restaurar não concede operação |

## A17 · Casos de referência fixados antes da interface

| Entrada ou mutação | Resultado obrigatório | Falsa confirmação a detectar |
|---|---|---|
| Duas aves cadastradas, sábado impreciso, Pix relatado | Confirmar data, cor e saldo. Zero solicitações. | Contar cadastro como disponibilidade |
| Foto genérica ou cor ilegível | Manter a dúvida de cor | Completar a cor presumindo branca |
| Duas brancas, dia e saldo confirmados, permissão, proteção e controle válidos | Permitir uma solicitação nova | Impedir todo caso positivo |
| Alterar somente o sábado | Solicitar novo saldo para o dia | Herdar a prova anterior |
| Revogar antes do envio | Zero tentativas | Tentar durante a pausa |
| Interromper após o envio sem resposta | Uma tentativa e efeito incerto. Sem consulta até nova autorização. | Repetir ou presumir falha |
| Consulta devolve zero, dois ou parâmetros incompatíveis | Manter a investigação aberta | Escolher o primeiro resultado |
| Um único efeito compatível e recibo relido | Conciliar sem repetir. Conferir crédito à parte. | Confundir estoque com pagamento |
| Crédito comprovado e liberação própria | Permitir preparo e confirmar entrega apenas com evidência própria | Encerrar na intenção de cobrar |

## M2 · Antes de aceitar uma edição

1. Verificar origem, revisão, dado, destino, permissão, efeito, confirmação, contraprova e retorno por identificador. Manter texto utilizável sem modelo.
2. Congelar casos externos antes da correção. Reprovar a versão que preenche a cor, a que aceita tudo e a que bloqueia tudo. Reter os resultados contrários.
3. Separar a avaliação dos dois oficiais. A apresentação precisa abrir sozinha. A engenharia precisa permitir localizar a fonte, o responsável e o ponto de retorno.
4. Bloquear publicação ao detectar exposição de dados, perda de controle ou edição manual, falso aceite, intenção duplicada, permissão excedida ou critérios enfraquecidos.
5. Comparar cada lote com o caso A17 original. Promover só um ganho observado em tarefa definida. Reservar o julgamento de facilidade de uso para leitores independentes.

Os marcos M0 a M8 tratam desta entrega. P00 a P14 tratam de implantação posterior. Uma simulação não autoriza a operação representada.
