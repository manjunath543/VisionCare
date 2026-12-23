$word = New-Object -ComObject Word.Application
$word.Visible = $false
Write-Host "Word COM Version: $($word.Version)"
$word.Quit()
