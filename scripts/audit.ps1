[CmdletBinding()]
param()

$ErrorActionPreference = "Continue"
$Root = Split-Path -Parent $PSScriptRoot
Set-Location $Root
$Reports = Join-Path $Root "reports"
New-Item -ItemType Directory -Force -Path $Reports | Out-Null
$Stamp = (Get-Date).ToUniversalTime().ToString("yyyyMMddTHHmmssZ")
$Report = Join-Path $Reports "audit-$Stamp.txt"
$script:Failed = $false

function Write-Report([string]$Line) {
    $Line | Tee-Object -FilePath $Report -Append
}
function Invoke-Check([string]$Name, [string]$Command, [string[]]$Arguments) {
    Write-Report ""
    Write-Report "## $Name"
    Write-Report ("$ $Command " + ($Arguments -join " "))
    & $Command @Arguments 2>&1 | Tee-Object -FilePath $Report -Append
    if ($LASTEXITCODE -eq 0) {
        Write-Report "RESULT: PASS"
    } else {
        Write-Report "RESULT: FAIL (exit $LASTEXITCODE)"
        $script:Failed = $true
    }
}

Write-Report "Rust project audit | UTC $Stamp | commit $(git rev-parse HEAD 2>$null)"
if (-not (Get-Command cargo -ErrorAction SilentlyContinue)) {
    Write-Report "FATAL: cargo is not installed"
    exit 2
}
rustc --version 2>&1 | Tee-Object -FilePath $Report -Append
cargo --version 2>&1 | Tee-Object -FilePath $Report -Append

Invoke-Check "Formatting" "cargo" @("fmt", "--all", "--", "--check")
Invoke-Check "Clippy" "cargo" @("clippy", "--workspace", "--all-targets", "--all-features", "--", "-D", "warnings")
Invoke-Check "Tests" "cargo" @("test", "--workspace", "--all-features")
Invoke-Check "Documentation tests" "cargo" @("test", "--workspace", "--doc")
Invoke-Check "Documentation build" "cargo" @("doc", "--workspace", "--no-deps")

if (Get-Command cargo-deny -ErrorAction SilentlyContinue) {
    Invoke-Check "Dependency policy" "cargo" @("deny", "check")
} else {
    Write-Report ""
    Write-Report "## Dependency policy"
    Write-Report "RESULT: SKIP (cargo-deny is not installed)"
}

$Final = if ($script:Failed) { "FAIL" } else { "PASS" }
Write-Report ""
Write-Report "FINAL: $Final"
Write-Report "REPORT: $Report"
if ($script:Failed) { exit 1 } else { exit 0 }
