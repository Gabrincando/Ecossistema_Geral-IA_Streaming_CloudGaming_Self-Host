# Mapa de recursos e provas

[Guia](navigation.md) · [Vista técnica](../diagramas/oficiais/tecnico/o02.md) · [Caderno A5](cadernos/a5.md)

| Recurso | Onde usar | Implementação | Verificação |
|---|---|---|---|
| Percurso de A17 | Todos os HTML | [Motor](../fontes/motor.js) e [reserva](../fontes/reserva.cjs) | [Intervenção, pausa e recibos](../laboratorio/roteiro.cjs) |
| Cartões e ligações | Clique, toque ou teclado | [Geometria](../fontes/grafico.py) e [painel](../fontes/painel.js) | [Integridade das relações](../laboratorio/contratos.cjs) |
| Três modos combináveis | Controles de leitura | [Controles](../fontes/painel.js) | [Sete seleções no navegador](../verificacao/navegador.json) |
| Comparar ramos | Oficiais e lote 1 | [Antes e depois](../fontes/lote1.js) | [Seis variações](../laboratorio/lote1.cjs) |
| Conferir uma fonte | Oficiais e lote 2 | [Autoridade e omissão](../fontes/lote2.js) | [Trinta combinações](../laboratorio/lote2.cjs) |
| Trocar responsável | Oficiais e lote 3 | [Sucessão](../fontes/lote3.js) | [Cinco retomadas](../laboratorio/lote3.cjs) |
| Busca, inventário e incidentes | O02 | [Arquitetura](../fontes/arquitetura.py), [interface](../fontes/engenharia.js) e [causas](../fontes/mascaras.js) | [Atlas](../laboratorio/atlas.py) |
| Edição offline | Cada pasta | [Gerador](../fontes/gerar.py), [HTML](../fontes/pagina.py) e [PDF e MD](../fontes/edicoes.py) | [Reconstrução](../laboratorio/reconstruir.py) |
| Disputa e recuperação | Laboratório | [Estado experimental](../laboratorio/estado.py) | [Resultados locais](../verificacao/resultados.json) |

## Eventos registrados

A página guarda em memória o comando, o quadro, a mensagem resultante e o minuto simulado do ramo. A ação **Guardar nesta aba** retém a sequência de comandos, o ramo, o modo, a seleção e a posição de revisão. O simulador reconstitui o estado ao reabrir. Não há telemetria remota nem armazenamento de registros comerciais reais.

Os identificadores de teste são qualificados pelo caderno. A5/T02 trata de fatos e negações. Um identificador semelhante em outro caderno tem seu próprio escopo.

## Contratos A01 a A13

| Função | Responsabilidade | Retorno com falha |
|---|---|---|
| A01 · Entrada e controle | Recebe fala, texto, arquivo ou evento. Identifica origem e projeto. Oferece pausa, tomada de controle, motivo e cancelamento. | Guia e controle local independentes da interface principal. |
| A02 · Identidade e política | Decide por pessoa, área, ação, dado, destino efetivo, observadores, prazo e revisão. | Se faltar prova, bloquear o acesso correspondente. Preparar apenas a parte permitida. |
| A03 · Projetos e ideias | Mantém vínculo original, hipótese, objetivo, decisões, justificativas e revisão substituída. | Ler a versão datada. Impedir promoção automática de hipótese a decisão. |
| A04 · Fila e acompanhamento | Uma fila executável por tarefa. Controla dependências, responsável, posse temporária, reservas, relógios e próxima evidência. | Reabrir o último registro consistente e conferir ordens posteriores. |
| A05 · Fontes e acervo | Diferencia obra, edição, arquivo, proveniência, licença, cobertura e localizador. Classificação por vários assuntos sem replicar o original. | Preservar ficha, restrição e lacuna. Não interpretar conteúdo retido como fonte disponível. |
| A06 · Busca e contexto | Filtra a área antes da busca. Combina identificadores, texto e semântica quando houver ganho medido. Monta contexto com procedência. | Ler Markdown e pesquisar em texto. Invalidar derivados quando muda a fonte ou a permissão. |
| A07 · Verificação | Confere sujeito, condição, sinal, valor, período, trecho, revisão e evidência contrária. Confirma vigência na autoridade do projeto. | Responder apenas à parte sustentada e nomear o dado que falta. |
| A08 · Roteamento | Escolhe regra, script, modelo local ou serviço permitido por qualidade, privacidade, capacidade, prazo e custo. | Reduzir a função ou esperar. A indisponibilidade local não autoriza envio externo. |
| A09 · Ferramentas e efeitos | Adaptadores de arquivos, APIs, MCP, navegador e aplicações executam uma intenção delimitada, com uma única autorização de escrita válida por alvo. | Preservar resultado incerto, limites e reservas. Reconciliar antes de repetir. |
| A10 · Publicação e sincronização | Compara revisão-base, edição local e revisão atual. Registra confirmação independente de cada destino. | Reparar somente a publicação pendente. Preservar mudanças manuais e conflitos. |
| A11 · Observação e revisão | Registra eventos mínimos, custo, latência, explicações e falhas. Um verificador independente pode rejeitar uma mudança. | Assinalar medição ausente. Não liberar operação cujo limite deixou de ser verificável. |
| A12 · Recuperação e manutenção | Indexa cópias, versões, ferramentas, instalação, testes, reversão e autorização por área. | Instruções fora da instalação, versão conhecida e restauração isolada. |
| A13 · Experiência e laboratório | Gera as duas leituras da mesma regra. Separa simulação fictícia de ensaio privado e de produção. | A versão textual continua utilizável. A apresentação não aciona o laboratório. |

[Revisão dos limites](limitations.md) · [Evidências e retomada](../verificacao/cobertura.md)
