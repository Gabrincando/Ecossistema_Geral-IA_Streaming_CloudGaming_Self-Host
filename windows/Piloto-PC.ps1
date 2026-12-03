#requires -Version 5.1
[CmdletBinding()]
param(
    [ValidateSet('Preparar','Medir')] [string] $Acao = 'Preparar',
    [string] $Destino = (Join-Path $PSScriptRoot 'Destino.json'),
    [ValidateRange(15, 600)] [int] $Segundos = 180,
    [switch] $Json
)

. (Join-Path $PSScriptRoot 'Inventario-Olivia.ps1')
$RaizProjeto = 'C:\!AI_Self_Host'
$NomesMotor = @('Bionic', 'LM Studio', 'lms', 'llama-server')

function Provar-Destino ([string]$Id, [string]$Identidade) {
    $sha = [Security.Cryptography.SHA256]::Create()
    try {
        $dados = [Text.Encoding]::UTF8.GetBytes("olivia-e23-v1:${Id}:${Identidade}")
        [BitConverter]::ToString($sha.ComputeHash($dados)).Replace('-', '').ToLowerInvariant()
    } finally { $sha.Dispose() }
}

function Conferir-Destino ($Dados, [string]$Identidade) {
    $id = [Guid]::Empty
    if (-not [Guid]::TryParse([string]$Dados.id, [ref]$id) -or $id -eq [Guid]::Empty -or
        $Dados.prova -cnotmatch '^[0-9a-f]{64}$') { throw 'destino_invalido' }
    if ((Provar-Destino $id.ToString('D') $Identidade) -cne $Dados.prova) { throw 'identidade_divergente' }
    return $id.ToString('D')
}

function Conferir-Local ([string]$Caminho, [bool]$Pasta = $false) {
    if ($Caminho -notmatch '^[a-zA-Z]:\\') { return 'fora_de_volume_fixo' }
    $unidade = [IO.DriveInfo]::new([IO.Path]::GetPathRoot($Caminho))
    if ($unidade.DriveType -ne [IO.DriveType]::Fixed) { return 'fora_de_volume_fixo' }
    Conferir-CaminhoFixo $Caminho $Pasta
}

function Observar-ArquivoProjeto ([string]$Caminho) {
    if ($Caminho -notmatch '^[a-zA-Z]:\\') { return $null }
    $arquivo = [IO.Path]::GetFullPath($Caminho)
    $prefixo = $RaizProjeto + '\'
    if (-not $arquivo.StartsWith($prefixo, [StringComparison]::OrdinalIgnoreCase)) { return $null }
    if ((Conferir-Local $arquivo) -ne 'presente') { return $null }
    $info = [IO.FileInfo]::new($arquivo)
    $hash = $null
    if ($info.Length -le 8MB -and $info.Extension -in '.lnk','.ps1','.vbs','.cmd','.bat','.py','.pyw','.md','.json') {
        $hash = (Get-FileHash -LiteralPath $arquivo -Algorithm SHA256).Hash.ToLowerInvariant()
    }
    [ordered]@{ relativo = $arquivo.Substring($prefixo.Length); tamanho_bytes = $info.Length
                ultima_gravacao_utc = $info.LastWriteTimeUtc.ToString('o'); sha256 = $hash }
}

function Resolver-Entrada ([string]$Alvo, [string]$Argumentos, [string]$Pasta) {
    $ext = [IO.Path]::GetExtension($Alvo)
    if ($ext -in '.ps1','.vbs','.cmd','.bat','.py','.pyw') { return (Observar-ArquivoProjeto $Alvo) }
    $motor = [IO.Path]::GetFileNameWithoutExtension($Alvo)
    if ($motor -notin 'powershell','pwsh','python','pythonw','py','pyw','wscript','cscript','cmd') { return $null }
    if ($Argumentos -match '(?i)(?:^|\s)[/-](?:encodedcommand|enc|command|c)\b' -and $motor -ne 'cmd') {
        return $null
    }
    $tokens = [regex]::Matches($Argumentos, '"([^"]+)"|([^\s"]+)')
    $candidatos = @(
        foreach ($token in $tokens) {
            $valor = $token.Value.Trim('"')
            if ($valor -notmatch '(?i)\.(ps1|vbs|cmd|bat|py|pyw)$') { continue }
            if ($valor -notmatch '^[a-zA-Z]:\\' -and $Pasta -match '^[a-zA-Z]:\\' -and -not [IO.Path]::IsPathRooted($valor)) {
                $valor = [IO.Path]::Combine($Pasta, $valor)
            }
            Observar-ArquivoProjeto $valor
        }
    )
    if ($candidatos.Count -eq 1) { return $candidatos[0] }
}

function Observar-Atalho ([string[]]$Pastas = @([Environment]::GetFolderPath('DesktopDirectory'),
                                             [Environment]::GetFolderPath('CommonDesktopDirectory'))) {
    $locais = $Pastas |
        Where-Object { $_ } | Select-Object -Unique
    $atalhos = @(
        foreach ($local in $locais) {
            foreach ($separador in @([char]0x2014, [char]0x2013, '-')) {
                $candidato = Join-Path $local "Ecossistema $separador Iniciar e parar.lnk"
                if ((Conferir-Local $candidato) -eq 'presente') { $candidato }
            }
        }
    )
    if ($atalhos.Count -ne 1) {
        return [ordered]@{ estado = $(if ($atalhos.Count) { 'ambiguo' } else { 'nao_localizado' }); total = $atalhos.Count }
    }
    $shell = New-Object -ComObject WScript.Shell
    $atalho = $shell.CreateShortcut($atalhos[0])
    $entrada = Resolver-Entrada $atalho.TargetPath $atalho.Arguments $atalho.WorkingDirectory
    [ordered]@{
        estado = $(if ($entrada) { 'entrada_localizada' } else { 'atalho_localizado_entrada_pendente' })
        sha256_atalho = (Get-FileHash -LiteralPath $atalhos[0] -Algorithm SHA256).Hash.ToLowerInvariant()
        tipo_destino = [IO.Path]::GetExtension([string]$atalho.TargetPath)
        entrada = $entrada
    }
}

function Listar-Candidatos {
    $base = Join-Path $RaizProjeto 'Modelos'
    if ((Conferir-Local $base $true) -ne 'presente') {
        return [ordered]@{ estado = 'raiz_indisponivel'; candidatos = @() }
    }
    $fila = [Collections.Generic.Queue[object]]::new()
    $fila.Enqueue(@{ caminho = $base; nivel = 0 })
    $resultado = [Collections.Generic.List[object]]::new()
    $visitados = 0
    while ($fila.Count -and $visitados -lt 1500) {
        $atual = $fila.Dequeue()
        foreach ($item in [IO.Directory]::EnumerateFileSystemEntries($atual.caminho)) {
            if (++$visitados -gt 1500) { break }
            $atributos = [IO.File]::GetAttributes($item)
            if ($atributos -band ([IO.FileAttributes]::ReparsePoint -bor [IO.FileAttributes]::Offline)) { continue }
            if ($atributos -band [IO.FileAttributes]::Directory) {
                if ($atual.nivel -lt 3) { $fila.Enqueue(@{ caminho = $item; nivel = $atual.nivel + 1 }) }
                continue
            }
            if ([IO.Path]::GetFileName($item) -match '(?i)^Qwen3[._-]5[-_ ]4B[-_ ]Q4_K_M\.gguf$') {
                $candidato = Observar-ArquivoProjeto $item
                if ($candidato) { $resultado.Add($candidato) }
            }
        }
    }
    [ordered]@{ estado = 'busca_delimitada'; itens_consultados = [Math]::Min($visitados, 1500)
                limite_atingido = ($visitados -ge 1500); candidatos = $resultado.ToArray() }
}

function Observar-ProcessosPiloto {
    foreach ($p in Get-Process -Name ($NomesMotor + @('hermes','sunshine','tailscaled','tailscale-ipn')) -ErrorAction SilentlyContinue) {
        $inicio = $null
        $versao = $null
        try {
            $inicio = $p.StartTime.ToUniversalTime().ToString('o')
            if ($p.ProcessName -in $NomesMotor -and $p.Path -and (Conferir-Local $p.Path) -eq 'presente') {
                if ([Diagnostics.FileVersionInfo]::GetVersionInfo($p.Path).ProductVersion -match '^v?(\d+(?:\.\d+){1,4})') {
                    $versao = $Matches[1]
                }
            }
        } catch { }
        [ordered]@{ nome = $p.ProcessName; pid = $p.Id; inicio_utc = $inicio; versao_binario = $versao }
    }
}

function Consultar-CatalogoLocal {
    $requisicao = [Net.HttpWebRequest]::Create('http://127.0.0.1:1234/api/v1/models')
    $requisicao.Proxy = $null
    $requisicao.AllowAutoRedirect = $false
    $requisicao.Timeout = 2000
    $requisicao.ReadWriteTimeout = 2000
    $resposta = $requisicao.GetResponse()
    try {
        if ([int]$resposta.StatusCode -ne 200) { throw 'catalogo_indisponivel' }
        $leitor = [IO.StreamReader]::new($resposta.GetResponseStream())
        try {
            $buffer = [char[]]::new(512kb + 1)
            $contagem = $leitor.ReadBlock($buffer, 0, $buffer.Length)
            if ($contagem -le 0) { throw 'catalogo_vazio' }
            if ($contagem -ge $buffer.Length) { throw 'catalogo_extenso' }
            $dados = (-join $buffer[0..($contagem - 1)]) | ConvertFrom-Json
        } finally { $leitor.Dispose() }
    } finally { $resposta.Dispose() }
    if ($null -eq $dados.PSObject.Properties['models'] -or $dados.models -isnot [array]) {
        throw 'catalogo_formato_desconhecido'
    }
    # Exportar apenas configurações numéricas. IDs, nomes e dados do servidor ficam no PC.
    foreach ($modelo in $dados.models) {
        if ($null -eq $modelo.PSObject.Properties['loaded_instances'] -or $modelo.loaded_instances -isnot [array]) {
            throw 'catalogo_instancias_desconhecidas'
        }
        foreach ($instancia in $modelo.loaded_instances) {
            $cfg = $instancia.PSObject.Properties['config']
            $contexto = $null
            $paralelo = $null
            if ($cfg -and $cfg.Value) {
                $p = $cfg.Value.PSObject.Properties['context_length']
                if ($p -and ($p.Value -is [int] -or $p.Value -is [long])) { $contexto = $p.Value }
                $p = $cfg.Value.PSObject.Properties['parallel']
                if ($p -and ($p.Value -is [int] -or $p.Value -is [long])) { $paralelo = $p.Value }
            }
            [ordered]@{ contexto = $contexto; paralelismo = $paralelo }
        }
    }
}

function Observar-API ([object[]]$Processos) {
    try {
        $escutas = @(Get-NetTCPConnection -State Listen -ErrorAction Stop |
                     Where-Object { $_.LocalPort -eq 1234 -and $_.LocalAddress -in '127.0.0.1','0.0.0.0','::1','::' })
    } catch { return [ordered]@{ estado = 'escuta_indisponivel' } }
    if (!$escutas.Count) { return [ordered]@{ estado = 'sem_escuta_na_porta_historica' } }
    $donos = @($escutas.OwningProcess | Select-Object -Unique)
    if ($donos.Count -ne 1 -or -not ($Processos | Where-Object {
        $_.pid -eq $donos[0] -and $_.nome -in @('Bionic','LM Studio','lms')
    })) { return [ordered]@{ estado = 'escuta_sem_atribuicao' } }
    try {
        $instancias = @(Consultar-CatalogoLocal)
        return [ordered]@{ estado = 'catalogo_observado'; pid = $donos[0]; instancias_carregadas = $instancias }
    } catch { return [ordered]@{ estado = 'escuta_observada_catalogo_indisponivel'; pid = $donos[0] } }
}

function Testar-RestauroSintetico ([string]$PastaBase) {
    $pasta = [IO.Path]::Combine($PastaBase, 'OlivIA-E03-' + [Guid]::NewGuid().ToString('N'))
    $null = [IO.Directory]::CreateDirectory($pasta)
    try {
        $origem = Join-Path $pasta 'original.md'
        $backup = Join-Path $pasta 'copia.md'
        $reposto = [IO.Path]::Combine($pasta, 'Restaurado', 'amostra.md')
        $amostra = "# Ensaio da OlivIA`r`nUma amostra sintetica.`r`n"
        [IO.File]::WriteAllText($origem, $amostra, [Text.UTF8Encoding]::new($false))
        $soma = (Get-FileHash -LiteralPath $origem -Algorithm SHA256).Hash
        [IO.File]::Copy($origem, $backup, $false)
        [IO.File]::Delete($origem)
        $null = [IO.Directory]::CreateDirectory([IO.Path]::GetDirectoryName($reposto))
        [IO.File]::Copy($backup, $reposto, $false)
        $abriu = [IO.File]::ReadAllText($reposto) -ceq $amostra
        if (!$abriu -or $soma -cne (Get-FileHash -LiteralPath $reposto -Algorithm SHA256).Hash) {
            throw 'restauro_divergente'
        }
        [ordered]@{ estado = 'verificado'; escopo = 'amostra_sintetica'; abriu = $abriu
                    sha256 = $soma.ToLowerInvariant(); tamanho_bytes = [IO.FileInfo]::new($reposto).Length }
    } finally {
        [IO.Directory]::Delete($pasta, $true)
    }
}

function Preparar-Piloto ([string]$Id, [string]$PastaLocal) {
    $inventario = Obter-Inventario
    $arquivos = [ordered]@{}
    foreach ($nome in 'README.md','ECOSSISTEMA.md','ESTADO.json') {
        $arquivos[$nome] = Observar-ArquivoProjeto (Join-Path $RaizProjeto $nome)
    }
    $processos = @(Observar-ProcessosPiloto)
    [ordered]@{
        procedimento = 'E23_E03'; id = $Id; coleta = [Guid]::NewGuid().ToString('D')
        data_utc = [DateTime]::UtcNow.ToString('o'); identidade_conferida = $true
        atalho = (Observar 'atalhos_do_desktop' { Observar-Atalho })
        arquivos = $arquivos
        qwen4b = (Observar 'pasta_modelos_delimitada' { Listar-Candidatos })
        processos = $processos
        api_local = (Observar-API $processos)
        recursos = [ordered]@{ ram = $inventario.ram; vram = $inventario.gpu.vram_nvidia; volume_c = $inventario.volume_c }
        servicos = $inventario.componentes.servicos
        restauro = (Observar 'pasta_temporaria_local' { Testar-RestauroSintetico $PastaLocal })
        pendencias = @('vincular controlador, Hermes, motor CUDA e perfil ao atalho',
                       'vincular peso convencional e hash ao catalogo em uso',
                       'realizar o ensaio pelo painel com perfil isolado e comprovar o encerramento')
    }
}

function Amostrar-Recursos {
    $ram = $null
    try {
        $so = Get-CimInstance -ClassName Win32_OperatingSystem -Property TotalVisibleMemorySize,FreePhysicalMemory -OperationTimeoutSec 3
        if ($so.TotalVisibleMemorySize -gt 0 -and $null -ne $so.FreePhysicalMemory) {
            $ram = [Math]::Round(($so.TotalVisibleMemorySize - $so.FreePhysicalMemory) / 1024, 2)
        }
    } catch { }
    [ordered]@{ utc = [DateTime]::UtcNow.ToString('o'); ram_usada_mib = $ram; vram = (Medir-Nvidia) }
}

function Medir-Piloto ([string]$Id, [int]$Limite) {
    $antes = @(Observar-ProcessosPiloto)
    $apiAntes = Observar-API $antes
    if ($apiAntes.estado -eq 'catalogo_observado' -and @($apiAntes.instancias_carregadas).Count) {
        throw 'modelo_preexistente_carregado'
    }
    $espaco = Observar 'Win32_LogicalDisk C: fixo antes do piloto' {
        $volume = Get-CimInstance -ClassName Win32_LogicalDisk -Filter "DeviceID = 'C:' AND DriveType = 3" -Property FreeSpace -OperationTimeoutSec 5
        if ($volume -and $null -ne $volume.FreeSpace) { [long]$volume.FreeSpace }
    }
    $amostras = [Collections.Generic.List[object]]::new()
    $relogio = [Diagnostics.Stopwatch]::StartNew()
    do {
        $amostras.Add((Amostrar-Recursos))
        Start-Sleep -Milliseconds 1500
    } while ($relogio.Elapsed.TotalSeconds -lt $Limite)
    $depois = @(Observar-ProcessosPiloto)
    $ram = @($amostras | ForEach-Object { $_.ram_usada_mib } | Where-Object { $null -ne $_ })
    $gpu = [ordered]@{}
    foreach ($quadro in $amostras) {
        if ($quadro.vram.estado -ne 'observado') { continue }
        foreach ($medida in $quadro.vram.valor) {
            $indice = [string]$medida.indice
            $uso = $medida.vram_total_mib - $medida.vram_livre_mib
            if (!$gpu.Contains($indice) -or $uso -gt $gpu[$indice]) { $gpu[$indice] = $uso }
        }
    }
    [ordered]@{
        procedimento = 'E04_E05_amostragem'; id = $Id; coleta = [Guid]::NewGuid().ToString('D')
        intervalo_s = [Math]::Round($relogio.Elapsed.TotalSeconds, 2); total_amostras = $amostras.Count
        ram_usada_pico_amostrado_mib = $(if ($ram.Count) { ($ram | Measure-Object -Maximum).Maximum })
        vram_usada_pico_amostrado_mib = $gpu
        volume_c_livre_antes = $espaco
        primeira = $amostras[0]; ultima = $amostras[$amostras.Count - 1]
        antes = $antes; depois = $depois; api_antes = $apiAntes; api_depois = (Observar-API $depois)
        primeiro_token_ms = $null; duracao_inferencia_ms = $null
    }
}

function Confirmar-Preparacao ([string]$Relatorios, [string]$Id) {
    if ((Conferir-Local $Relatorios $true) -ne 'presente') { throw 'preparacao_pendente' }
    $pastas = Get-ChildItem -LiteralPath $Relatorios -Directory |
        Sort-Object LastWriteTimeUtc -Descending | Select-Object -First 20
    foreach ($pasta in $pastas) {
        $arquivo = Join-Path $pasta.FullName 'E23-E03-preparacao.json'
        if ((Conferir-Local $arquivo) -ne 'presente' -or (Get-Item -LiteralPath $arquivo).Length -gt 512KB) {
            continue
        }
        try {
            $dados = Get-Content -LiteralPath $arquivo -Raw -Encoding UTF8 | ConvertFrom-Json
            if ($dados.id -ceq $Id -and $dados.identidade_conferida -eq $true -and
                $dados.restauro.estado -eq 'observado' -and $dados.restauro.valor.estado -eq 'verificado') { return }
        } catch { }
    }
    throw 'preparacao_pendente'
}

if ($MyInvocation.InvocationName -eq '.') { return }

try {
    if ([Environment]::OSVersion.Platform -ne [PlatformID]::Win32NT) { throw 'windows_necessario' }
    if ((Get-Item -LiteralPath $Destino).Length -gt 4096) { throw 'destino_invalido' }
    $id = Conferir-Destino (Get-Content -LiteralPath $Destino -Encoding UTF8 -Raw | ConvertFrom-Json) (Obter-Identidade)
    $local = [Environment]::GetFolderPath('LocalApplicationData')
    if ((Conferir-Local $local $true) -ne 'presente') { throw 'pasta_local_indisponivel' }
    $relatorios = Join-Path $local "OlivIA\Relatorios\$id"
    if ((Conferir-Local $relatorios $true) -notin 'presente','nao_encontrado') { throw 'pasta_local_indisponivel' }
    if ($Acao -eq 'Medir') {
        if ($Json) { throw 'modo_observacao_interativo' }
        Confirmar-Preparacao $relatorios $id
        Write-Host 'Confirme no painel o 4B convencional, CUDA, perfil restrito, 4096 tokens, uma geracao e MTP desligado.'
        Write-Host 'Use este coletor depois de conferir E23 e o restauro E03. O coletor apenas observa recursos.'
        if ((Read-Host 'Com os requisitos comprovados, digite MEDIR para iniciar a amostragem') -cne 'MEDIR') { exit 1 }
        Write-Host "Amostrando por cerca de $Segundos segundos. Rode a mensagem no painel e encerre a sessao de teste."
        $resultado = Medir-Piloto $id $Segundos
        $nome = 'E04-E05-amostragem.json'
    } else {
        $resultado = Preparar-Piloto $id $local
        $nome = 'E23-E03-preparacao.json'
    }
    if ($Json) {
        $resultado | ConvertTo-Json -Depth 10
        exit 0
    }
    $pasta = Join-Path $relatorios $resultado.coleta
    $null = [IO.Directory]::CreateDirectory($pasta)
    $saida = Join-Path $pasta $nome
    $resultado | ConvertTo-Json -Depth 10 | Set-Content -LiteralPath $saida -Encoding UTF8
    Write-Host "Relatorio salvo no PC: $saida"
} catch {
    $motivo = $_.Exception.Message
    if ($motivo -notin 'identidade_divergente','destino_invalido','windows_necessario','pasta_local_indisponivel',
        'modo_observacao_interativo','preparacao_pendente','modelo_preexistente_carregado') {
        $motivo = 'consulta_interrompida'
    }
    [Console]::Error.WriteLine("Etapa pendente. Motivo: $motivo.")
    exit 1
}
