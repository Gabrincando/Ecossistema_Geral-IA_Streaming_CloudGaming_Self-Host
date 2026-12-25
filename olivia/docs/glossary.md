# Glossário de leitura

[Guia](navigation.md) · [Arquitetura](architecture.md) · [Recuperação](recovery.md)

| Termo | Significado nesta edição |
|---|---|
| Agente | Participante de software com objetivo, contexto e ações limitadas |
| Harness | Ambiente que conduz a execução do agente, controla ferramentas, obtém contexto e aplica limites |
| Autoridade | Quem pode validar uma afirmação, conceder acesso ou praticar um efeito naquele escopo |
| Intenção | Registro do que se quer fazer, com identidade, parâmetros e limites |
| Tentativa | Envio de uma solicitação ao destino |
| Efeito | Alteração efetiva do estado no destino |
| Recibo | Evidência vinculada à intenção e ao efeito correto |
| Conciliação | Conferência entre o que foi solicitado, o que o destino registrou e a prova recuperada |
| Posse | Direito temporário de atender uma tarefa ou escrever em um alvo |
| Escritor | Participante cuja versão de autoridade o destino aceita para gravação |
| Ramo | Cópia de trabalho para explorar uma alternativa sem apagar a referência |
| Vigência | Aplicabilidade confirmada de uma regra ou revisão no momento da consulta |
| Índice derivado | Estrutura de busca que pode ser reconstruída a partir da origem autorizada |
| RAG | Geração que consulta trechos relevantes antes de compor a resposta |
| MCP | Interface para conectar ferramentas e recursos. Cada operação permanece sujeita à política da tarefa |
| NAS | Armazenamento acessível por rede |
| VPS | Servidor virtual privado, opcional na arquitetura |
| Cópia independente | Cópia que continua recuperável diante da falha específica considerada |
| Contraprova | Caso que faria uma regra ou conclusão ser rejeitada |
| SHA-256 | Identificação dos bytes usada na comparação com um valor de referência confiável |
| ETag | Identificador HTTP da representação. Exige semântica documentada antes de qualquer comparação de integridade |

## Identificadores

O01 e O02 são os dois oficiais. X01 a X10 são os experimentos. A01 a A13 são funções internas. A17 é um pedido fictício. A1 a A6 designam cadernos de projeto. V1 a V7 são vistas. M0 a M8 são marcos da construção. P00 a P14 são etapas da implantação futura. T e F apontam para os testes definidos no caderno A5. Os códigos de outras bases mantêm o prefixo da origem.
