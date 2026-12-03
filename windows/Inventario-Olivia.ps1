#requires -Version 5.1
[CmdletBinding()]
param(
    [string] $Solicitacao,
    [string] $Modo,
    [string] $IdentidadeEsperada
)

Set-StrictMode -Version Latest
$ErrorActionPreference = 'Stop'
$VersaoExecutor = '1.0.0'
$Cultura = [Globalization.CultureInfo]::InvariantCulture

function Falhar ([string] $Mensagem) {
    [Console]::Error.WriteLine($Mensagem)
    exit 1
}

function Registro ([string] $Estado, [string] $Origem, $Valor, [string] $Motivo = '') {
    [ordered]@{ estado = $Estado; origem = $Origem; valor = $Valor; motivo = $Motivo }
}

function Obter-Identidade {
    # O identificador de instalação fica dentro do processo. O hash serve para
    # conferir continuidade por um transporte cuja origem já foi estabelecida.
    $visao = [Microsoft.Win32.RegistryView]::Registry32
    if ([Environment]::Is64BitOperatingSystem) { $visao = [Microsoft.Win32.RegistryView]::Registry64 }
    $base = [Microsoft.Win32.RegistryKey]::OpenBaseKey([Microsoft.Win32.RegistryHive]::LocalMachine, $visao)
    try {
        $chave = $base.OpenSubKey('SOFTWARE\Microsoft\Cryptography', $false)
        if ($null -eq $chave) { throw 'identidade_indisponivel' }
        try { $guidWindows = [Guid]::Parse([string]$chave.GetValue('MachineGuid')) }
        finally { $chave.Dispose() }
        if ($guidWindows -eq [Guid]::Empty) { throw 'identidade_indisponivel' }
    } finally { $base.Dispose() }
    $sha = [Security.Cryptography.SHA256]::Create()
    try {
        $bytes = [Text.Encoding]::UTF8.GetBytes('olivia-windows-v1:' + $guidWindows.ToString('D'))
        [BitConverter]::ToString($sha.ComputeHash($bytes)).Replace('-', '').ToLowerInvariant()
    } finally { $sha.Dispose() }
}

function Conferir-CaminhoFixo ([string] $Caminho, [bool] $Pasta = $false) {
    # Consulta atributos em ordem, da raiz ao alvo. Assim nunca atravessa
    # junções, pontos de montagem ou itens Offline para chegar a outro destino.
    $atual = [IO.Path]::GetPathRoot($Caminho)
    $segmentos = $Caminho.Substring($atual.Length).Split('\')
    try {
        foreach ($segmento in $segmentos) {
            $atual = [IO.Path]::Combine($atual, $segmento)
            $atributos = [IO.File]::GetAttributes($atual)
            if (($atributos -band ([IO.FileAttributes]::ReparsePoint -bor [IO.FileAttributes]::Offline)) -ne 0) {
                return 'redirecionado_ou_offline'
            }
        }
        if ((($atributos -band [IO.FileAttributes]::Directory) -ne 0) -ne $Pasta) { return 'tipo_inesperado' }
        return 'presente'
    } catch [IO.FileNotFoundException] { return 'nao_encontrado' }
    catch [IO.DirectoryNotFoundException] { return 'nao_encontrado' }
    catch { return 'consulta_falhou' }
}

function Observar ([string] $Origem, [scriptblock] $Consultar) {
    try {
        $medicao = & $Consultar
        if ($null -eq $medicao) { return (Registro 'nao_observado' $Origem $null 'sem_resultado') }
        return (Registro 'observado' $Origem $medicao)
    } catch {
        return (Registro 'indisponivel' $Origem $null 'consulta_falhou')
    }
}

function Observar-Arquivo ([string] $Caminho, [bool] $Pasta = $false) {
    $situacao = Conferir-CaminhoFixo $Caminho $Pasta
    if ($situacao -eq 'nao_encontrado') { return (Registro 'nao_observado' 'caminho_fixo' $null $situacao) }
    if ($situacao -ne 'presente') { return (Registro 'indisponivel' 'caminho_fixo' $null $situacao) }
    if ($Pasta) { return (Registro 'observado' 'caminho_fixo' ([ordered]@{ presente = $true })) }
    Observar 'metadados_de_arquivo_fixo' {
        $arquivo = Get-Item -LiteralPath $Caminho
        [ordered]@{ tamanho_bytes = [long]$arquivo.Length; ultima_gravacao_utc = $arquivo.LastWriteTimeUtc.ToString('o', $Cultura) }
    }
}

function Observar-VersaoSunshine {
    $programas = [Environment]::GetFolderPath([Environment+SpecialFolder]::ProgramFiles)
    if ([string]::IsNullOrEmpty($programas)) { return (Registro 'indisponivel' 'metadados_executavel_fixo' $null 'caminho_de_sistema_ausente') }
    $arquivo = [IO.Path]::Combine($programas, 'Sunshine', 'sunshine.exe')
    $situacao = Conferir-CaminhoFixo $arquivo
    if ($situacao -eq 'nao_encontrado') { return (Registro 'nao_observado' 'metadados_executavel_fixo' $null $situacao) }
    if ($situacao -ne 'presente') { return (Registro 'indisponivel' 'metadados_executavel_fixo' $null $situacao) }
    Observar 'metadados_executavel_fixo' {
        $versao = [Diagnostics.FileVersionInfo]::GetVersionInfo($arquivo).ProductVersion
        if ($versao -match '\bv?(\d+\.\d+(?:\.\d+){0,2})\b') {
            [ordered]@{ versao = $Matches[1] }
        } else {
            [ordered]@{ versao = $null; arquivo_presente = $true }
        }
    }
}

function Medir-Nvidia {
    $pastas = [ordered]@{
        sistema = [Environment]::GetFolderPath([Environment+SpecialFolder]::System)
        nv_smi = [IO.Path]::Combine([Environment]::GetFolderPath([Environment+SpecialFolder]::ProgramFiles), 'NVIDIA Corporation', 'NVSMI')
    }
    foreach ($pasta in $pastas.Values) {
        if ([string]::IsNullOrEmpty($pasta)) { continue }
        $candidato = [IO.Path]::Combine($pasta, 'nvidia-smi.exe')
        if ((Conferir-CaminhoFixo $candidato) -eq 'presente') { $executavel = $candidato; break }
    }
    if (-not (Test-Path Variable:executavel)) { return (Registro 'nao_observado' 'nvidia-smi' $null 'binario_ausente_em_caminhos_fixos') }

    $filho = New-Object Diagnostics.Process
    try {
        $filho.StartInfo.FileName = $executavel
        $filho.StartInfo.WorkingDirectory = [IO.Path]::GetDirectoryName($executavel)
        $filho.StartInfo.Arguments = '--query-gpu=index,memory.total,memory.free --format=csv,noheader,nounits'
        $filho.StartInfo.UseShellExecute = $false
        $filho.StartInfo.CreateNoWindow = $true
        $filho.StartInfo.RedirectStandardOutput = $true
        $filho.StartInfo.RedirectStandardError = $true
        $null = $filho.Start()
        $saida = $filho.StandardOutput.ReadToEndAsync()
        $erro = $filho.StandardError.ReadToEndAsync()
        if (-not $filho.WaitForExit(5000)) {
            try { $filho.Kill() } catch { }
            return (Registro 'indisponivel' 'nvidia-smi' $null 'tempo_limite')
        }
        if ($filho.ExitCode -ne 0 -or -not $saida.Wait(1000) -or -not $erro.Wait(1000)) {
            return (Registro 'indisponivel' 'nvidia-smi' $null 'consulta_falhou')
        }
        $amostras = @(
            foreach ($linha in $saida.Result.Trim() -split '\r?\n') {
                if ($linha -notmatch '^\s*(\d+)\s*,\s*(\d+)\s*,\s*(\d+)\s*$') {
                    return (Registro 'indisponivel' 'nvidia-smi' $null 'resposta_sem_medida')
                }
                [ordered]@{ indice = [int]$Matches[1]; vram_total_mib = [long]$Matches[2]; vram_livre_mib = [long]$Matches[3] }
            }
        )
        return (Registro 'observado' 'nvidia-smi' $amostras)
    } catch {
        return (Registro 'indisponivel' 'nvidia-smi' $null 'consulta_falhou')
    } finally { $filho.Dispose() }
}

function Observar-Processo ([string[]] $Nomes) {
    $ativos = @(Get-Process -Name $Nomes -ErrorAction SilentlyContinue)
    Registro 'observado' 'nomes_fixos_de_processo' ([ordered]@{ instancias = $ativos.Count })
}

function Observar-Servico ([string] $Nome) {
    Observar 'nome_fixo_de_servico' {
        $servico = Get-Service -Name $Nome -ErrorAction SilentlyContinue
        if ($null -ne $servico) { [ordered]@{ estado_servico = $servico.Status.ToString() } }
    }
}

function Obter-Inventario {
    $so = Get-CimInstance -ClassName Win32_OperatingSystem -Property Caption, Version, BuildNumber, OSArchitecture, FreePhysicalMemory -OperationTimeoutSec 5
    $windows = Registro 'observado' 'Win32_OperatingSystem' ([ordered]@{
        edicao = $so.Caption; versao = $so.Version; build = $so.BuildNumber; arquitetura = $so.OSArchitecture
    })
    $cpu = Observar 'Win32_Processor' {
        $processadores = @(Get-CimInstance -ClassName Win32_Processor -Property Name, NumberOfCores, NumberOfLogicalProcessors -OperationTimeoutSec 5 | ForEach-Object {
            [ordered]@{ modelo = $_.Name.Trim(); nucleos = $_.NumberOfCores; logicos = $_.NumberOfLogicalProcessors }
        })
        if ($processadores.Count -gt 0) { ,$processadores }
    }
    $ram = Observar 'Win32_ComputerSystem e Win32_OperatingSystem' {
        $computador = Get-CimInstance -ClassName Win32_ComputerSystem -Property TotalPhysicalMemory -OperationTimeoutSec 5
        $livre = if ($null -ne $so.FreePhysicalMemory) { [long]$so.FreePhysicalMemory * 1024 }
        if ($null -ne $computador -and $computador.TotalPhysicalMemory -gt 0) {
            [ordered]@{ total_bytes = [long]$computador.TotalPhysicalMemory; livre_bytes = $livre }
        }
    }
    $adaptadores = Observar 'Win32_VideoController' {
        $controladores = @(Get-CimInstance -ClassName Win32_VideoController -Property Name, DriverVersion -OperationTimeoutSec 5 | ForEach-Object {
            [ordered]@{ modelo = $_.Name; driver = $_.DriverVersion }
        })
        if ($controladores.Count -gt 0) { ,$controladores }
    }
    $volume = Observar 'Win32_LogicalDisk C: fixo' {
        $disco = Get-CimInstance -ClassName Win32_LogicalDisk -Filter "DeviceID = 'C:' AND DriveType = 3" -Property Size, FreeSpace -OperationTimeoutSec 5
        if ($null -ne $disco -and $disco.Size -gt 0) {
            $livre = if ($null -ne $disco.FreeSpace) { [long]$disco.FreeSpace }
            [ordered]@{ capacidade_bytes = [long]$disco.Size; livre_bytes = $livre }
        }
    }
    $raiz = 'C:\!AI_Self_Host'
    $locais = [ordered]@{}
    if ($volume.estado -eq 'observado') {
        $raizIA = Observar-Arquivo $raiz $true
        $raizProgramas = Observar-Arquivo 'C:\!SelfHosting\Programas' $true
        foreach ($nome in @('Modelos','Hermes','Registros')) {
            $locais[$nome] = Observar-Arquivo ([IO.Path]::Combine($raiz, $nome)) $true
        }
        foreach ($nome in @('README.md','ECOSSISTEMA.md','ESTADO.json')) {
            $locais[$nome] = Observar-Arquivo ([IO.Path]::Combine($raiz, $nome))
        }
    } else {
        $raizIA = $raizProgramas = Registro 'indisponivel' 'caminho_fixo' $null 'volume_fixo_nao_confirmado'
    }
    [ordered]@{
        windows = $windows
        cpu = $cpu
        ram = $ram
        gpu = [ordered]@{ adaptadores = $adaptadores; vram_nvidia = (Medir-Nvidia) }
        volume_c = $volume
        componentes = [ordered]@{
            raiz_ia = $raizIA
            raiz_programas = $raizProgramas
            locais_do_projeto = $locais
            sunshine_executavel = (Observar-VersaoSunshine)
            processos = [ordered]@{
                bionic_lm_studio = (Observar-Processo @('Bionic','LM Studio','lms'))
                hermes = (Observar-Processo @('hermes'))
                sunshine = (Observar-Processo @('sunshine'))
                tailscale = (Observar-Processo @('tailscaled','tailscale-ipn'))
            }
            servicos = [ordered]@{ sunshine = (Observar-Servico 'SunshineService'); tailscale = (Observar-Servico 'Tailscale') }
            pendencias_de_atribuicao = @('atalho ativo e controlador', 'versoes do motor e do Hermes', 'pesos ativos e catalogo')
        }
    }
}

if ($MyInvocation.InvocationName -eq '.') { return }

$pedido = [Guid]::Empty
if (-not [Guid]::TryParse($Solicitacao, [ref]$pedido) -or $pedido -eq [Guid]::Empty) {
    Falhar 'Informe -Solicitacao com um GUID novo.'
}
if ($Modo -notin @('Identidade','Inventario')) { Falhar 'Informe -Modo Identidade ou Inventario.' }
if ($Modo -eq 'Inventario' -and $IdentidadeEsperada -notmatch '^[a-fA-F0-9]{64}$') {
    Falhar 'O inventário exige -IdentidadeEsperada, obtida na etapa de identidade.'
}
if ($Modo -eq 'Identidade' -and $PSBoundParameters.ContainsKey('IdentidadeEsperada')) {
    Falhar 'Use -IdentidadeEsperada com -Modo Inventario.'
}
if ([Environment]::OSVersion.Platform -ne [PlatformID]::Win32NT) { Falhar 'Execute o coletor no Windows do PC principal.' }

try { $identidade = Obter-Identidade }
catch { Falhar 'A identidade local do Windows está indisponível.' }
if ($Modo -eq 'Inventario' -and $identidade -ine $IdentidadeEsperada) {
    Falhar 'A identidade do Windows diverge da esperada. O inventário não foi iniciado.'
}
$inventario = $null
if ($Modo -eq 'Inventario') {
    try { $inventario = Obter-Inventario }
    catch { Falhar 'A consulta básica do Windows falhou. O inventário não foi produzido.' }
}
[ordered]@{
    solicitacao = $pedido.ToString('D')
    versao_executor = $VersaoExecutor
    utc = [DateTime]::UtcNow.ToString('o', $Cultura)
    sistema = 'Windows'
    identidade = $identidade
    modo = $(if ($Modo -eq 'Identidade') { 'Identidade' } else { 'Inventario' })
    inventario = $inventario
} | ConvertTo-Json -Depth 9
