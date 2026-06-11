$ErrorActionPreference = "Continue"

$Root = Resolve-Path (Join-Path $PSScriptRoot "..")
$PaperDir = Join-Path $Root "paper"
$DownloadPdf = "C:/Users/wangz/Downloads/10.pdf"
$StatusPath = Join-Path $PaperDir "build_status.json"
$script:Steps = @()

function Add-Step {
    param(
        [string]$Name,
        [string]$Command,
        [int]$ExitCode,
        [string]$OutputFile
    )
    $script:Steps += [ordered]@{
        name = $Name
        command = $Command
        exit_code = $ExitCode
        output_file = $OutputFile
        time = (Get-Date).ToUniversalTime().ToString("s") + "Z"
    }
}

function Invoke-BuildStep {
    param(
        [string]$Name,
        [string]$Exe,
        [string[]]$ArgumentList
    )
    $OutputFile = Join-Path $PaperDir ("build_" + $Name + ".txt")
    Push-Location $PaperDir
    try {
        & $Exe @ArgumentList 2>&1 | Tee-Object -FilePath $OutputFile | Out-Null
        $Code = $LASTEXITCODE
    } catch {
        $_.Exception.Message | Tee-Object -FilePath $OutputFile
        $Code = 999
    } finally {
        Pop-Location
    }
    Add-Step -Name $Name -Command ($Exe + " " + ($ArgumentList -join " ")) -ExitCode $Code -OutputFile $OutputFile
    return [int]$Code
}

try {
    if (-not (Test-Path -LiteralPath (Join-Path $PaperDir "main.tex"))) {
        $payload = [ordered]@{
            status = "failed"
            reason = "paper/main.tex is missing"
            steps = $script:Steps
        }
        $payload | ConvertTo-Json -Depth 6 | Set-Content -LiteralPath $StatusPath -Encoding UTF8
        exit 0
    }

    $Pdflatex = Get-Command pdflatex -ErrorAction SilentlyContinue
    $Bibtex = Get-Command bibtex -ErrorAction SilentlyContinue
    if (-not $Pdflatex -or -not $Bibtex) {
        $payload = [ordered]@{
            status = "failed"
            reason = "pdflatex or bibtex missing"
            pdflatex = if ($Pdflatex) { $Pdflatex.Source } else { "MISSING" }
            bibtex = if ($Bibtex) { $Bibtex.Source } else { "MISSING" }
            steps = $script:Steps
        }
        $payload | ConvertTo-Json -Depth 6 | Set-Content -LiteralPath $StatusPath -Encoding UTF8
        exit 0
    }

    $ok = $true
    if ((Invoke-BuildStep -Name "pdflatex1" -Exe $Pdflatex.Source -ArgumentList @("-interaction=nonstopmode", "-halt-on-error", "main.tex")) -ne 0) { $ok = $false }
    if ($ok -and (Invoke-BuildStep -Name "bibtex" -Exe $Bibtex.Source -ArgumentList @("main")) -ne 0) { $ok = $false }
    if ($ok -and (Invoke-BuildStep -Name "pdflatex2" -Exe $Pdflatex.Source -ArgumentList @("-interaction=nonstopmode", "-halt-on-error", "main.tex")) -ne 0) { $ok = $false }
    if ($ok -and (Invoke-BuildStep -Name "pdflatex3" -Exe $Pdflatex.Source -ArgumentList @("-interaction=nonstopmode", "-halt-on-error", "main.tex")) -ne 0) { $ok = $false }

    $BuiltPdf = Join-Path $PaperDir "main.pdf"
    $copied = $false
    $downloadLength = 0
    if ($ok -and (Test-Path -LiteralPath $BuiltPdf)) {
        $DownloadDir = Split-Path -Parent $DownloadPdf
        if (-not (Test-Path -LiteralPath $DownloadDir)) {
            New-Item -ItemType Directory -Path $DownloadDir | Out-Null
        }
        Copy-Item -LiteralPath $BuiltPdf -Destination $DownloadPdf -Force
        if (Test-Path -LiteralPath $DownloadPdf) {
            $downloadLength = (Get-Item -LiteralPath $DownloadPdf).Length
            $copied = $downloadLength -gt 0
        }
        $resolvedBuilt = (Resolve-Path -LiteralPath $BuiltPdf).Path
        if ($resolvedBuilt.StartsWith((Resolve-Path -LiteralPath $PaperDir).Path)) {
            Remove-Item -LiteralPath $BuiltPdf -Force -ErrorAction SilentlyContinue
        }
    }

    $payload = [ordered]@{
        status = if ($copied) { "complete" } else { "failed" }
        ok = $ok
        copied_to_downloads = $copied
        downloads_pdf = $DownloadPdf
        downloads_pdf_bytes = $downloadLength
        local_pdf_removed = -not (Test-Path -LiteralPath $BuiltPdf)
        steps = $script:Steps
        time = (Get-Date).ToUniversalTime().ToString("s") + "Z"
    }
    $payload | ConvertTo-Json -Depth 8 | Set-Content -LiteralPath $StatusPath -Encoding UTF8
} catch {
    $payload = [ordered]@{
        status = "failed"
        reason = $_.Exception.Message
        steps = $script:Steps
        time = (Get-Date).ToUniversalTime().ToString("s") + "Z"
    }
    $payload | ConvertTo-Json -Depth 8 | Set-Content -LiteralPath $StatusPath -Encoding UTF8
}

exit 0
