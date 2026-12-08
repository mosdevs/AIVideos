Add-Type -AssemblyName System.Speech
$job=(Resolve-Path 'src/jobs/100 Words a Day').Path
$tdir=Join-Path $job '.work/project/timing'
$flags=[Reflection.BindingFlags]::Instance -bor [Reflection.BindingFlags]::NonPublic
foreach($id in @('S14','S15','S16','S22')) {
 $engine=New-Object System.Speech.Recognition.SpeechRecognitionEngine([System.Globalization.CultureInfo]::GetCultureInfo('en-US'))
 $script=(Get-Content -Raw -LiteralPath (Join-Path $job "VoiceSegments/$id.txt")).Trim()
 $sentences=($script -split '[.!?]')|Where-Object{ $_.Trim() }|ForEach-Object{ $_.Trim() -replace '[-,:;]',' ' }
 $choices=New-Object System.Speech.Recognition.Choices
 for($a=0;$a -lt $sentences.Count;$a++){for($b=$a;$b -lt $sentences.Count;$b++){$choices.Add(($sentences[$a..$b] -join ' '))}}
 $builder=New-Object System.Speech.Recognition.GrammarBuilder
 $builder.Culture=[Globalization.CultureInfo]::GetCultureInfo('en-US');$builder.Append($choices)
 $engine.LoadGrammar((New-Object System.Speech.Recognition.Grammar($builder)))
 $engine.SetInputToWaveFile((Join-Path $tdir "$id-16k.wav"))
 $engine.EndSilenceTimeout=[TimeSpan]::FromSeconds(.3);$engine.EndSilenceTimeoutAmbiguous=[TimeSpan]::FromSeconds(1)
 $results=@()
 for($i=0;$i -lt 50;$i++) {
   try{$r=$engine.Recognize()}catch{break}
   if($null -eq $r){continue}
   $results += [ordered]@{text=$r.Text;position=$r.Audio.AudioPosition.TotalSeconds;duration=$r.Audio.Duration.TotalSeconds;confidence=$r.Confidence;words=@($r.Words|ForEach-Object{[ordered]@{text=$_.Text;position=$_.GetType().GetField('_audioPosition',$flags).GetValue($_).TotalSeconds;duration=$_.GetType().GetField('_audioDuration',$flags).GetValue($_).TotalSeconds;confidence=$_.Confidence}})}
 }
 $results | ConvertTo-Json -Depth 8 | Set-Content -Encoding UTF8 -LiteralPath (Join-Path $tdir "$id-phrase-groups.json")
 Write-Output "$id $($results.text -join ' | ')"
 $engine.Dispose()
}

