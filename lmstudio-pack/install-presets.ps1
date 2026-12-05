# Install TER-AI LM Studio presets on Windows (PowerShell).
# Run from the folder containing the .preset.json files.
$ErrorActionPreference = "Stop"

$SrcDir = Split-Path -Parent $MyInvocation.MyCommand.Path
$DestDir = Join-Path $env:USERPROFILE ".lmstudio\config-presets"

New-Item -ItemType Directory -Force -Path $DestDir | Out-Null

$files = Get-ChildItem -Path $SrcDir -Filter "*.preset.json"
if (-not $files) {
  Write-Error "ERROR: no .preset.json files found in $SrcDir"
  exit 1
}

foreach ($f in $files) {
  Copy-Item $f.FullName -Destination $DestDir -Force
  Write-Output "Installed $($f.Name)"
}

Write-Output "Done. Reopen LM Studio, then select a preset from the Preset dropdown."
Write-Output "Destination: $DestDir"
