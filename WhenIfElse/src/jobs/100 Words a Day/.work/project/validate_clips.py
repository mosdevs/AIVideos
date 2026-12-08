"""Independent media validator. Reads inputs; creates uniquely named review outputs.

Usage: python validate_clips.py FILE START_FRAME END_FRAME [--report FILE]
Use --final for the stitched full film. Range is half-open, at constant 30 fps.
No source file or prior validation result is overwritten or deleted.
"""
from __future__ import annotations

import argparse
import datetime as dt
import hashlib
import json
import math
from pathlib import Path
import re
import subprocess
import sys
import uuid
from fractions import Fraction

import numpy as np

HERE = Path(__file__).resolve().parent
JOB = HERE.parents[1]
FFMPEG = Path('C:/Users/Administrator/AppData/Local/Programs/FFmpeg/bin/ffmpeg.exe')
FFPROBE = FFMPEG.with_name('ffprobe.exe')
FPS = 30
RATE = 16000


def run(args, timeout=600):
    p = subprocess.run([str(x) for x in args], capture_output=True, timeout=timeout)
    if p.returncode:
        raise RuntimeError(f'Command failed ({p.returncode}): {p.stderr.decode("utf-8", "replace")[-12000:]}')
    return p


def sha256(path):
    h = hashlib.sha256()
    with path.open('rb') as f:
        for block in iter(lambda: f.read(1024 * 1024), b''):
            h.update(block)
    return h.hexdigest()


def pcm(path, start=None, duration=None):
    args = [FFMPEG, '-v', 'error', '-i', path]
    if start is not None:
        args += ['-ss', f'{start:.9f}']
    if duration is not None:
        args += ['-t', f'{duration:.9f}']
    args += ['-map', '0:a:0', '-ac', '1', '-ar', str(RATE), '-f', 'f32le', 'pipe:1']
    return np.frombuffer(run(args).stdout, dtype='<f4').astype(np.float64)


def correlation(reference, actual, start, count):
    """Find a sample offset locally; offset is actual minus expected in decoded PCM."""
    margin = RATE // 4
    a = max(0, start - margin)
    b = min(len(actual), start + count + margin)
    ref = reference[start:start + count].copy()
    ref -= ref.mean()
    signal = actual[a:b]
    if len(ref) < count or len(signal) < count:
        return None
    n = 1 << (len(signal) + count - 2).bit_length()
    cross = np.fft.irfft(np.fft.rfft(signal, n) * np.fft.rfft(ref[::-1], n), n)
    dots = cross[count - 1:len(signal)]
    prefix = np.concatenate(([0.0], np.cumsum(signal)))
    prefix_sq = np.concatenate(([0.0], np.cumsum(signal * signal)))
    energy = (prefix_sq[count:] - prefix_sq[:-count]) - (prefix[count:] - prefix[:-count]) ** 2 / count
    denom = np.sqrt(np.maximum(energy, 1e-20) * np.dot(ref, ref))
    scores = dots / denom
    peak = int(np.argmax(scores))
    return {'correlation': float(scores[peak]), 'offset_samples': a + peak - start,
            'offset_seconds': (a + peak - start) / RATE,
            'reference_local_seconds': start / RATE, 'window_seconds': count / RATE,
            'reference_rms': float(np.sqrt(np.mean(ref * ref)))}


def audio_check(path, start, end):
    reference = pcm(JOB / 'Voice.wav', start, end - start)
    actual = pcm(path)
    # Read the frozen project audio events. Exclude every SFX event plus 3 seconds
    # on either side; do not mistake an approved effect for changed narration.
    root = (HERE / 'index.html').read_text(encoding='utf-8')
    effects = []
    for tag in re.findall(r'<audio\b[^>]*>', root):
        attrs = dict(re.findall(r'([\w-]+)="([^"]*)"', tag))
        if attrs.get('id', '').startswith('sfx-'):
            t = float(attrs['data-start'])
            effects.append((t - 3, t + float(attrs['data-duration']) + 3))
    windows = []
    size = 2 * RATE
    for s in range(RATE // 2, len(reference) - size - RATE // 2, RATE):
        ga, gb = start + s / RATE, start + (s + size) / RATE
        if any(ga < b and gb > a for a, b in effects):
            continue
        rms = float(np.sqrt(np.mean(reference[s:s + size] ** 2)))
        if rms > .006:
            windows.append((s, rms))
    # Spread samples across the assigned range, with at least three per short clip.
    selected = []
    if windows:
        for idx in np.linspace(0, len(windows) - 1, min(8, len(windows)), dtype=int):
            s, rms = windows[int(idx)]
            if s not in selected:
                selected.append(s)
    comparisons = [correlation(reference, actual, s, size) for s in selected]
    comparisons = [x for x in comparisons if x is not None]
    good = len(comparisons) >= 3 and all(x['correlation'] >= .95 and abs(x['offset_seconds']) <= .005 for x in comparisons)
    expected_samples = min(len(reference), round((end - start) * RATE))
    # AAC may decode a final padded frame; the encoder's duration is checked too.
    coverage = len(actual) >= expected_samples - RATE * .03 and len(actual) <= round((end - start) * RATE) + 2048
    return {'pass': bool(good and coverage), 'method': 'Decoded mono 16k PCM normalized cross-correlation against unchanged Voice.wav at assigned master offset; local offset search +/-250ms; SFX ranges excluded +/-3s.',
            'expected_source_start_seconds': start, 'source_end_seconds': min(end, 412.34054166666664),
            'decoded_audio_samples_16k': len(actual), 'reference_samples_16k': len(reference),
            'coverage_pass': bool(coverage), 'excluded_global_sfx_ranges': effects, 'comparisons': comparisons,
            'limits': 'Samples 2-second speech windows outside SFX. Does not independently transcribe or verify the sound effect mix.'}


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument('file', type=Path)
    ap.add_argument('start_frame', type=int)
    ap.add_argument('end_frame', type=int)
    ap.add_argument('--report', type=Path)
    ap.add_argument('--final', action='store_true')
    args = ap.parse_args()
    file = args.file.resolve()
    start, end = args.start_frame, args.end_frame
    if start < 0 or end <= start:
        ap.error('Require a positive half-open frame range.')
    # Outputs are always isolated under this job. A report may be any new file in job.
    if not file.is_relative_to(JOB.resolve()):
        ap.error('Media must reside inside selected job.')
    token = dt.datetime.now(dt.timezone.utc).strftime('%Y%m%dT%H%M%S') + '-' + uuid.uuid4().hex[:8]
    review = HERE / 'validation' / f'{file.stem}-{token}'
    review.mkdir(parents=True, exist_ok=False)
    report_file = args.report.resolve() if args.report else review / 'validation.json'
    if not report_file.is_relative_to(JOB.resolve()) or report_file.exists():
        ap.error('Report must be a new file within the selected job; existing files are preserved.')
    result = {'file': str(file), 'start_frame': start, 'end_frame': end, 'expected_frames': end - start,
              'expected_duration_seconds': (end - start) / FPS, 'fps': FPS, 'status': 'failed',
              'created_utc': dt.datetime.now(dt.timezone.utc).isoformat(), 'review_directory': str(review),
              'checks': {}, 'errors': []}
    try:
        if not file.is_file() or file.stat().st_size <= 0:
            raise ValueError('Media missing or empty.')
        result['bytes'] = file.stat().st_size
        result['sha256'] = sha256(file)
        probe = json.loads(run([FFPROBE, '-v', 'error', '-count_frames', '-show_streams', '-show_format', '-of', 'json', file]).stdout)
        result['probe'] = probe
        vs = next(s for s in probe['streams'] if s['codec_type'] == 'video')
        aus = [s for s in probe['streams'] if s['codec_type'] == 'audio']
        result['checks']['dimensions'] = vs.get('width') == 1920 and vs.get('height') == 1080
        result['checks']['codec'] = vs.get('codec_name') == 'h264' and vs.get('pix_fmt') == 'yuv420p'
        result['checks']['frame_count'] = int(vs['nb_read_frames']) == end - start
        result['checks']['nominal_fps'] = Fraction(vs['r_frame_rate']) == 30 and Fraction(vs['avg_frame_rate']) == 30
        result['checks']['video_duration'] = abs(float(vs['duration']) - (end - start) / 30) <= 1e-5
        result['checks']['audio_stream'] = len(aus) == 1 and aus[0].get('codec_name') == 'aac'
        if aus:
            audio_duration = float(aus[0].get('duration', 0))
            result['audio_duration_seconds'] = audio_duration
            # Last video frame may outlast narration by under 1/30 sec; AAC container may pad slightly.
            result['checks']['audio_container_duration'] = abs(audio_duration - (end - start) / 30) <= .08
            result['checks']['audio_start_time'] = abs(float(aus[0].get('start_time', 0))) <= .03
        frames = json.loads(run([FFPROBE, '-v', 'error', '-select_streams', 'v:0', '-show_frames', '-show_entries', 'frame=best_effort_timestamp_time,duration_time', '-of', 'json', file]).stdout)['frames']
        pts = np.array([float(f['best_effort_timestamp_time']) for f in frames])
        result['checks']['constant_frame_timestamps'] = len(pts) == end - start and abs(float(pts[0])) <= 1e-5 and bool(np.all(np.abs(np.diff(pts) - 1 / 30) < 1e-5))
        result['timestamp_step_min'] = float(np.diff(pts).min()) if len(pts) > 1 else None
        result['timestamp_step_max'] = float(np.diff(pts).max()) if len(pts) > 1 else None
        decode = run([FFMPEG, '-v', 'error', '-xerror', '-i', file, '-map', '0:v:0', '-map', '0:a:0', '-f', 'null', '-'])
        (review / 'decode-stderr.log').write_bytes(decode.stderr)
        result['checks']['full_decode'] = not decode.stderr.strip()
        story = json.loads((HERE / 'storyboard.json').read_text(encoding='utf-8'))
        sample_frames = {0, (end - start) // 2, end - start - 1}
        for shot in story:
            f = round(shot['start'] * FPS)
            for boundary in [f - 1, f]:
                if start <= boundary < end:
                    sample_frames.add(boundary - start)
        sample_frames = sorted(sample_frames)
        expression = '+'.join(f'eq(n,{f})' for f in sample_frames)
        run([FFMPEG, '-v', 'error', '-n', '-i', file, '-map', '0:v:0', '-vf', f'select={expression.replace(",", chr(92) + ",")},scale=480:270', '-fps_mode', 'vfr', '-q:v', '3', review / 'frame-%03d.jpg'])
        result['decoded_frame_thumbnails'] = [dict(file=str(review / f'frame-{i + 1:03}.jpg'), local_frame=f, global_frame=start + f, global_seconds=(start + f) / 30) for i, f in enumerate(sample_frames)]
        result['checks']['decoded_frame_thumbnails'] = all(Path(x['file']).is_file() for x in result['decoded_frame_thumbnails'])
        result['audio_correspondence'] = audio_check(file, start / 30, end / 30)
        result['checks']['narration_correspondence'] = result['audio_correspondence']['pass']
        result['source_voice_sha256'] = sha256(JOB / 'Voice.wav')
        result['checks']['source_voice_unchanged'] = result['source_voice_sha256'] == '3d54be71bd9b633063d6cc9f1d6d66d7a8bc4c8248da39411474f70ddd2e107c'
        timing = json.loads((HERE / 'timing' / 'cue-timings.json').read_text(encoding='utf-8'))
        total_frames = timing['total_frames']
        result['checks']['frame_partition'] = start == 0 and end == total_frames if args.final else start % 900 == 0 and end == min(start + 900, total_frames)
        result['checks']['range_within_master'] = 0 <= start < end <= total_frames
        result['errors'] += [f'Failed check: {k}' for k, v in result['checks'].items() if not v]
        if not result['errors']:
            result['status'] = 'validated'
    except Exception as exc:
        result['errors'].append(f'{type(exc).__name__}: {exc}')
    report_file.parent.mkdir(parents=True, exist_ok=True)
    with report_file.open('x', encoding='utf-8') as f:
        json.dump(result, f, indent=2)
    print(json.dumps({'status': result['status'], 'report': str(report_file), 'errors': result['errors'], 'checks': result['checks']}))
    return 0 if result['status'] == 'validated' else 1


if __name__ == '__main__':
    sys.exit(main())
