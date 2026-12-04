---
data: 2026-12-03
tipo: planejamento
estado_da_mudanca: documentacao_local_atualizada_e_conferida
revisao_do_usuario: pendente
pull_request_da_operacao_original: null
commit_da_operacao_original: null
---

# Modo Aprendizagem e guias acompanhados do PC e do Dell

## Efeito para o usuário

O planejamento passou a incluir um tutor que explica os documentos por partes, pede resumos, faz perguntas graduais e espera a resposta antes de seguir. Os guias do PC e do Dell receberam passos menores e orientações para quem não conhece os programas ou o código.

**Esta entrega atualiza documentos locais. O modo Aprendizagem ainda não foi ativado no painel.** A nova edição dos mestres, chamada localmente de “Mestres”, também não está publicada integralmente no repositório por meio desta nota.

## Por que foi feita

O pedido foi acrescentar estudo orientado a partir dos documentos do aluno, com explicação simples, exemplos práticos, histórias opcionais e avaliação do entendimento. A revisão também pediu maior clareza nas ferramentas, nas etapas de implantação e nos pontos em que é necessário esperar uma resposta do usuário.

## O que mudou

| Documento local | Conteúdo acrescentado ou reorganizado | Estado |
|---|---|---|
| APRENDIZAGEM.md | Fluxo do tutor, instrução proposta em português, acompanhamento do progresso, interface planejada e 20 fichas de implementação | Planejado e documentado |
| GUIA-PC.md | 21 fichas com preparação, ferramentas, ações, conferência, falhas e recuperação | Guia conferido; execução por etapa ainda necessária |
| GUIA-DELL.md | 177 passos ligados às etapas do Dell, com inventário, recuperação, sistema, armazenamento, rede, energia, WoL, mídia e transmissão | Guia conferido; depende do equipamento e das etapas próprias |
| METODO-GUIADO.md | Comunicação clara, termos técnicos explicados e uma ação verificável por vez | Orientação documental |
| ORDEM-E-COBERTURA.md | Dependências e localização dos pedidos atuais e anteriores | Organização documental |
| Mestres do PC e do Dell | Arquitetura e etapas anteriores preservadas, com novos vínculos e correções locais | Edição local de trabalho |
| Estado e índices locais | Continuidade ajustada para apontar à nova edição, sem alterar coleções históricas | Aplicado e conferido documentalmente |

Os [mestres do PC](../PC-PRINCIPAL.md) e do [Dell](../DELL.md) disponíveis neste repositório são referências editoriais anteriores enquanto essa edição local não for publicada e conferida no destino. Não foram criados links para arquivos de guias ainda ausentes no repositório.

## Comportamento planejado de Aprendizagem

1. Ler o material fornecido e informar quais partes foram realmente lidas.
2. Apresentar uma visão geral e explicar uma seção de cada vez.
3. Pedir um resumo nas palavras do aluno e esclarecer os equívocos encontrados.
4. Fazer uma pergunta por vez, começando pelo básico e aumentando a dificuldade conforme as respostas.
5. Avaliar cada resposta com explicação construtiva, incluindo o motivo do acerto ou do erro.
6. Explicar a aplicação prática do assunto e oferecer histórias como opção. Exemplos inventados devem ser identificados como exemplos.
7. Respeitar a escolha de ligar ou desligar as histórias e evitar ofertas repetidas sem motivo.
8. Acolher dúvidas e conduzir desvios de assunto de forma leve, sem avançar antes da confirmação de prontidão.
9. Guardar o ponto do estudo, as fontes usadas, a pergunta em andamento e o progresso para retomada posterior.

Aprendizagem é um **perfil de uso**. Não amplia acesso a arquivos, não autoriza envio de documentos para a nuvem, não exige um novo modelo e não concede permissão permanente de segundo plano. As regras de acesso e a seleção de modelos continuam separadas do estilo de tutoria.

## Dependências ajustadas

- A primeira aula local pode usar um documento pequeno em texto. Não depende de busca semântica avançada, integração com GPT, voz ou implantação do Dell.
- A função entra depois da base de conversa, documentos e retomada estar pronta.
- O Moonlight no Dell não precisa esperar a construção do painel e da fila de IA.
- Kodi/JellyCon continua como interface principal no PC Windows, transmitida aos clientes. Um Kodi nativo no Dell permanece uma alternativa separada.
- O núcleo funcional vem antes do acabamento visual. As entrevistas para skills pessoais continuam em sua etapa posterior.

## Como foi conferido

| Verificação realizada | Resultado registrado | Limite |
|---|---|---|
| Navegação documental | 19 documentos e 350 referências locais examinados; nenhuma ausência de arquivo ou âncora nessa edição | Não é teste das funções futuras |
| Seções anteriores dos mestres | 27 títulos de seção do PC e 29 do Dell preservados | Preservação de planejamento não significa implantação |
| Originais e cópias anteriores | 14 arquivos da referência e seis cópias anteriores mantiveram seus hashes | Prova local de integridade desses arquivos |
| Estado histórico | Coleções anteriores mantiveram seus valores; a revisão acrescentou um bloco documental e ajustou a continuidade | Não reativa autorizações consumidas |
| Especificação do tutor | 20 fichas de implementação e 28 casos de teste futuros descritos | Os 28 casos ainda não foram executados como tutoria funcional |

A revisão não alterou o código instalado, as instruções ativas do assistente ou a configuração do Dell. Não houve carga de modelo, instalação, teste de transmissão, mudança de rede ou novo processo residente.

## Limitações e pontos para revisão

Revisar o comportamento do tutor, a quantidade de explicação por etapa e a espera antes de avançar. A utilidade das perguntas e a qualidade das respostas precisarão ser avaliadas com material de estudo real após a implementação.

As versões de programas citadas em planos anteriores continuam referências datadas. Devem ser conferidas antes de instalações ou configurações dependentes de versão. A lacuna documental já conhecida na pesquisa anterior permanece registrada.

Esta nota registra a atualização do planejamento. A correspondência no Obsidian, a publicação dos mestres e a sincronização com outros aparelhos exigem seus próprios registros; não são comprovadas pelos testes de navegação local.

## Recuperação

Antes das alterações, seis documentos de entrada foram copiados e conferidos por hash. Os mestres de origem e a referência anterior foram preservados. Há procedimento local de recuperação documental e manifesto final da edição.

Antes de recuperar uma versão antiga, comparar os arquivos atuais, preservar mudanças posteriores e limitar a recuperação aos documentos da revisão. Não substituir todo o projeto ou reverter o estado operacional por causa de uma mudança editorial.

## Próxima ação

No PC, retomar **E23/E03** por leitura: conferir a rota do atalho até o modelo e a recuperação exigida pela próxima alteração. No Dell, começar pelo inventário no próprio equipamento. O modo Aprendizagem será implementado depois das dependências funcionais identificadas no planejamento.

## Origem e revisão

Fonte: relatório local **“Revisão documental — Aprendizagem e guias do ecossistema”**, de 03/12/2026, registro da edição e validação documental. A síntese usa o contexto autorizado, os mestres anteriores e as decisões locais; não afirma ter relido todas as transcrições de outros chats.

**Revisão do usuário: pendente.** Não há pull request ou commit identificado para a edição local original. O pull request que introduz esta nota registra sua publicação documental; a publicação dos mestres completos permanece separada.
