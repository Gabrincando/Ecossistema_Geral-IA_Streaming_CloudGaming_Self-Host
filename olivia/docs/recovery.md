# Como retomar sem repetir uma operação

Guia de leitura independente · Edição 1.3.2 · Arquitetura proposta · Ensaio local com dados fictícios

[Guia](navigation.md) · [Plano completo de implantação](cadernos/a6.md) · [Reconstruir os diagramas](../laboratorio/reproducao.md)

## Primeiros cinco minutos

1. **Interrompa a escrita afetada.** Identifique por equipamento se a ordem chegou, está em processamento, foi cumprida ou continua sem confirmação. Preserve o controle local.
2. **Preserve a evidência anterior.** Proteja o original. Use uma cópia isolada sem saída automática, sincronização ou acionamento de ferramentas.
3. **Determine o alcance.** Identifique domínio, última revisão legível, última operação comprovada, delegação válida e intervalo sem evidência. Uma permissão antiga pode ter sido revogada.
4. **Localize a intenção.** Registre identificador, parâmetros, tentativa, custo reservado e recibo disponível. Não repita um efeito incerto. Uma suspensão pode impedir até a consulta protegida.
5. **Escolha a menor ação segura.** Aguardar permissão, consultar o destino, conferir uma cópia ou avançar uma frente independente. Registre a condição que permitirá sair da espera.

## Qual é o estado do efeito?

| Evidência disponível | Estado | Próxima ação |
|---|---|---|
| Intenção registrada, sem comprovação do envio | O envio pode ter ocorrido | Preservar a intenção e consultar o destino quando permitido |
| Tentativa confirmada, sem resposta | Efeito incerto | Conservar a vaga, o valor e o vínculo. Não assumir fracasso |
| Nenhum registro visível numa consulta | Pode haver atraso | Verificar a latência e a autoridade da fonte |
| Um efeito compatível, vinculado à mesma intenção | Efeito identificável | Reler o recibo. A gravação da conciliação exige permissão própria |
| Duas correspondências ou parâmetros diferentes | Conflito | Bloquear a repetição e investigar |
| Ausência definitiva demonstrada por fonte competente | Possível reexecução | Revalidar política, intenção e suporte do destino antes de decidir |

**A identidade vem antes dos parâmetros.** Dois pedidos podem ter a mesma duração, o mesmo item e a mesma data. Exija uma referência estável que ligue o recibo à intenção original. Se o canal não fornecer essa prova, mantenha a dúvida e investigue. Uma nova mensagem só pertence à intenção anterior depois de demonstrado o vínculo.

A autorização para consultar permite reconhecer o resultado da leitura. Gravar a conciliação, executar novamente, corrigir, cancelar e reabrir o serviço exigem permissões próprias. Uma correspondência de reserva não confirma pagamento.

## Perda do local principal

Às 14h00 existe uma cópia offline. Às 14h05 chega o pedido. Às 14h06 perdem-se o local e a rede. **Há cinco minutos entre a cópia e o pedido e seis entre a cópia e a perda.** A investigação precisa descobrir se alguma fonte sobrevivente contém o pedido e qual efeito confirma.

- Se a segunda cópia não existia antes do compromisso, mantenha apenas o carrinho provisório permitido.
- Se há cópia da intenção, mas o efeito ficou incerto, mantenha o custo reservado e a loja suspensa.
- Se a cópia contém uma permissão antiga e a política exige vigência atual, mantenha o domínio fechado até obter prova válida. O guia técnico continua acessível.
- Um auxiliar acompanha o titular sem autorização individual de desbloqueio. Um delegado previamente designado pode restaurar somente o domínio autorizado. Conferir, consultar, operar, delegar e reabrir são poderes distintos.

Registre o momento em que a primeira leitura útil foi possível e o momento em que a operação voltou com segurança. Compare ambos com objetivos definidos por serviço. Não estime a perda máxima real a partir da data do arquivo mais recente.

## Arquitetura de cópias a implantar

| Camada | Protege | Lacuna a testar |
|---|---|---|
| Histórico versionado do código e guias | Reconstrução, comparação e revisão | Perda de sessão, de fornecedor ou de dependência |
| Dados locais por domínio | Retomada de cada projeto | Escrita concorrente e consistência do último efeito |
| Cópia independente das novas intenções e efeitos de loja | Continuidade de pedidos | Confirmação útil antes de novo compromisso |
| Mídia offline fora da sede | Falha comum de rede e local | Leitura sem conta original e sem acesso ao PC principal |
| Catálogo de recuperação e acesso sob custódia separada | Reabertura no escopo correto | Revogação, bloqueio e perda de chaves |

Inventarie cópias pelo risco que compartilham. Dois discos no mesmo local podem ser perdidos no mesmo evento. Sincronização também pode propagar uma exclusão. O kit técnico não deve conter credenciais, chaves mestras ou dados pessoais. Os dados exigem cópias próprias com permissão e proteção testadas por área.

## Restauração ou troca de agente

1. Leia a documentação em texto e confira as somas do pacote com uma referência de confiança.
2. Prepare um ambiente limpo, sem herdar sessão ou credenciais. Registre modelos, ferramentas e recursos indisponíveis. Prefira o caminho de leitura enquanto faltarem provas.
3. Reponha as regras e as áreas vazias. Teste a negação de acesso entre domínios antes de importar dados.
4. Restaure apenas a área autorizada. Compare versão, integridade e alterações posteriores à cópia. Preserve manualmente os dois lados de qualquer conflito.
5. Registre uma nova posse no destino e invalide a anterior. Compare ordens, relógio, revisões, orçamento e operações em trânsito.
6. Reconstrua o índice permitido. Tente localizar uma fonte vigente e outra revogada. O segundo teste não deve expor derivados.
7. Confira os efeitos pendentes e releia cada comprovante. Grave a conciliação apenas com permissão própria. Reabra seletivamente somente após autorização específica. Se a prova falhar, mantenha a suspensão.

## Ficha de retorno

| Campo | Preenchimento mínimo |
|---|---|
| Área e revisão | Domínio, base, revisão válida e fonte que atestou |
| Autoridade | Responsável, posse, vigência e ordens recebidas ou pendentes |
| Última prova | O que aconteceu, localizador e confirmação independente |
| Incerteza | Possível efeito, janela de perda e recursos reservados |
| Primeiro passo | Ação mínima, quem pode executá-la e teste de aceite |
| Reversão | Cópia anterior e condição que impede sobrescrever edição manual |

A edição reproduz uma recuperação em outro diretório e outro processo do mesmo equipamento. O teste físico de perda da sede e o dimensionamento de cópias continuam pendentes.
