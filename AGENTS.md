# Retomar a Oliv’IA

| Abra primeiro | Quando consultar |
|---|---|
| **[PC-PRINCIPAL.md](PC-PRINCIPAL.md)** | Desktop Windows, IA local, modelos, orquestração, contexto, permissões ou streaming do host. |
| **[DELL.md](DELL.md)** | Outro computador, distribuição Linux, NAS, serviços, Wake-on-LAN ou segunda tela. |
| **[Jellyfin e JellyCon](DELL.md#jellyfin)** · [Uso da sala e teste independente](PC-PRINCIPAL.md#jellyfin) | JF01–JF08. A entrada pelo complemento do Kodi no Dell usa o NAS com o PC principal desligado. |
| [GUARDRAILS.md](GUARDRAILS.md) | Entrada e saída de modelos, passagem entre agentes, acesso a fontes e efeitos de ferramentas. |
| [REGISTRO.md](REGISTRO.md) | Decisões vigentes, evidência e pendências. |

Comece com o ID da etapa, a máquina, a última evidência e o teste que falta. Carregue os dois trechos correspondentes quando a tarefa realmente cruzar os hosts. Nunca atribua ao Dell uma medição feita no desktop.

Para esta integração, inventário, configuração rotineira, testes, depuração e registros no PC já têm autorização do responsável. Confirme a identidade do host e use a evidência que ele devolver. Peça acesso especificamente se a etapa precisar abrir conteúdo extremamente sensível. O piloto usa mídia sintética ou livre e uma conta comum. Registre se o resultado foi observado na nuvem, no Dell, na TV, no iPhone ou no Windows.

Prefira scripts para verificações repetíveis. Para continuar fichas, a preferência é Luna High Standard. Para integração entre máquinas, Sol Medium Standard. Dados ausentes, falta de acesso e autorização vencida exigem resolver a dependência.

Ao iniciar uma edição, execute `python3 sincronizar.py --atualizar`. Incorpore as decisões completas ao mestre correto e atualize o registro na mesma alteração.

**Escreva cada commit como documentação de engenharia para quem chega ao projeto pela primeira vez.** Redija você mesmo, em português, um título específico e um corpo que explique a etapa e o objetivo, o que mudou e por quê, o impacto nos ambientes afetados, a verificação efetivamente realizada e a próxima ação. Explique as siglas necessárias. Use o estado correto da entrega, como planejada, implementada, ensaiada em laboratório ou confirmada no aparelho. Confira cada afirmação contra as diferenças da edição e a evidência disponível. A regra vale para cada commit de um mesmo envio. [Formato e exemplo do projeto](README.md#como-ler-e-escrever-um-commit-do-projeto)

Guarde a mensagem em UTF-8 fora do clone. Para criar e publicar a edição, execute `python3 sincronizar.py --publicar --mensagem ../mensagem-edicao.txt`. A partir do acervo editorial privado, use `python3 atualizar_registros.py --publicar --mensagem CAMINHO` para também gravar o recibo local. Confira a revisão em `main` e o resultado do GitHub Actions antes de comunicar a entrega. Em uma retomada com o commit já criado e o clone limpo, `--publicar` reaproveita a revisão.

Somente edições finais e seus utilitários de validação pertencem ao GitHub. Mantenha rascunhos, conversas pessoais, capturas, credenciais, inventários identificáveis e ZIPs de recuperação no acervo privado. Não conceda à automação de publicação acesso à pasta do backup inicial. Em uma escrita interrompida, reconcilie o estado no destino antes de repetir.
