<#
.SYNOPSIS
    Runs all local quality gates for the esphome-devices monorepo.
.DESCRIPTION
    Executes pytest, ruff, yamllint, standalone parity check, and semantic
    ESPHome config validation (modular vs standalone) for every device.
#>
[CmdletBinding()]
param(
    [string]$Device = ""
)

$ErrorActionPreference = "Stop"
$RepoRoot = Split-Path -Parent $PSScriptRoot
$VenvScripts = Join-Path $RepoRoot ".venv\Scripts"

function Resolve-Tool([string]$Name) {
    $venvCandidate = Join-Path $VenvScripts "$Name.exe"
    if (Test-Path $venvCandidate) {
        return $venvCandidate
    }
    $cmd = Get-Command $Name -ErrorAction SilentlyContinue
    if ($cmd) {
        return $cmd.Source
    }
    throw "Required tool '$Name' not found. Run setup in docs/en/development.md first."
}

$Python = Resolve-Tool "python"
$Pytest = Resolve-Tool "pytest"
$Ruff = Resolve-Tool "ruff"
$Yamllint = Resolve-Tool "yamllint"
$Esphome = Resolve-Tool "esphome"

Push-Location $RepoRoot
$CreatedSecrets = @()

try {
    Write-Host "`n[1/5] Running unit tests (pytest)..." -ForegroundColor Cyan
    & $Pytest
    if ($LASTEXITCODE -ne 0) { throw "pytest failed." }

    Write-Host "`n[2/5] Running Python linter (ruff)..." -ForegroundColor Cyan
    & $Ruff check --config .ruff.toml .dev-tools
    if ($LASTEXITCODE -ne 0) { throw "ruff check failed." }

    Write-Host "`n[3/5] Running YAML linter (yamllint)..." -ForegroundColor Cyan
    & $Yamllint -c .yamllint.yml .
    if ($LASTEXITCODE -ne 0) { throw "yamllint failed." }

    Write-Host "`n[4/5] Verifying standalone YAML parity..." -ForegroundColor Cyan
    if ($Device) {
        & $Python .dev-tools\sync_standalone.py --device $Device --check
    } else {
        & $Python .dev-tools\sync_standalone.py --all --check
    }
    if ($LASTEXITCODE -ne 0) { throw "Standalone parity check failed." }

    Write-Host "`n[5/5] Validating ESPHome configs & semantic parity..." -ForegroundColor Cyan
    $SecretsExample = Join-Path $RepoRoot "secrets.yaml.example"
    $RootSecrets = Join-Path $RepoRoot "secrets.yaml"
    if (-not (Test-Path $RootSecrets)) {
        Copy-Item $SecretsExample $RootSecrets
        $CreatedSecrets += $RootSecrets
    }

    $DeviceDirs = Get-ChildItem -Path (Join-Path $RepoRoot "devices") -Directory
    if ($Device) {
        $DeviceDirs = $DeviceDirs | Where-Object { $_.Name -eq $Device }
        if (-not $DeviceDirs) { throw "Device '$Device' not found under devices/." }
    }

    foreach ($Dir in $DeviceDirs) {
        $ManifestPath = Join-Path $Dir.FullName "device.yaml"
        if (-not (Test-Path $ManifestPath)) { continue }

        $Slug = $Dir.Name
        $DeviceSecrets = Join-Path $Dir.FullName "secrets.yaml"
        if (-not (Test-Path $DeviceSecrets)) {
            Copy-Item $SecretsExample $DeviceSecrets
            $CreatedSecrets += $DeviceSecrets
        }

        $EntryYaml = Join-Path $Dir.FullName "$Slug.yaml"
        $StandaloneYaml = Join-Path $Dir.FullName "$Slug-standalone.yaml"

        Write-Host "  -> Validating $Slug (modular vs standalone)..." -ForegroundColor Yellow
        $ModOut = & $Esphome config $EntryYaml
        if ($LASTEXITCODE -ne 0) {
            throw "esphome config failed for $EntryYaml"
        }

        $StdOut = & $Esphome config $StandaloneYaml
        if ($LASTEXITCODE -ne 0) {
            throw "esphome config failed for $StandaloneYaml"
        }

        $ModText = ($ModOut | Out-String)
        $StdText = ($StdOut | Out-String)

        $TmpMod = [System.IO.Path]::GetTempFileName()
        $TmpStd = [System.IO.Path]::GetTempFileName()
        try {
            $Utf8NoBom = [System.Text.UTF8Encoding]::new($false)
            [System.IO.File]::WriteAllText($TmpMod, $ModText, $Utf8NoBom)
            [System.IO.File]::WriteAllText($TmpStd, $StdText, $Utf8NoBom)
            & $Python .dev-tools\compare_esphome_config.py $TmpMod $TmpStd
            if ($LASTEXITCODE -ne 0) {
                throw "Semantic ESPHome config drift detected for $Slug"
            }
        } finally {
            Remove-Item $TmpMod, $TmpStd -ErrorAction SilentlyContinue
        }

        Write-Host "  OK: $Slug modular and standalone configs are valid and semantically identical." -ForegroundColor Green
    }

    Write-Host "`nAll quality gates passed!" -ForegroundColor Green
} finally {
    foreach ($SecretFile in $CreatedSecrets) {
        Remove-Item $SecretFile -ErrorAction SilentlyContinue
    }
    Pop-Location
}
