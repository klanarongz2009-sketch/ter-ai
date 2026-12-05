param(
  [string]$Model = ""
)

$BaseUrl = "http://127.0.0.1:1234/v1"

Write-Host "Checking $BaseUrl/models"
Invoke-RestMethod -Uri "$BaseUrl/models" -Method Get

if ([string]::IsNullOrWhiteSpace($Model)) {
  Write-Host "No model ID supplied. List output above, then rerun with the loaded model ID:"
  Write-Host "  .\test-endpoint.ps1 <model-id>"
  exit 0
}

Write-Host "Sending test completion for model: $Model"
$Body = @{
  model = $Model
  messages = @(@{ role = "user"; content = "Say ok" })
  max_tokens = 16
} | ConvertTo-Json -Depth 5

Invoke-RestMethod -Uri "$BaseUrl/chat/completions" -Method Post `
  -ContentType "application/json" -Body $Body
