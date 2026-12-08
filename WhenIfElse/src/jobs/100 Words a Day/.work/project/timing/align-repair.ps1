$ErrorActionPreference = 'Stop'
Add-Type -AssemblyName System.Speech
$job=(Resolve-Path 'src/jobs/100 Words a Day').Path
$tdir=Join-Path $job '.work/project/timing'
$flags = [Reflection.BindingFlags]::Instance -bor [Reflection.BindingFlags]::NonPublic
$verification=Get-Content -Raw -LiteralPath (Join-Path $tdir 'pcm-verification.json') | ConvertFrom-Json
$scenes=@()
foreach($scene in $verification.scenes | Where-Object { $_.scene -in @('S14','S15','S16','S22') }) {
 $id=$scene.scene
 $derivative=Join-Path $tdir "$id-16k.wav"
 if(-not (Test-Path -LiteralPath $derivative)) { & 'C:/Users/Administrator/AppData/Local/Programs/FFmpeg/bin/ffmpeg.exe' -v error -n -i (Join-Path $job "VoiceSegments/normalized/$id.wav") -ar 16000 $derivative }
 $engine=New-Object System.Speech.Recognition.SpeechRecognitionEngine([System.Globalization.CultureInfo]::GetCultureInfo('en-US'))
 $builder=New-Object System.Speech.Recognition.GrammarBuilder
 $builder.Culture=[System.Globalization.CultureInfo]::GetCultureInfo('en-US')
 $script=(Get-Content -Raw -LiteralPath (Join-Path $job "VoiceSegments/$id.txt")).Trim()
 $builder.Append(($script.Replace('3','three') -replace '[-.,:;!?]',' '))
 $grammar=New-Object System.Speech.Recognition.Grammar($builder)
 $engine.LoadGrammar($grammar)
 $engine.SetInputToWaveFile($derivative)
 $engine.EndSilenceTimeout=[TimeSpan]::FromSeconds(5); $engine.EndSilenceTimeoutAmbiguous=[TimeSpan]::FromSeconds(5); $engine.InitialSilenceTimeout=[TimeSpan]::FromSeconds(5)
 $engine.BabbleTimeout=[TimeSpan]::FromSeconds(5)
 $result=$engine.Recognize()
 if($null -eq $result) { Write-Output "No alignment for $id"; $engine.Dispose(); continue }
 $base=$scene.start_seconds+$result.Audio.AudioPosition.TotalSeconds
 $words=@($result.Words | ForEach-Object {
   $position=$_.GetType().GetField('_audioPosition',$flags).GetValue($_).TotalSeconds
   $duration=$_.GetType().GetField('_audioDuration',$flags).GetValue($_).TotalSeconds
   [ordered]@{text=$_.Text; start_seconds=$base+$position;end_seconds=$base+$position+$duration;local_start_seconds=$result.Audio.AudioPosition.TotalSeconds+$position;duration_seconds=$duration;confidence=$_.Confidence}
 })
 $scenes+=[ordered]@{scene=$id;source_start_seconds=$scene.start_seconds;source_end_seconds=$scene.end_seconds;speech_start_seconds=$base;speech_end_seconds=$base+$result.Audio.Duration.TotalSeconds;confidence=$result.Confidence;text=$result.Text;matches_script=($result.Text -eq $script);words=$words}
 $scenes[-1] | ConvertTo-Json -Depth 12 | Set-Content -Encoding UTF8 -LiteralPath (Join-Path $tdir "$id-aligned.json"); Write-Output "$id aligned: $($result.Words.Count) words, confidence $($result.Confidence)"
 $engine.Dispose()
}
[ordered]@{method='Constrained local acoustic alignment with installed Microsoft Speech Recognizer 8.0 en-US via System.Speech. Recognition uses full scene script grammar; this verifies acoustic timing, not an independent transcript. Analysis-only 16 kHz WAV derivatives avoid the engine 48 kHz word-offset scaling defect. Word offsets read from existing private RecognizedWordUnit fields in the recorded System.Speech version.';assembly=[System.Speech.Recognition.SpeechRecognitionEngine].Assembly.FullName;voice_sha256=$verification.voice_sha256;analysis_sample_rate=16000;scenes=$scenes} | ConvertTo-Json -Depth 12 | Set-Content -Encoding UTF8 -LiteralPath (Join-Path $tdir 'word-alignment-repaired.json')




