param(
    [Parameter(Mandatory = $true)]
    [string[]]$Slices,
    [string]$RunId = 'run_e5c51e649d8a',
    [string]$From = 'term_ca53ffec-32f9-499a-9065-b9df8657c2d9',
    [string]$Model = 'opencode-go/deepseek-v4.1-flash'
)

$ErrorActionPreference = 'Stop'
$root = Split-Path -Parent (Split-Path -Parent $PSScriptRoot)
$receiptDir = Join-Path $env:TEMP ("orca-review-" + [guid]::NewGuid().ToString('N'))
New-Item -ItemType Directory -Path $receiptDir | Out-Null

$jobs = foreach ($slice in $Slices) {
    $spec = Join-Path $root "reviews\orca\specs\$slice.md"
    if (-not (Test-Path -LiteralPath $spec)) { throw "Missing spec: $spec" }
    $out = Join-Path $receiptDir "$slice.out"
    $err = Join-Path $receiptDir "$slice.err"
    Start-Job -ScriptBlock {
        param($s, $o, $e, $title, $fromHandle, $modelId)
        & orca orchestration worker-start --environment local --from $fromHandle `
            --spec-file $s --worktree current --agent opencode --model $modelId `
            --task-title $title --json 1> $o 2> $e
    } -ArgumentList $spec, $out, $err, "Review $slice", $From, $Model
}

$jobs | Wait-Job | Out-Null
$jobs | ForEach-Object { Receive-Job $_ }
Get-ChildItem $receiptDir | ForEach-Object {
    "== $($_.Name)"
    Get-Content $_.FullName
}
Write-Output "RECEIPT_DIR=$receiptDir"
