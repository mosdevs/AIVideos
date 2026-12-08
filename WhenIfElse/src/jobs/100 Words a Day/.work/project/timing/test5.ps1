Add-Type -AssemblyName System.Speech
$dir = Resolve-Path 'src/jobs/100 Words a Day/VoiceSegments'
$engine = New-Object System.Speech.Recognition.SpeechRecognitionEngine([System.Globalization.CultureInfo]::GetCultureInfo('en-US'))
$builder = New-Object System.Speech.Recognition.GrammarBuilder
$builder.Culture = [System.Globalization.CultureInfo]::GetCultureInfo('en-US')
$builder.Append((Get-Content -Raw -LiteralPath "$dir/S18.txt").Trim())
$grammar = New-Object System.Speech.Recognition.Grammar($builder)
$engine.LoadGrammar($grammar)
$engine.SetInputToWaveFile((Resolve-Path 'src/jobs/100 Words a Day/.work/project/timing/S18-16k.wav').Path)
$engine.InitialSilenceTimeout = [TimeSpan]::FromSeconds(5)
$engine.BabbleTimeout = [TimeSpan]::FromSeconds(5)
$results = @()
$r = $engine.Recognize(); if ($r) {
  $results += [ordered]@{text=$r.Text;confidence=$r.Confidence;position=$r.Audio.AudioPosition.TotalSeconds;duration=$r.Audio.Duration.TotalSeconds; words=@($r.Words | ForEach-Object { [ordered]@{text=$_.Text;start=$_.GetType().GetField('_audioPosition', [Reflection.BindingFlags]::Instance -bor [Reflection.BindingFlags]::NonPublic).GetValue($_).TotalSeconds;duration=$_.GetType().GetField('_audioDuration', [Reflection.BindingFlags]::Instance -bor [Reflection.BindingFlags]::NonPublic).GetValue($_).TotalSeconds;confidence=$_.Confidence} })}
}
$results | ConvertTo-Json -Depth 8 | Set-Content -Encoding UTF8 -LiteralPath 'src/jobs/100 Words a Day/.work/project/timing/S18-sapi-test.json'
 $engine.Dispose()
$results | ConvertTo-Json -Depth 8



