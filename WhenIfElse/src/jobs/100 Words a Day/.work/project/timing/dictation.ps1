Add-Type -AssemblyName System.Speech
$job=(Resolve-Path 'src/jobs/100 Words a Day').Path
$tdir=Join-Path $job '.work/project/timing'
$flags=[Reflection.BindingFlags]::Instance -bor [Reflection.BindingFlags]::NonPublic
foreach($id in @('S14','S15','S16','S22')) {
 $engine=New-Object System.Speech.Recognition.SpeechRecognitionEngine([System.Globalization.CultureInfo]::GetCultureInfo('en-US'))
 $engine.LoadGrammar((New-Object System.Speech.Recognition.DictationGrammar))
 $engine.SetInputToWaveFile((Join-Path $tdir "$id-16k.wav"))
 $results=@()
 while($true) {
   try{$r=$engine.Recognize()}catch{break}
   if($null -eq $r){break}
   $results += [ordered]@{text=$r.Text;position=$r.Audio.AudioPosition.TotalSeconds;duration=$r.Audio.Duration.TotalSeconds;confidence=$r.Confidence;words=@($r.Words|ForEach-Object{[ordered]@{text=$_.Text;position=$_.GetType().GetField('_audioPosition',$flags).GetValue($_).TotalSeconds;duration=$_.GetType().GetField('_audioDuration',$flags).GetValue($_).TotalSeconds;confidence=$_.Confidence}})}
 }
 $results | ConvertTo-Json -Depth 8 | Set-Content -Encoding UTF8 -LiteralPath (Join-Path $tdir "$id-dictation.json")
 Write-Output "$id $($results.text -join ' ')"
 $engine.Dispose()
}
