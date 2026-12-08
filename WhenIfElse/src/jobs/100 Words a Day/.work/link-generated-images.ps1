# Run only after the 20 Flow upscales have been copied and validated in assets/pics.
# This script edits only this job's EditScript.txt and preserves its source backup.
[CmdletBinding()]
param()

Set-StrictMode -Version Latest
$ErrorActionPreference = 'Stop'

$jobDirectory = [System.IO.Path]::GetFullPath((Join-Path $PSScriptRoot '..'))
if ((Split-Path $jobDirectory -Leaf) -cne '100 Words a Day') {
    throw 'This script must stay inside the selected 100 Words a Day job.'
}
$editPath = Join-Path $jobDirectory 'EditScript.txt'
$picturesDirectory = Join-Path $jobDirectory 'assets\pics'
$utf8 = [System.Text.UTF8Encoding]::new($false)
$original = [System.IO.File]::ReadAllText($editPath, [System.Text.Encoding]::UTF8)
$newline = if ($original.Contains("`r`n")) { "`r`n" } else { "`n" }
$narrationPattern = '(?m)^NARRATION: [^\r\n]*'
$originalNarrations = @([regex]::Matches($original, $narrationPattern) | ForEach-Object { $_.Value })
if ($originalNarrations.Count -ne 22) { throw 'Expected 22 source narration passages.' }
if ([regex]::IsMatch($original, '(?m)^ASSET:')) {
    throw 'ASSET entries already exist; refuse to duplicate or overwrite an existing handoff.'
}

# Verify the complete, exactly numbered JPEG set before touching the edit script.
$expectedFiles = @(1..20 | ForEach-Object { "$_.jpg" })
$actualJpegs = @(Get-ChildItem -LiteralPath $picturesDirectory -File | Where-Object { $_.Extension -match '^\.jpe?g$' })
if ($actualJpegs.Count -ne 20) { throw "Expected exactly 20 JPEG images; found $($actualJpegs.Count)." }
foreach ($name in $expectedFiles) {
    $imagePath = Join-Path $picturesDirectory $name
    if (-not (Test-Path -LiteralPath $imagePath -PathType Leaf)) { throw "Missing asset: $name" }
    $bytes = [System.IO.File]::ReadAllBytes($imagePath)
    if ($bytes.Length -lt 1000 -or $bytes[0] -ne 0xFF -or $bytes[1] -ne 0xD8 -or $bytes[2] -ne 0xFF) {
        throw "Asset is not a nonempty JPEG: $name"
    }
}

function Replace-ExactlyOnce {
    param([string]$Text, [string]$Old, [string]$New)
    $occurrences = [regex]::Matches($Text, [regex]::Escape($Old)).Count
    if ($occurrences -ne 1) { throw "Expected one source fragment, found ${occurrences}: $Old" }
    return $Text.Replace($Old, $New)
}

$stylePattern = '(?ms)^IMAGE STYLE AND CONTINUITY\r?\n.*?(?=^- Proposed visual lock:)'
if ([regex]::Matches($original, $stylePattern).Count -ne 1) { throw 'Cannot locate the original shared style block.' }
$styleReplacement = @(
    'IMAGE STYLE AUTHORITY AND STORY CONTINUITY'
    'Use ../../reference-assets/ImageGenerationStyle.md exclusively for visual style. Disregard other image-style prescriptions in this script; retain the story-specific character, outfit, prop and geography locks below. Each IMAGE field describes the scene content; EDIT and OVERLAY describe later editable finishing.'
    'The supplied JPEGs are clean image plates. Exact ledger totals, handwritten replies, labels, phone messages, route wording and recorder waveforms mentioned below are added as editable page/screen graphics in post, not generated lettering. Preserve clean screen and paper areas for those replacements.'
) -join $newline
$updated = [regex]::Replace($original, $stylePattern, [System.Text.RegularExpressions.MatchEvaluator]{ param($m) $styleReplacement + $newline })
$updated = Replace-ExactlyOnce $updated '- One primary image per scene is listed below. Where EDIT calls for an internal close view, derive a clean crop from adequate source resolution or generate a matching insert from the same IMAGE brief and continuity locks.' '- Each scene references its supplied image directly. S16 reuses the S14 overhead plate and S18 reuses the S17 recorder plate; these two UI changes require no additional generation. Where EDIT calls for an internal close view, crop the supplied upscale without inventing a new viewpoint.'

$handoff = @(
    'IMAGE ASSET HANDOFF'
    '20 Flow stills downloaded using the upscaled option, saved as assets/pics/1.jpg through assets/pics/20.jpg. Paths below are relative to this EditScript.txt. All 22 scenes have direct ASSET references; S16 reuses assets/pics/14.jpg from S14, and S18 reuses assets/pics/16.jpg from S17 with separately editable screen content. No additional image is required for those two sequences.'
    'Flow project: https://flow.google.com/project/f9ca6bcf-111c-4235-95c5-469088b473a6'
    'All exact text, arithmetic, ledger totals, interfaces and waveforms remain editable finishing work. The image files provide the physical setting, props and clean graphic surfaces.'
    ''
) -join $newline
$updated = Replace-ExactlyOnce $updated 'BEGIN COPY-READY SCENE HANDOFF' ($handoff + $newline + 'BEGIN COPY-READY SCENE HANDOFF')

$sceneToImage = @(1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,14,16,16,17,18,19,20)
$scenePattern = '(?ms)^S(?<number>\d{2}) —[^\r\n]*\r?\n.*?(?=^S\d{2} —|^END COPY-READY SCENE HANDOFF)'
if ([regex]::Matches($updated, $scenePattern).Count -ne 22) { throw 'Expected exactly 22 scene blocks.' }
$updated = [regex]::Replace($updated, $scenePattern, [System.Text.RegularExpressions.MatchEvaluator]{
    param($match)
    $sceneNumber = [int]$match.Groups['number'].Value
    $block = $match.Value
    $imageNumber = $sceneToImage[$sceneNumber - 1]
    $assetLine = "ASSET: assets/pics/$imageNumber.jpg"
    if ($sceneNumber -eq 16) { $assetLine += ' (reuse S14; overhead crop with editable sent key-answer screen)' }
    if ($sceneNumber -eq 18) { $assetLine += ' (reuse S17; editable sent waveform and three-word reveal)' }

    switch ($sceneNumber) {
        11 {
            $block = Replace-ExactlyOnce $block "beside the chair label and Nina's ledger at 77/100" "beside the table's paper label and Nina's ledger; add 77/100 as editable type"
        }
        14 {
            $block = Replace-ExactlyOnce $block 'A key and two unpacked cups sit nearby.' 'A key and two cups still nestled in loose packing paper sit nearby, awaiting the unpacking in S19.'
        }
        15 {
            $block = Replace-ExactlyOnce $block 'the two cups remain unpacked beside a box.' 'the two cups remain nestled in loose packing paper beside a box, awaiting the unpacking in S19.'
        }
        16 {
            $newImage = "IMAGE: Reuse the clean overhead phone/table plate from S14 (assets/pics/14.jpg). Crop toward the phone and key while retaining the actual overhead viewpoint, narrow wooden table and nearby packing paper. Replace the clean screen in editing with the father's practical spare-key question and Nina's already-sent written answer. The recorder remains available with no recorded waveform; add all exact interface content separately."
            $newEdit = 'EDIT: At "Her first impulse was to record that...", cut to a tighter overhead crop of assets/pics/14.jpg. Add the sent written key answer as editable screen graphics. Hold the physical plate fixed; change only the crop and editable screen content.'
            $block = [regex]::Replace($block, '(?m)^IMAGE: [^\r\n]*', [System.Text.RegularExpressions.MatchEvaluator]{ param($m) $newImage })
            $block = [regex]::Replace($block, '(?m)^EDIT: [^\r\n]*', [System.Text.RegularExpressions.MatchEvaluator]{ param($m) $newEdit })
        }
        18 {
            $newImage = "IMAGE: Reuse S17's clean recorder phone plate (assets/pics/16.jpg), preserving its actual phone position, blue sleeve, narrow table and warm lamp reflections. Add the already-sent written invitation and a short sent voice-message waveform as editable screen graphics. Reserve the clear space beside the phone for the three separately numbered words; the JPEG itself contains clean screen areas rather than generated interface text."
            $newEdit = 'EDIT: At "She pressed record. Come for tea. Three...", hold assets/pics/16.jpg from S17 and replace the waiting-recorder UI with the short sent waveform in editing. Reveal the exact editable words 98 COME / 99 FOR / 100 TEA. Keep the plate and framing static for the payoff.'
            $block = [regex]::Replace($block, '(?m)^IMAGE: [^\r\n]*', [System.Text.RegularExpressions.MatchEvaluator]{ param($m) $newImage })
            $block = [regex]::Replace($block, '(?m)^EDIT: [^\r\n]*', [System.Text.RegularExpressions.MatchEvaluator]{ param($m) $newEdit })
        }
        19 {
            $newImage = "IMAGE: Tight table-height insert of Nina's blue-cuffed glossy hand setting down the second of two fully unpacked cream ceramic mugs at the flat's narrow wooden table. Loose packing paper lies to one side and the phone is face-up with a clean screen. Focus on cups and hand contact; bodies and room furniture are outside the crop."
            $block = [regex]::Replace($block, '(?m)^IMAGE: [^\r\n]*', [System.Text.RegularExpressions.MatchEvaluator]{ param($m) $newImage })
        }
        20 {
            $block = Replace-ExactlyOnce $block 'holds a small worn chair cushion; Nina' 'holds a small worn chair cushion with a plain paper slip for his written question; Nina'
            $block = Replace-ExactlyOnce $block 'with no chair in transit.' "with his original chair remaining at the house. Add the father's written cushion question separately on the clean paper slip."
        }
    }

    if ([regex]::Matches($block, '(?m)^IMAGE:').Count -ne 1) { throw "Missing or duplicated IMAGE field in S$sceneNumber." }
    return [regex]::Replace($block, '(?m)^IMAGE:', [System.Text.RegularExpressions.MatchEvaluator]{ param($m) $assetLine + $newline + 'IMAGE:' })
})

$oldTemplate = "Create one image for [SCENE ID]. Apply the IMAGE STYLE block, the named character/outfit/prop locks, and this scene's IMAGE brief. Produce one fixed 16:9 still. Leave exact document/screen text for editable overlays in post. Use the NARRATION for context only; do not put narration or EDIT camera instructions into the picture."
$newTemplate = "Use the ASSET file named in [SCENE ID]. For any separately authorized replacement generation, use ../../reference-assets/ImageGenerationStyle.md exclusively, retain the named story-specific outfit/prop locks and scene content, and produce one fixed 16:9 still. Leave exact document/screen text, ledger totals and waveforms for editable graphics. Use NARRATION for context only. S16 and S18 reuse their named plates and require only editable screen changes."
$updated = Replace-ExactlyOnce $updated $oldTemplate $newTemplate

function Assert-UpdatedHandoff {
    param([string]$Text)
    $narrations = @([regex]::Matches($Text, $narrationPattern) | ForEach-Object { $_.Value })
    if ($narrations.Count -ne $originalNarrations.Count) { throw 'Narration count changed.' }
    for ($i = 0; $i -lt $originalNarrations.Count; $i++) {
        if ($narrations[$i] -cne $originalNarrations[$i]) { throw "Narration changed in scene $($i + 1)." }
    }
    $assets = @([regex]::Matches($Text, '(?m)^ASSET: assets/pics/(?<filename>\d+\.jpg)'))
    if ($assets.Count -ne 22) { throw "Expected 22 ASSET entries, found $($assets.Count)." }
    for ($i = 0; $i -lt $assets.Count; $i++) {
        $expected = "$($sceneToImage[$i]).jpg"
        if ($assets[$i].Groups['filename'].Value -cne $expected) { throw "Wrong image mapping at scene $($i + 1)." }
    }
    if (@($assets | ForEach-Object { $_.Groups['filename'].Value } | Sort-Object -Unique).Count -ne 20) {
        throw 'Expected 20 distinct assets across the 22 scenes.'
    }
}

# Validate the complete result before preserving and replacing the original.
Assert-UpdatedHandoff $updated
$backupPath = Join-Path $PSScriptRoot ('EditScript.before-image-assets.' + [Guid]::NewGuid().ToString('N') + '.txt')
[System.IO.File]::Copy($editPath, $backupPath, $false)
[System.IO.File]::WriteAllText($editPath, $updated, $utf8)
try {
    Assert-UpdatedHandoff ([System.IO.File]::ReadAllText($editPath, [System.Text.Encoding]::UTF8))
} catch {
    [System.IO.File]::Copy($backupPath, $editPath, $true)
    throw
}
Write-Output "Updated $editPath with 22 ASSET entries referencing 20 JPEGs. All narration passages preserved."
Write-Output "Original backup: $backupPath"
