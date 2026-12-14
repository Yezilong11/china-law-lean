param([Parameter(Mandatory = $true)][string]$Slice)

$ErrorActionPreference = 'Continue'
$root = 'E:\法律+AI计划\05-Lean的形式化\china-law-lean'
$spec = Join-Path $root "reviews\round2\specs\$Slice.md"
$logDir = Join-Path $root 'reviews\round2\logs'
New-Item -ItemType Directory -Force -Path $logDir | Out-Null
$log = Join-Path $logDir "$Slice.jsonl"

if (-not (Test-Path -LiteralPath $spec)) { throw "Missing spec: $spec" }

Set-Location $root
& opencode run --dir $root --model 'opencode-go/deepseek-v4.1-flash' --variant max --auto --format json --file $spec -- 'Execute the attached task and write the required output files. Do not modify files outside the task scope.' *> $log
exit $LASTEXITCODE
