#requires -Version 5.1
Set-StrictMode -Version Latest
$ErrorActionPreference = 'Stop'

. (Join-Path $PSScriptRoot 'Piloto-PC.ps1')

$idTeste = '8af8f330-e935-44c1-abce-2aa30125c66d'
$destinoTeste = @{ id = $idTeste; prova = '1f884c5d752085d5d22210ac165f281f35b024964fc63ada5a18739a95c00c28' }
if ((Conferir-Destino $destinoTeste ('a' * 64)) -cne $idTeste) { throw 'O vínculo fictício foi recusado.' }
try {
    $null = Conferir-Destino $destinoTeste ('b' * 64)
    throw 'O vínculo divergente foi aceito.'
} catch { if ($_.Exception.Message -ne 'identidade_divergente') { throw } }

$lab = Join-Path ([IO.Path]::GetTempPath()) ('olivia-pc-' + [Guid]::NewGuid().ToString('N'))
$null = [IO.Directory]::CreateDirectory($lab)
try {
    $restauro = Testar-RestauroSintetico $lab
    if ($restauro.estado -ne 'verificado' -or !$restauro.abriu -or $restauro.tamanho_bytes -ne 44) {
        throw 'O restauro sintético não conferiu.'
    }
    if (@(Get-ChildItem -LiteralPath $lab).Count) { throw 'O restauro deixou arquivos temporários.' }

    if ([Environment]::OSVersion.Platform -eq [PlatformID]::Win32NT) {
        $RaizProjeto = Join-Path $lab 'projeto'
        $modelos = [IO.Path]::Combine($RaizProjeto, 'Modelos', 'Catalogo')
        $null = [IO.Directory]::CreateDirectory($modelos)
        [IO.File]::WriteAllBytes((Join-Path $modelos 'Qwen3.5-4B-Q4_K_M.gguf'), [byte[]](1,2,3))
        [IO.File]::WriteAllBytes((Join-Path $modelos 'Qwen3.5-4B-Heretic-Q4_K_M.gguf'), [byte[]](4,5))
        $encontrados = Listar-Candidatos
        if ($encontrados.candidatos.Count -ne 1 -or $encontrados.candidatos[0].tamanho_bytes -ne 3) {
            throw 'A busca de candidatos não ficou no escopo previsto.'
        }
        $script = Join-Path $RaizProjeto 'painel de teste.ps1'
        [IO.File]::WriteAllText($script, '# Apenas metadados no ensaio')
        $com = New-Object -ComObject WScript.Shell
        $arquivoAtalho = Join-Path $lab "Ecossistema $([char]0x2014) Iniciar e parar.lnk"
        $atalho = $com.CreateShortcut($arquivoAtalho)
        $atalho.TargetPath = (Join-Path $PSHOME 'powershell.exe')
        $atalho.Arguments = '-NoProfile -File "' + $script + '"'
        $atalho.WorkingDirectory = $RaizProjeto
        $atalho.Save()
        $observado = Observar-Atalho @($lab)
        if ($observado.estado -ne 'entrada_localizada' -or $observado.entrada.relativo -cne 'painel de teste.ps1') {
            throw 'A entrada do atalho fictício não foi reconhecida.'
        }
        $fora = Join-Path $lab 'arquivo.ps1'
        [IO.File]::WriteAllText($fora, '# Fora do projeto')
        if (Resolver-Entrada $fora '' $lab) { throw 'O observador atravessou a raiz do projeto.' }

        # Testar a entrada normal com o coletor, o registro de identidade e o CIM reais do laboratório.
        $pedidoReal = [Guid]::NewGuid().ToString('D')
        $provaReal = Provar-Destino $pedidoReal (Obter-Identidade)
        $referencia = Join-Path $lab 'Destino.json'
        @{ id = $pedidoReal; prova = $provaReal } | ConvertTo-Json |
            Set-Content -LiteralPath $referencia -Encoding UTF8
        $powershell = Join-Path $PSHOME 'powershell.exe'
        $saida = & $powershell -NoLogo -NoProfile -NonInteractive -File (Join-Path $PSScriptRoot 'Piloto-PC.ps1') -Json -Destino $referencia
        if ($LASTEXITCODE -ne 0) { throw 'A coleta E23/E03 falhou no Windows de ensaio.' }
        $recibo = ($saida -join "`n") | ConvertFrom-Json
        if ($recibo.id -cne $pedidoReal -or !$recibo.identidade_conferida -or
            $recibo.restauro.valor.estado -cne 'verificado' -or $recibo.recursos.ram.estado -ne 'observado' -or
            $recibo.recursos.volume_c.estado -ne 'observado') {
            throw 'O recibo da entrada normal está incompleto.'
        }
        Write-Host 'No Windows de ensaio passaram atalho, candidatos GGUF e a coleta E23/E03.'
    }
} finally {
    [IO.Directory]::Delete($lab, $true)
}

Write-Host 'Vínculo de identidade e restauro sintético conferidos.'
