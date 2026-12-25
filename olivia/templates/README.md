# Modelos de documentação

[Guia](../docs/navigation.md) · [Exemplo de decisão](../docs/decisions.md) · [Critérios de revisão](../verificacao/cobertura.md)

**Comece pelo que alguém precisa fazer.** Identifique o programa em uma frase, ofereça uma primeira ação curta e deixe a prova e a recuperação acessíveis por links. Mostre o estado real da versão. Dispense promessas, números decorativos, dados pessoais e sinais de aprovação sem confirmação.

## Padrões adotados

| Referência editorial | Aplicação aqui |
|---|---|
| [Best README Template](https://github.com/othneildrew/Best-README-Template) | Entrada, uso, estrutura navegável e manutenção |
| [Mermaid](https://github.com/mermaid-js/mermaid) | Imagem de exemplo e fonte editável no mesmo ponto de entrada |
| [uv](https://github.com/astral-sh/uv) | Começo curto, detalhes técnicos em guias separados |
| [FastAPI](https://github.com/fastapi/fastapi) | Exemplo que produz uma consequência observável e caminho de aprofundamento |
| [Vite](https://github.com/vitejs/vite/blob/main/README.md) | Identificação do recurso em poucas linhas, indicada na revisão editorial |
| [GitHub CLI](https://github.com/cli/cli/blob/trunk/README.md) | Orientação por tarefa e limites de compatibilidade próximos do uso |

Os exemplos orientam a organização. O texto, o desenho e os exemplos deste projeto são próprios. A organização visual não modifica a visibilidade ou a licença dos materiais.

## Página inicial de um módulo

~~~markdown
# Nome do módulo

Uma frase com a tarefa e o público.

[Começar](caminho) · [Decisões](caminho) · [Recuperar](caminho)

## Primeiro uso
1. Abra o exemplo fictício.
2. Execute uma ação reversível.
3. Confira o efeito que deve aparecer e um sinal de erro.

## Estado desta edição
| Função | Teste e revisão | Limitação |
|---|---|---|
| Uma função | Prova verificável | O que falta medir |
~~~

## Ficha de um desenho

~~~markdown
# ID · Pergunta de decisão
Edição · público · revisão da regra · data

## Percurso
Intenção, origem, etapas, responsável e saída esperada.

## Selecione uma ligação
| De e para | Campo | Omissão | Permissão | Prova | Retomada |
|---|---|---|---|---|---|
| A e B | Mínimo | Dado retido | Ação específica | Recibo | Próximo passo |

## Comparação
Uma única variável, caso positivo, caso negativo e decisão de incorporação.
~~~

## Decisão com histórico

~~~markdown
# Dxx · Verbo e objeto
Estado · revisão-base · área · autoridade

- Pergunta e consequência de errar
- Fonte, trecho, revisão, cobertura e validade
- Alternativas comparadas pelo mesmo critério
- Opção adotada, motivo e contraprova que a faria mudar
- Revisão anterior, derivados afetados e reversão
- Próxima ação e prova de aceite
~~~

## Passagem de trabalho

~~~markdown
# Missão e revisão
Área · objetivo · responsável · quem pode assumir

| Controle | Valor verificado |
|---|---|
| Ordem, tempo e limite restantes | Medição e data |
| Tentativa e efeito | Identidade, parâmetros, recibo e dúvida |
| Acesso | Pode consultar, gravar ou executar? |
| Recuperação | Cópia, corte, dependências e autorização atual |
| Próximo passo | Ação única, prova de parada e responsável |
~~~

Uma ficha é um relato. Antes de agir, confira a autorização atual no destino. [Versão para intercâmbio](../fontes/esquema.json)

## Teste com uma tarefa inédita

1. Separe o gabarito da ficha de leitura. Use uma situação que não apareça no exemplo original.
2. Conserve o objetivo e altere uma condição. Registre resposta sem ajuda, evidência indicada e primeira ação.
3. Introduza uma contradição, retire o acesso e devolva apenas a consulta. Teste também um caso que deve avançar.
4. Marque a primeira falsa certeza, o motivo, a correção, o reteste e uma regressão possível. Registre tempo e necessidade de explicação somente se medidos.
5. Se houver participantes, separe o resultado humano da aplicação por agente. Exija consentimento e não registre identificadores pessoais nesta ficha.

### Aplicação nesta edição

Na revisão técnica pelo método Assimilar 2.0.1, o revisor aplicou o procedimento a um agendamento de equipamento. Duas mensagens podiam representar uma intenção. Uma reserva com duração diferente revelava conflito. A resposta levou a exigir a identidade da intenção mesmo quando os demais parâmetros coincidem e a separar a leitura da gravação. Os dois oficiais ganharam a escolha **Mesmo item, outro pedido**. A prova de aplicação por pessoa permanece aberta.

[Reprodução da correção](../laboratorio/README.md) · [Resultado por lote](../atlas/resultados.md)
