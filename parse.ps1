$content = Get-Content -Raw -Path 'c:\Users\juany\Downloads\fotos\Desktop - 1.svg'

Write-Output "--- IMAGES ---"
$regexImages = [regex]'(?i)<image[^>]+href="([^"]+)"[^>]*x="([^"]+)"[^>]*y="([^"]+)"[^>]*width="([^"]+)"[^>]*height="([^"]+)"'
$matchesImages = $regexImages.Matches($content)
foreach ($m in $matchesImages) {
    Write-Output "href=$($m.Groups[1].Value) x=$($m.Groups[2].Value) y=$($m.Groups[3].Value) w=$($m.Groups[4].Value) h=$($m.Groups[5].Value)"
}

Write-Output "--- TEXTS ---"
$regexTexts = [regex]'(?i)<text[^>]*x="([^"]+)"[^>]*y="([^"]+)"[^>]*>([^<]+)</text>'
$matchesTexts = $regexTexts.Matches($content)
foreach ($m in $matchesTexts) {
    Write-Output "x=$($m.Groups[1].Value) y=$($m.Groups[2].Value) text=$($m.Groups[3].Value)"
}

Write-Output "--- COLORS ---"
$regexColors = [regex]'(?i)fill="(#[a-f0-9]{6})"'
$matchesColors = $regexColors.Matches($content)
$colors = @()
foreach ($m in $matchesColors) {
    $colors += $m.Groups[1].Value
}
$colors | Sort-Object -Unique | ForEach-Object { Write-Output $_ }
