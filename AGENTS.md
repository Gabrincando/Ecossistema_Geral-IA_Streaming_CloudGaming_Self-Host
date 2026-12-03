# Retomar a Oliv’IA

| Abra primeiro | Quando consultar |
|---|---|
| **[PC-PRINCIPAL.md](PC-PRINCIPAL.md)** | Desktop Windows, IA local, modelos, orquestração, contexto, permissões ou streaming do host. |
| **[DELL.md](DELL.md)** | Outro computador, distribuição Linux, NAS, serviços, Wake-on-LAN ou segunda tela. |
| [GUARDRAILS.md](GUARDRAILS.md) | Entrada e saída de modelos, passagem entre agentes, acesso a fontes e efeitos de ferramentas. |
| [REGISTRO.md](REGISTRO.md) | Decisões vigentes, evidência e pendências. |

Comece com o ID da etapa, a máquina, a última evidência e o teste que falta. Carregue os dois trechos correspondentes quando a tarefa realmente cruzar os hosts. Nunca atribua ao Dell uma medição feita no desktop.

Prefira scripts para verificações repetíveis. Para continuar fichas, a preferência é Luna High Standard. Para integração entre máquinas, Sol Medium Standard. Dados ausentes, falta de acesso e autorização vencida exigem resolver a dependência.

Ao iniciar uma edição, execute `python3 sincronizar.py --atualizar`. Incorpore as decisões completas ao mestre correto e atualize o registro na mesma alteração. Ao finalizar, execute `python3 sincronizar.py --publicar` e confira o resultado. Se falhar, preserve a evidência, corrija e teste de novo. Quando trabalhar a partir do acervo editorial privado, seu comando `atualizar_registros.py --publicar` também atualiza o espelho e grava o recibo local.

Somente edições finais e seus utilitários de validação pertencem ao GitHub. Mantenha rascunhos, conversas pessoais, capturas, credenciais, inventários identificáveis e ZIPs de recuperação no acervo privado. Não conceda à automação de publicação acesso à pasta do backup inicial. Em uma escrita interrompida, reconcilie o estado no destino antes de repetir.
