$ErrorActionPreference = 'Stop'
$job = (Resolve-Path (Join-Path $PSScriptRoot '../..')).Path
$project = $PSScriptRoot
$target = Join-Path $job 'assets/vids'
$attempts = Join-Path $project 'render-attempts'
$validation = Join-Path $project 'validation'
New-Item -ItemType Directory -Force -Path $target,$attempts,$validation | Out-Null
if (Get-ChildItem -LiteralPath $target -Filter '*.mp4' -File -ErrorAction SilentlyContinue) {
  throw 'The destination already contains MP4 files; preserving them and stopping.'
}
$node = 'C:/Users/Administrator/AppData/Local/Programs/NodeJS/node-v26.14.0-win-x64/node.exe'
$python = 'C:/Users/Administrator/.cache/codex-runtimes/codex-primary-runtime/dependencies/python/python.exe'
$launcher = 'C:/Users/Administrator/.codex/skills/hyperframes/scripts/plugin-cli.mjs'
$cli = 'C:/Users/Administrator/AppData/Local/npm-cache/_npx/110f701c48e68d66/node_modules/hyperframes/bin/hyperframes.mjs'
$env:PATH = 'C:/Users/Administrator/AppData/Local/Programs/FFmpeg/bin;' + $env:PATH
$total = 12371
$count = [int][math]::Ceiling($total / 900.0)
$progressPath = Join-Path $job '.work/progress.json'
$progress = Get-Content -LiteralPath $progressPath -Raw | ConvertFrom-Json
$progress.status = 'rendering'
$progress.started = (Get-Date).ToUniversalTime().ToString('o')
$progress | ConvertTo-Json -Depth 20 | Set-Content -LiteralPath $progressPath -Encoding utf8
for ($i=0; $i -lt $count; $i++) {
  $number = $i + 1
  $first = $i * 900
  $last = [math]::Min(($i + 1) * 900, $total)
  $name = '{0}.mp4' -f $number
  $final = Join-Path $target $name
  if (Test-Path -LiteralPath $final) { throw "Output collision: $final" }
  $token = [guid]::NewGuid().ToString('N')
  $temp = Join-Path $attempts ('clip-{0:D2}-{1}.mp4' -f $number,$token)
  $renderLog = Join-Path $attempts ('clip-{0:D2}-{1}.render.log' -f $number,$token)
  $validationLog = Join-Path $attempts ('clip-{0:D2}-{1}.validation.log' -f $number,$token)
  $start = '{0:F9}' -f ($first / 30.0)
  $end = '{0:F9}' -f ($last / 30.0)
  Write-Output "RENDER $name frames [$first,$last) seconds [$start,$end)"
  $args = @($launcher,'--script',$cli,'render','--quality','delivery','--fps','30','--workers','1','--start',$start,'--end',$end,'--output',$temp)
  & $node @args *> $renderLog
  $renderExit = $LASTEXITCODE
  if ($renderExit -ne 0 -or !(Test-Path -LiteralPath $temp)) {
    $progress.status = 'needs_attention'
    $progress.lastFailure = @{clip=$number;stage='render';exitCode=$renderExit;log=$renderLog}
    $progress | ConvertTo-Json -Depth 20 | Set-Content -LiteralPath $progressPath -Encoding utf8
    Write-Output "FAILED RENDER $name exit=$renderExit log=$renderLog"
    break
  }
  & $python (Join-Path $project 'validate_clips.py') $temp $first $last *> $validationLog
  $validationExit = $LASTEXITCODE
  $validationResult = Get-ChildItem -LiteralPath $validation -Recurse -Filter 'validation.json' -File | Sort-Object LastWriteTime -Descending | Select-Object -First 1
  if ($validationExit -ne 0 -or !$validationResult) {
    $progress.status = 'needs_attention'
    $progress.lastFailure = @{clip=$number;stage='validation';exitCode=$validationExit;log=$validationLog}
    $progress | ConvertTo-Json -Depth 20 | Set-Content -LiteralPath $progressPath -Encoding utf8
    Write-Output "FAILED VALIDATION $name exit=$validationExit log=$validationLog"
    break
  }
  $record = Get-Content -LiteralPath $validationResult.FullName -Raw | ConvertFrom-Json
  if ($record.status -ne 'validated' -or $record.start_frame -ne $first -or $record.end_frame -ne $last) {
    $progress.status = 'needs_attention'
    $progress.lastFailure = @{clip=$number;stage='validation';report=$validationResult.FullName;log=$validationLog}
    $progress | ConvertTo-Json -Depth 20 | Set-Content -LiteralPath $progressPath -Encoding utf8
    Write-Output "FAILED VALIDATION GATE $name; preserved attempt $temp"
    break
  }
  Move-Item -LiteralPath $temp -Destination $final
  $progress.expectedClips[$i].status = 'validated'
  $progress.expectedClips[$i] | Add-Member -NotePropertyName output -NotePropertyValue $final -Force
  $progress.expectedClips[$i] | Add-Member -NotePropertyName validation -NotePropertyValue $validationResult.FullName -Force
  $progress | ConvertTo-Json -Depth 20 | Set-Content -LiteralPath $progressPath -Encoding utf8
  Write-Output "VALIDATED $name frames=$($last-$first) bytes=$((Get-Item -LiteralPath $final).Length)"
}
$done = @($progress.expectedClips | Where-Object status -eq 'validated').Count
if ($done -eq $count) {
  $progress.status = 'all_clips_validated'
  $progress.completed = (Get-Date).ToUniversalTime().ToString('o')
} elseif ($progress.status -eq 'rendering') {
  $progress.status = 'partial'
}
$progress | ConvertTo-Json -Depth 20 | Set-Content -LiteralPath $progressPath -Encoding utf8
Write-Output "CLIP PROGRESS $done/$count status=$($progress.status)"
