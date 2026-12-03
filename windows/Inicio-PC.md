# Primeira leitura do PC principal no Windows

Comece por um inventário sem alterar a instalação. O coletor registra a identidade da instalação Windows, CPU, RAM, GPU, espaço em C: e marcadores disponíveis dos componentes. A medição atual permite decidir como retomar o painel e os modelos. O script funciona com Windows PowerShell 5.1 ou posterior. [Mestre do PC principal](../PC-PRINCIPAL.md) · [Coletor PowerShell](Inventario-Olivia.ps1) · [Registro](../REGISTRO.md)

## W01 e W02 pelo computador identificado

1. Se você tem um kit com `Iniciar-PC.cmd`, extraia o kit e abra o inicializador **no desktop Windows que executará Oliv’IA**, com a conta que usa os componentes. Confirme na janela que se trata do PC principal. Os recibos vão para uma nova pasta em `%LOCALAPPDATA%\OlivIA\Relatorios`. A janela mostra o caminho no final.
2. Para executar diretamente a partir de um clone na mesma máquina, abra o PowerShell na pasta `windows` e rode o bloco abaixo. O primeiro resultado é a identificação. Confira a origem pelo canal já autorizado. Quando a coleta for guiada, o responsável confirma que abriu a sessão no aparelho certo. Guarde a identidade esperada no registro privado.

~~~powershell
$pedido = [guid]::NewGuid().ToString()
$identidadeJson = .\Inventario-Olivia.ps1 -Modo Identidade -Solicitacao $pedido
$identidade = $identidadeJson | ConvertFrom-Json
$identidade
~~~

3. Depois de confirmar o destinatário, use sua identidade esperada e um novo ID para ler o inventário. O coletor encerra a consulta se a identidade não coincidir. Um valor produzido pelo próprio computador comprova consistência entre as leituras. O canal ou a confirmação presencial do responsável vincula o resultado à máquina real.

~~~powershell
$pedidoInventario = [guid]::NewGuid().ToString()
.\Inventario-Olivia.ps1 -Modo Inventario -Solicitacao $pedidoInventario -IdentidadeEsperada $identidade.identidade
~~~

4. Mantenha os recibos no registro privado. Eles incluem identificador pseudônimo estável da instalação e detalhes técnicos da máquina. Para validar a passagem desta sessão, envie os dois JSON gerados pelo kit ao chat. O responsável pode revisar ambos no Bloco de Notas antes de enviá-los.

## Como interpretar o recibo

| Situação | Próxima ação |
|---|---|
| O ID não volta igual ou a identidade diverge | Mantenha W01 pendente e confira o canal e o destinatário antes de fazer W02. |
| Um componente aparece como observado | Compare versão e origem com o relato histórico. Um arquivo encontrado ainda pode ser uma cópia antiga. |
| Um campo aparece como não observado ou indisponível | Preserve a indicação. Para E23, confira o ponto de entrada pelo atalho, pelo serviço ou pela aplicação que realmente consome o arquivo. |
| A capacidade do volume ou a referência funcional diverge | Use a medição atual. Prepare a cópia e o restauro de uma amostra antes de mudar caminhos, pesos ou configurações no host. |

O coletor usa consultas locais e metadados delimitados. A leitura atesta o momento da consulta. O percurso de abertura, geração e encerramento do assistente será verificado em E03–E08. [Etapas da implantação](../PC-PRINCIPAL.md#implantacao)
