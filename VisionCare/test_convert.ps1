$word = New-Object -ComObject Word.Application
$word.Visible = $false
$doc = $word.Documents.Open("d:\VisionCare\test_border.docx")
$doc.ExportAsFixedFormat("d:\VisionCare\test_border.pdf", 17)
$doc.Close([Microsoft.Office.Interop.Word.WdSaveOptions]::wdDoNotSaveChanges)
$word.Quit()
Write-Host "PDF exported successfully!"
