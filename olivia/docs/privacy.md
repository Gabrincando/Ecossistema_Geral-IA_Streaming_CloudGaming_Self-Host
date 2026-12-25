# Privacidade e distribuição

[Guia](navigation.md) · [Preparar uma apresentação](../diagramas/oficiais/apresentacao/o01.md) · [Limitações](limitations.md)

## Escolha o material correto

| Material | Dados admitidos | Destino previsto |
|---|---|---|
| O01 | História, ilustrações vetoriais, regras e recibos fictícios | Apresentação independente, quando autorizada |
| O02 | Arquitetura, inventário técnico depurado, critérios e hipóteses | Engenharia privada |
| X01 a X10 | Comparações, cenários e contraprovas sintéticas | Estudo privado |
| Cadernos, código e ensaios | Método, justificativa e resultados sem identificação pessoal | Acervo técnico autorizado |
| Credenciais, conversas, clientes, configurações pessoais e chaves | Fora do material | Domínio próprio e autorização independente |

As pastas ajudam a navegar. A separação de acesso depende das permissões efetivas do meio. Quando os leitores tiverem direitos diferentes, transfira somente os arquivos cabíveis para um destino com acesso verificado.

## Demonstração mínima

O arquivo `o01.html` é suficiente para a experiência interativa. O `o01.pdf` é suficiente para imprimir. Para preservar a prévia e os vínculos do Markdown, mantenha os quatro arquivos de O01 juntos.

A apresentação é gerada com campos enumerados. Uma edição de teste foi construída com a fonte da apresentação e componentes comuns, sem o módulo de arquitetura nem o catálogo técnico. As páginas usam recursos incorporados e política de conteúdo que bloqueia conexões da aplicação. A sessão pode guardar comandos locais quando solicitado. O navegador e extensões têm suas próprias permissões.

## Antes de publicar outra versão

1. Confira os arquivos admitidos, a origem, o histórico relevante e o destino efetivo. Não use diretórios de trabalho como pacote.
2. Procure nomes pessoais, identificadores de conversa, perfis, endereços, metadados e recursos ocultos. Revise também os campos gerados, os exemplos e as mensagens de commit.
3. Gere O01 em área limpa. Altere um marcador técnico e compare todos os bytes da apresentação. Em seguida, altere uma regra comum em cópia e confira o comportamento dos dois oficiais.
4. Confira os vínculos, a política de conteúdo e a ausência de pedidos de rede no código da página. Faça revisão humana para uma nova distribuição externa.
5. Depois da gravação autorizada, releia os arquivos em cada destino. Uma revisão remota não confirma a atualização de outros computadores.

[Ensaio de isolamento](../laboratorio/reconstruir.py) · [Resultados e limites](../verificacao/paridade.md)
