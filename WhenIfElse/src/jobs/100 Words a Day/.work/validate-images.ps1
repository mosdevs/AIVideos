# Decode and validate the final Flow JPEGs, then create review-only contact sheets.
# Source image files are opened for reading and are never rewritten.
[CmdletBinding()]
param()

Set-StrictMode -Version Latest
$ErrorActionPreference = 'Stop'

$jobDirectory = [System.IO.Path]::GetFullPath((Join-Path $PSScriptRoot '..'))
if ((Split-Path $jobDirectory -Leaf) -cne '100 Words a Day') {
    throw 'This script must stay inside the selected 100 Words a Day job.'
}
$picturesDirectory = Join-Path $jobDirectory 'assets\pics'
$manifestPath = Join-Path $PSScriptRoot 'image-manifest.json'
$utf8 = [System.Text.UTF8Encoding]::new($false)
Add-Type -AssemblyName System.Drawing

$imageAssignments = @(
    @{ Number = 1; Scenes = @('S01'); Label = 'Three remaining' }
    @{ Number = 2; Scenes = @('S02'); Label = 'One moving day - house' }
    @{ Number = 3; Scenes = @('S03'); Label = 'One moving day - written exchange' }
    @{ Number = 4; Scenes = @('S04'); Label = 'Twelve at breakfast - box and cup' }
    @{ Number = 5; Scenes = @('S05'); Label = 'Twelve at breakfast - ledger' }
    @{ Number = 6; Scenes = @('S06'); Label = 'Eight on the tram - route question' }
    @{ Number = 7; Scenes = @('S07'); Label = 'Eight on the tram - key photograph' }
    @{ Number = 8; Scenes = @('S08'); Label = 'Thirty-one at the workshop - farewell' }
    @{ Number = 9; Scenes = @('S09'); Label = 'Thirty-one at the workshop - storage plan' }
    @{ Number = 10; Scenes = @('S10'); Label = 'Twenty-six at the house - chair and plan' }
    @{ Number = 11; Scenes = @('S11'); Label = 'Twenty-six at the house - written reply' }
    @{ Number = 12; Scenes = @('S12'); Label = 'Twenty for the movers - table at doorway' }
    @{ Number = 13; Scenes = @('S13'); Label = 'Twenty for the movers - chair stays' }
    @{ Number = 14; Scenes = @('S14', 'S16'); Label = 'Written invitation / spare-key reply' }
    @{ Number = 15; Scenes = @('S15'); Label = 'What could wait - calm flat and clock' }
    @{ Number = 16; Scenes = @('S17', 'S18'); Label = 'Waiting recorder / last three words' }
    @{ Number = 17; Scenes = @('S19'); Label = 'The last three - unpacking cups' }
    @{ Number = 18; Scenes = @('S20'); Label = 'The answer at the door - cushion' }
    @{ Number = 19; Scenes = @('S21'); Label = 'The answer at the door - tea together' }
    @{ Number = 20; Scenes = @('S22'); Label = 'The record of choices - closing ledger' }
)

$records = [System.Collections.Generic.List[object]]::new()
$validationErrors = [System.Collections.Generic.List[string]]::new()
foreach ($assignment in $imageAssignments) {
    $filename = "$($assignment.Number).jpg"
    $imagePath = Join-Path $picturesDirectory $filename
    if (-not (Test-Path -LiteralPath $imagePath -PathType Leaf)) {
        $validationErrors.Add("Missing image: $filename")
        continue
    }
    $decoded = $null
    try {
        $bytes = [System.IO.File]::ReadAllBytes($imagePath)
        if ($bytes.Length -lt 4 -or $bytes[0] -ne 0xFF -or $bytes[1] -ne 0xD8 -or $bytes[2] -ne 0xFF) {
            throw 'Invalid JPEG signature.'
        }
        $decoded = [System.Drawing.Image]::FromFile($imagePath)
        if ($decoded.RawFormat.Guid -ne [System.Drawing.Imaging.ImageFormat]::Jpeg.Guid) {
            throw 'Decoded image format is not JPEG.'
        }
        # Rendering the full source into a scratch bitmap forces pixel decoding,
        # rather than relying only on a successfully parsed image header.
        $decodeBitmap = $null
        $decodeGraphics = $null
        try {
            $decodeBitmap = [System.Drawing.Bitmap]::new($decoded.Width, $decoded.Height, [System.Drawing.Imaging.PixelFormat]::Format24bppRgb)
            $decodeGraphics = [System.Drawing.Graphics]::FromImage($decodeBitmap)
            $decodeGraphics.DrawImageUnscaled($decoded, 0, 0)
            $null = $decodeBitmap.GetPixel($decodeBitmap.Width - 1, $decodeBitmap.Height - 1)
        } finally {
            if ($null -ne $decodeGraphics) { $decodeGraphics.Dispose() }
            if ($null -ne $decodeBitmap) { $decodeBitmap.Dispose() }
        }
        $ratio = [double]$decoded.Width / [double]$decoded.Height
        if ($decoded.Width -lt 2000 -or $decoded.Height -lt 1100) {
            throw "Image is below the upscale threshold: $($decoded.Width)x$($decoded.Height)."
        }
        if ($ratio -lt 1.70 -or $ratio -gt 1.86) {
            throw "Image is not approximately 16:9: $($decoded.Width)x$($decoded.Height)."
        }
        $records.Add([PSCustomObject]@{
            filename = $filename
            relative_path = "assets/pics/$filename"
            scenes = @($assignment.Scenes)
            scene_label = $assignment.Label
            format = 'JPEG'
            width = $decoded.Width
            height = $decoded.Height
            aspect_ratio = [math]::Round($ratio, 6)
            size_bytes = $bytes.Length
            sha256 = (Get-FileHash -LiteralPath $imagePath -Algorithm SHA256).Hash.ToLowerInvariant()
            validation = 'passed'
        })
    } catch {
        $validationErrors.Add("${filename}: $($_.Exception.Message)")
    } finally {
        if ($null -ne $decoded) { $decoded.Dispose() }
    }
}
if ($validationErrors.Count -gt 0) {
    throw ('Image validation failed; no contact sheets or passing manifest written.' + [Environment]::NewLine + ($validationErrors -join [Environment]::NewLine))
}
if ($records.Count -ne 20) { throw "Expected 20 validated images, found $($records.Count)." }

function New-ReviewContactSheet {
    param([object[]]$ImageRecords, [string]$OutputPath)
    if ($ImageRecords.Count -ne 10) { throw 'Each contact sheet must contain exactly 10 images.' }
    $cellWidth = 660
    $cellHeight = 410
    $thumbnailWidth = 640
    $thumbnailHeight = 360
    $sheet = $null
    $graphics = $null
    $font = $null
    $brush = $null
    $format = $null
    try {
        $sheet = [System.Drawing.Bitmap]::new(2 * $cellWidth, 5 * $cellHeight, [System.Drawing.Imaging.PixelFormat]::Format24bppRgb)
        $graphics = [System.Drawing.Graphics]::FromImage($sheet)
        $graphics.Clear([System.Drawing.Color]::FromArgb(24, 24, 27))
        $graphics.InterpolationMode = [System.Drawing.Drawing2D.InterpolationMode]::HighQualityBicubic
        $graphics.PixelOffsetMode = [System.Drawing.Drawing2D.PixelOffsetMode]::HighQuality
        $graphics.CompositingQuality = [System.Drawing.Drawing2D.CompositingQuality]::HighQuality
        $graphics.TextRenderingHint = [System.Drawing.Text.TextRenderingHint]::AntiAliasGridFit
        $font = [System.Drawing.Font]::new('Segoe UI', 13, [System.Drawing.FontStyle]::Regular, [System.Drawing.GraphicsUnit]::Pixel)
        $brush = [System.Drawing.SolidBrush]::new([System.Drawing.Color]::White)
        $format = [System.Drawing.StringFormat]::new()
        $format.Trimming = [System.Drawing.StringTrimming]::EllipsisCharacter
        $format.FormatFlags = [System.Drawing.StringFormatFlags]::NoWrap
        for ($index = 0; $index -lt $ImageRecords.Count; $index++) {
            $record = $ImageRecords[$index]
            $column = $index % 2
            $row = [int][math]::Floor($index / 2)
            $cellX = $column * $cellWidth
            $cellY = $row * $cellHeight
            $source = $null
            try {
                $source = [System.Drawing.Image]::FromFile((Join-Path $picturesDirectory $record.filename))
                $scale = [math]::Min($thumbnailWidth / [double]$source.Width, $thumbnailHeight / [double]$source.Height)
                $drawWidth = [int][math]::Round($source.Width * $scale)
                $drawHeight = [int][math]::Round($source.Height * $scale)
                $drawX = $cellX + 10 + [int][math]::Floor(($thumbnailWidth - $drawWidth) / 2)
                $drawY = $cellY + 10 + [int][math]::Floor(($thumbnailHeight - $drawHeight) / 2)
                $destination = [System.Drawing.Rectangle]::new($drawX, $drawY, $drawWidth, $drawHeight)
                $graphics.DrawImage($source, $destination, 0, 0, $source.Width, $source.Height, [System.Drawing.GraphicsUnit]::Pixel)
                $label = "$($record.filename) | $($record.scenes -join ', ') | $($record.scene_label)"
                $labelRectangle = [System.Drawing.RectangleF]::new($cellX + 10, $cellY + 377, $thumbnailWidth, 25)
                $graphics.DrawString($label, $font, $brush, $labelRectangle, $format)
            } finally {
                if ($null -ne $source) { $source.Dispose() }
            }
        }
        $sheet.Save($OutputPath, [System.Drawing.Imaging.ImageFormat]::Jpeg)
    } finally {
        if ($null -ne $format) { $format.Dispose() }
        if ($null -ne $brush) { $brush.Dispose() }
        if ($null -ne $font) { $font.Dispose() }
        if ($null -ne $graphics) { $graphics.Dispose() }
        if ($null -ne $sheet) { $sheet.Dispose() }
    }
}

$sheetOne = Join-Path $PSScriptRoot 'contact-sheet-1-10.jpg'
$sheetTwo = Join-Path $PSScriptRoot 'contact-sheet-11-20.jpg'
New-ReviewContactSheet -ImageRecords @($records | Select-Object -First 10) -OutputPath $sheetOne
New-ReviewContactSheet -ImageRecords @($records | Select-Object -Skip 10 -First 10) -OutputPath $sheetTwo

# Confirm creating the thumbnails left every source byte unchanged.
foreach ($record in $records) {
    $currentHash = (Get-FileHash -LiteralPath (Join-Path $picturesDirectory $record.filename) -Algorithm SHA256).Hash.ToLowerInvariant()
    if ($currentHash -cne $record.sha256) { throw "Source changed during validation: $($record.filename)" }
}

$manifest = [PSCustomObject]@{
    project = '100 Words a Day'
    flow_project_url = 'https://flow.google.com/project/f9ca6bcf-111c-4235-95c5-469088b473a6'
    validated_at_utc = [DateTime]::UtcNow.ToString('o')
    requested_download_quality = 'upscaled'
    checks = [PSCustomObject]@{
        jpeg_signature = 'passed'
        jpeg_decode = 'passed'
        minimum_width = 2000
        minimum_height = 1100
        allowed_aspect_ratio = @(1.70, 1.86)
        source_hashes_unchanged = $true
        image_count = $records.Count
    }
    contact_sheets = @('.work/contact-sheet-1-10.jpg', '.work/contact-sheet-11-20.jpg')
    images = @($records.ToArray())
}
[System.IO.File]::WriteAllText($manifestPath, ($manifest | ConvertTo-Json -Depth 8), $utf8)
Write-Output "Validated 20 JPEGs; source hashes unchanged. Manifest: $manifestPath"
Write-Output "Contact sheets: $sheetOne ; $sheetTwo"
