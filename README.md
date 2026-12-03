# Oliv’IA · IA local, hospedagem e streaming em dois computadores

O PC principal fornece inferência de IA e transmite a área de trabalho e os jogos. O projeto do Dell usa o notebook como servidor doméstico, NAS, emissor de Wake-on-LAN e cliente de segunda tela. Os dois planos abaixo são os pontos de entrada permanentes para pessoas e modelos.

| Qual é a tarefa? | Mestre | Primeira medição no aparelho |
|---|---|---|
| IA, modelos especialistas, executor Windows, contexto, GPU ou transmissão do desktop | **[PC principal](PC-PRINCIPAL.md)** | W01, confirmar pelo transporte a identidade e a versão do executor. Depois, W02 para inventário. |
| Começar a implementação no Windows | [Primeira leitura do PC principal](windows/Inicio-PC.md) | Gerar a resposta W01. Após conferir o alvo, coletar W02 sem iniciar os componentes. |
| Linux, discos, NAS, backup de dados, energia, Wake-on-LAN, Moonlight ou TV | **[Outro computador · Dell](DELL.md)** | D01, conferir hardware e estado do próprio Dell em leitura. |
| Assistir na TV pelo Kodi e continuar no iPhone com o Windows desligado | **[Jellyfin no NAS · JF01–JF08](DELL.md#jellyfin)** · [Percursos de mídia e jogos](PC-PRINCIPAL.md#jellyfin) | JF01, medir o Dell. O piloto usa o complemento JellyCon e uma biblioteca de teste. |
| Alterar uma regra de acesso, memória, execução de ferramenta ou publicação | [Guardrails e provas de aceite](GUARDRAILS.md) | Começar pelo ponto onde o programa recebe a permissão para produzir um efeito. |
| Saber o que já foi feito e onde retomar | [Registro das edições](REGISTRO.md) | Localizar a última evidência e o próximo teste da máquina correta. |

## Retomar sem carregar todo o projeto

1. Comece pelo [cartão para os modelos](AGENTS.md). Identifique o host e o código da etapa.
2. Abra o mestre indicado. Use a busca do editor para o código, por exemplo `W01`, `E39`, `D01` ou `GR01`. Envie ao modelo o trecho, as fontes pertinentes e o critério de aceite.
3. Se a tarefa tocar nas duas máquinas, registre a parte de cada uma, o identificador comum e a evidência que o outro lado precisa devolver. Registre “pendente” quando o aparelho estiver indisponível.

## Atualizar os planos e os registros

Use um clone deste repositório e Python 3.9 ou posterior com Git. No Windows, `py -3` substitui `python3`. A etapa de publicação requer acesso de escrita ao repositório.

| Momento | Comando na raiz do clone | Resultado esperado |
|---|---|---|
| Antes de editar | `python3 sincronizar.py --atualizar` | Receber edições de `main` por avanço direto. Em divergência, preservar o trabalho para conciliação. |
| Ao concluir uma ficha | Atualizar seu mestre e o [registro](REGISTRO.md) | A revisão contém a decisão, o teste executado, o estado observado e o próximo passo. |
| Antes da publicação | `python3 sincronizar.py --check` | Conferir conjunto de arquivos, links locais, verificações de conteúdo e testes de guardrails. Corrigir o primeiro erro e repetir. |
| Quando a edição estiver finalizada | `python3 sincronizar.py --publicar` | Versionar os arquivos aprovados, publicar em `origin/main` e conferir qual commit chegou ao GitHub. Uma repetição sem mudanças conserva a edição. |

O mesmo fluxo atende inclusão, revisão e retirada de conteúdo obsoleto. Exclua a parte substituída da versão corrente, ajuste as referências e registre o motivo. O histórico do Git conserva a edição anterior. Em caso de alterações concorrentes, compare os commits, concilie os dois resultados, repita os testes e só então publique. Os testes de GitHub Actions rodam em cada push e pull request. O clone mantém as edições e o histórico também no disco local. [Histórico de commits](https://github.com/Gabrincando/Ecossistema_Geral-IA_Streaming_CloudGaming_Self-Host/commits/main) · [Execuções de validação](https://github.com/Gabrincando/Ecossistema_Geral-IA_Streaming_CloudGaming_Self-Host/actions/workflows/validar.yml)

## Recomeçar

Para reproduzir um plano, comece em W01 ou D01 no mestre correspondente e avance somente com a evidência de cada etapa. O README de reconstrução de ponta a ponta, previsto em E39, depende das medições reais e do ensaio em instalação limpa. A cópia inicial de recuperação é privada e fica fora da rotina de sincronização. O procedimento de restauro acompanha o kit de backup entregue ao responsável.

Nesta edição, o kit privado promove o plano Jellyfin ao destino de recuperação original e preserva a edição `297b795` numa pasta irmã. Cada geração deve abrir os dois mestres ao restaurar em pasta vazia. A recuperação do catálogo do servidor, do progresso e da mídia pessoal tem um percurso próprio em JF08.

## Ensaios reproduzíveis sem os computadores físicos

O teste de autorização exercita um recurso fictício. Os ensaios de contexto, de busca e de custo usam exemplos ou a amostra editorial já revisada. Execute os comandos a partir da raiz. O ensaio de busca usa SQLite com a extensão FTS5.

~~~sh
python3 testar_guardrails.py --check
python3 ensaios/calibrar_contexto.py --check
python3 ensaios/ensaio_busca.py --check
python3 ensaios/economia_codex.py --check
python3 ensaios/amostra_codex.py --check
python3 ensaios/economia_codex.py resumir ensaios/registro-codex.csv
~~~

Para consultar qual modelo deve escrever uma ficha, use `python3 ensaios/economia_codex.py rota ficha`. O projeto confiável no Codex pode carregar a preferência Luna High Standard da [configuração](.codex/config.toml).

## Notas de atualização para revisão

A área [Atualizações](atualizacoes/README.md) reúne o efeito das mudanças, suas verificações, limites e recuperação. Cada mudança do projeto terá uma nota correspondente no Obsidian, conforme a autorização registrada, com revisão do usuário separada do estado de execução. A nova edição local dos mestres de Aprendizagem e dos guias ainda depende de publicação própria; as notas explicam esse limite.

Nesta proposta, a publicação ocorre em branch e pull request para revisão. O comando histórico `--publicar` envia a `main`; não deve ser usado para substituir a revisão desta proposta.

