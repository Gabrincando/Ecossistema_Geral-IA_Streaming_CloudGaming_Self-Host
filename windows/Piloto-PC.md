# Preparar o primeiro teste de inferência no PC principal

A coleta complementar usa a referência W01 enviada pelo responsável. O kit privado contém um identificador de pedido e uma prova derivada da identidade da instalação. Ao iniciar no mesmo Windows, o coletor confere a prova e cria um novo recibo em `%LOCALAPPDATA%\OlivIA\Relatorios`. A conferência vincula a coleta ao Windows de W01. A verificação por transporte autenticado continua sendo outra etapa. [Mestre do PC principal](../PC-PRINCIPAL.md) · [Coletor do piloto](Piloto-PC.ps1)

## E23 e E03 · Preparar

1. No desktop Windows identificado em W01, extraia o kit e abra `Preparar-PC.cmd`. Ele localiza o atalho **Ecossistema — Iniciar e parar**, tenta atribuir sua primeira entrada, calcula SHA‑256 dos arquivos de referência dentro da raiz do projeto e busca candidatos ao GGUF convencional 4B na pasta de modelos.
2. Abra o relatório `E23-E03-preparacao.json` no caminho exibido pela janela e envie-o pelo chat. Os processos são observações por nome, PID e horário de criação. A leitura de catálogo consulta apenas a API em loopback quando a escuta da porta histórica pertence a um processo reconhecido. A autenticação exigida pelo aplicativo ou um formato diferente deixam a leitura pendente. [Listagem de modelos no LM Studio](https://lmstudio.ai/docs/developer/rest/list)
3. Confirme qual controlador, perfil Hermes, versão do motor CUDA e arquivo GGUF o atalho realmente usa. Um atalho pode chamar um lançador intermediário. Um candidato encontrado por nome só entra como referência depois de conferir o catálogo, o tamanho e o SHA‑256 do arquivo efetivamente apontado. Deixe a carga pendente se algum desses vínculos faltar.
4. No mesmo recibo, procure `restauro.valor.estado = verificado`. O teste copia uma amostra criada para E03, a restaura em outra pasta, abre a versão restaurada e confere seu SHA‑256. Para mudar um perfil existente, copie o conjunto que a mudança afetará e verifique essa restauração separadamente. Se a prova falhar, preserve os originais e suspenda a mudança.

## E04 e E05 · Rodar um ciclo pelo painel

| Antes da carga | Como conferir no Windows |
|---|---|
| Modelo e motor conhecidos | Selecione manualmente o Qwen3.5‑4B convencional local. Confirme o artefato no catálogo e o motor CUDA que o painel usará. |
| Perfil descartável | Uma sessão nova no modo **Restrito**, uma geração por vez, janela de 4.096 tokens e MTP desligado. Se a interface não permitir confirmar esses valores, deixe o piloto pendente. |
| Espaço para os recursos | Compare a capacidade disponível imediatamente antes da carga com o perfil e o arquivo selecionados. Use a coletânea de memória como medida do momento e guarde o valor inicial. |
| Recursos preexistentes identificados | Confira se existe uma geração ou um modelo carregado para outra sessão. Se existir ou o proprietário for desconhecido, adie a carga e preserve os processos. |

1. Após conferir esses requisitos e E03, abra `Acompanhar-Piloto.cmd`. A amostragem observa processos, RAM, VRAM e espaço em disco, reconhece a preparação desta edição e permanece ativa por cerca de três minutos. Ela recusa iniciar quando o catálogo local já mostra um modelo carregado.
2. Pelo atalho do projeto, abra o painel, selecione o perfil de ensaio e envie uma única entrada curta.

   > Uma caixa tem 3 itens e a outra tem 2. Some e responda apenas no formato `total: número`.

3. A resposta de referência é `total: 5`. Registre o tempo até o primeiro token e a duração total nas métricas do painel ou do motor. Se não houver métricas, identifique o tempo cronometrado em tela como aproximado e mantenha ausente o valor que não conseguiu medir. O relatório `E04-E05-amostragem.json` contém picos amostrados de RAM e VRAM do sistema. Ele registra medições e processos da janela de observação.
4. Encerre pelo painel. Compare o antes e o depois da amostragem pelos pares PID e horário de criação. Identifique os recursos do próprio piloto e observe a API, o modelo e os processos até concluir a liberação. Sunshine e Tailscale têm operação independente. Se a coleta terminar antes da saída, registre uma leitura complementar depois do encerramento.
5. Registre em texto curto **modelo e hash, motor, perfil, contexto, resposta obtida, tempos e origem, liberação ou motivo da parada**. A primeira execução só passa com resposta correta, amostra restaurada e encerramento observado. Falhas de memória, travamento ou divergência de versão suspendem a carga seguinte. Compare o 9B depois desse aceite.

O relatório técnico e os recibos identificáveis ficam no acervo privado. A edição do GitHub registra resultados técnicos depurados e o próximo passo. [Registro](../REGISTRO.md)
