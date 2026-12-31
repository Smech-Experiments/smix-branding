# Preview the Smix fastfetch logo in PowerShell.
Write-Host ''
foreach ($line in Get-Content (Join-Path $PSScriptRoot 'smix.txt')) { Write-Host "  $line" }
Write-Host ''
