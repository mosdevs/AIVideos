Add-Type -AssemblyName System.Speech
$dir = Resolve-Path 'src/jobs/100 Words a Day/VoiceSegments'
$engine = New-Object System.Speech.Recognition.SpeechRecognitionEngine([System.Globalization.CultureInfo]::GetCultureInfo('en-US'))
$builder = New-Object System.Speech.Recognition.GrammarBuilder
$builder.Culture = [System.Globalization.CultureInfo]::GetCultureInfo('en-US')
$builder.Append((Get-Content -Raw -LiteralPath "$dir/S18.txt").Trim())
$grammar = New-Object System.Speech.Recognition.Grammar($builder)
$engine.LoadGrammar($grammar)
$engine.SetInputToWaveFile("$dir/normalized/S18.wav")
$engine.InitialSilenceTimeout = [TimeSpan]::FromSeconds(5)
$engine.BabbleTimeout = [TimeSpan]::FromSeconds(5)
$results = @()
$r = $engine.Recognize(); if ($r) {
  $results += [ordered]@{text=$r.Text;confidence=$r.Confidence;position=$r.Audio.AudioPosition.TotalSeconds;duration=$r.Audio.Duration.TotalSeconds; words=@($r.Words | ForEach-Object { [ordered]@{text=$_.Text;start=$_.AudioPosition.TotalSeconds;duration=$_.AudioDuration.TotalSeconds;confidence=$_.Confidence} })}
}
$results | ConvertTo-Json -Depth 8 | Set-Content -Encoding UTF8 -LiteralPath 'src/jobs/100 Words a Day/.work/project/timing/S18-sapi-test.json'
$r.GetType().GetFields([Reflection.BindingFlags]::Instance -bor [Reflection.BindingFlags]::NonPublic) | Select-Object Name,FieldType; $r.Words[0].GetType().GetFields([Reflection.BindingFlags]::Instance -bor [Reflection.BindingFlags]::NonPublic) | Select-Object Name,FieldType; $engine.Dispose()
$results | ConvertTo-Json -Depth 8


