# Registro de decisões e provas da Oliv’IA

**Próximas ações nos aparelhos.** No Windows, W01 identifica o executor sob demanda. No Dell, D01 inventaria a própria unidade em leitura. A instalação local da cópia inicial precisa de um recibo obtido no Windows. [Mestre do PC principal](PC-PRINCIPAL.md) · [Mestre do outro computador](DELL.md)

## Edição inicial do repositório · 2 de dezembro de 2026

| Decisão ou entrega | Evidência disponível | Próxima verificação |
|---|---|---|
| Publicar e manter os dois planos completos no GitHub | A publicação de edições finais foi solicitada nesta data. README e AGENTS apontam aos mesmos dois caminhos. As decisões de planejamento para o Dell e sua distribuição foram recuperadas da conversa do projeto. | A cada edição, conferir os testes, o commit remoto e o registro do clone. |
| Priorizar Debian 13 com Xfce no Dell | Escolha de arquitetura sujeita a testar a unidade física com a imagem live. O nome do modelo Dell é insuficiente para aprovar disco, codec ou placa de rede. | Registrar D01 e o resultado da sessão live antes de discutir gravação no disco. |
| Usar guardrails em cada destino que pode produzir um efeito | O capítulo contém GR01–GR22. A suíte local exercita dados fictícios, autorizações, proteção da base e tratamento de recibo perdido. | Provar a mesma regra no adaptador autorizado e no destino real quando ele estiver acessível. [Guardrails](GUARDRAILS.md) |
| Usar os modelos do Codex por classe de tarefa | Preparados e ensaiados localmente as rotas, o cálculo de créditos e cinco casos de comparação. A tentativa de serviço da edição anterior recebeu HTTP 401 antes de entregar resposta ou medição. | Retomar a comparação em sessão autenticada. A escolha econômica ainda depende do custo observado por tarefa aceita. |
| Preservar a base inicial fora do ciclo de trabalho | Definidos instalação única, soma SHA-256 e restauro em pasta nova. O instalador e o conteúdo privado seguem em um kit independente. | Verificar fisicamente o destino Windows e conservar o recibo no registro local. |

## Como registrar uma nova edição

Acrescente a data, a máquina, o ID da etapa, o que foi concluído ou retirado, a prova reproduzível, a pendência e o próximo teste. Vincule a mudança ao mestre no mesmo commit. Use `git log --oneline -- PC-PRINCIPAL.md DELL.md REGISTRO.md` para localizar a versão anterior. Para ler um documento antigo sem mudar o checkout, use `git show COMMIT:DELL.md`, substituindo `COMMIT` pelo identificador encontrado.

## Verificação da primeira publicação e revisão de cobertura · 2 de dezembro de 2026

Os mestres do PC e do Dell chegaram à `main` no commit `07b7fd2`. A validação do GitHub Actions passou e o espelho editorial gravou o recibo após conferir os cinco arquivos contra o commit remoto. Foram exercitados avanço direto, conflito, edição já recebida, tentativa com arquivo privado e repetição sem nova gravação. [Primeira execução da validação](https://github.com/Gabrincando/Ecossistema_Geral-IA_Streaming_CloudGaming_Self-Host/actions/runs/47017618540)

A revisão seguinte amplia no mestre do PC as fichas de orquestração, contexto e recuperação que antes exigiam abrir capítulos separados. A publicação de uma mudança de conteúdo nos mestres ou no capítulo de guardrails exige que a mesma edição atualize este registro. As etapas físicas W01 e D01 continuam pendentes.
