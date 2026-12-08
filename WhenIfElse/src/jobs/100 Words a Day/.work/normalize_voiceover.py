"""Normalize this job's 22 scene copies without modifying any original audio.

Run only after all original scene WAVs are present. Existing outputs are reused
only when their source/output hashes, settings, and decoded frame counts match
the saved report. Any unverified existing output or length change stops the run.
"""
from __future__ import annotations

from datetime import datetime, timezone
import hashlib
import json
import math
from pathlib import Path
import re
import subprocess
import sys
import uuid
import wave


JOB = Path(__file__).resolve().parent.parent
SEGMENTS = JOB / "VoiceSegments"
NORMALIZED = SEGMENTS / "normalized"
REPORT = SEGMENTS / "normalization-report.json"
FFMPEG = Path(r"C:\Users\Administrator\AppData\Local\Programs\FFmpeg\bin\ffmpeg.exe")
SCENES = tuple(f"S{number:02d}" for number in range(1, 23))
SETTINGS = {
    "integrated_loudness_lufs": -18.0,
    "true_peak_dbtp": -2.0,
    "loudness_range_lu": 7.0,
    "sample_rate": 48000,
    "sample_width_bytes": 2,
    "channels": 1,
    "linear_when_possible": True,
    "frame_tolerance": 0,
}


def utc_now():
    return datetime.now(timezone.utc).isoformat()


def sha256(path):
    digest = hashlib.sha256()
    with path.open("rb") as source:
        for chunk in iter(lambda: source.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def inspect_wav(path):
    """Fully decode uncompressed PCM and reject truncated/mislabelled audio."""
    with wave.open(str(path), "rb") as audio:
        rate = audio.getframerate()
        width = audio.getsampwidth()
        channels = audio.getnchannels()
        frames = audio.getnframes()
        if (rate, width, channels, audio.getcomptype()) != (48000, 2, 1, "NONE"):
            raise ValueError(f"Unexpected PCM format: {path}")
        if frames <= 0:
            raise ValueError(f"Empty WAV: {path}")
        pcm_bytes = 0
        while True:
            block = audio.readframes(65536)
            if not block:
                break
            pcm_bytes += len(block)
        if pcm_bytes != frames * width * channels:
            raise ValueError(f"Truncated PCM WAV: {path}")
    return {
        "frames": frames,
        "duration_seconds": frames / rate,
        "sample_rate": rate,
        "sample_width_bytes": width,
        "channels": channels,
        "decoded_pcm_bytes": pcm_bytes,
        "file_bytes": path.stat().st_size,
    }


def write_report(report):
    temporary = REPORT.with_name(f".{REPORT.name}.{uuid.uuid4().hex}.pending")
    temporary.write_text(
        json.dumps(report, indent=2, ensure_ascii=False, allow_nan=False) + "\n",
        encoding="utf-8",
    )
    temporary.replace(REPORT)


def run_ffmpeg(arguments):
    result = subprocess.run(
        [str(FFMPEG), "-hide_banner", "-nostdin", "-nostats", *arguments],
        capture_output=True,
        text=True,
        encoding="utf-8",
        errors="replace",
        timeout=180,
    )
    if result.returncode:
        raise RuntimeError(f"FFmpeg failed ({result.returncode}): {result.stderr[-6000:]}")
    return result.stderr


def loudnorm_statistics(log):
    objects = re.findall(r'\{\s*"input_i".*?\}', log, flags=re.DOTALL)
    if not objects:
        raise ValueError("FFmpeg did not return loudnorm JSON statistics.")
    stats = json.loads(objects[-1])
    for key in ("input_i", "input_tp", "input_lra", "input_thresh", "target_offset"):
        if not math.isfinite(float(stats[key])):
            raise ValueError(f"Nonfinite loudness measure {key}: {stats[key]}")
    return stats


def preflight():
    """Check every input and existing output before performing any processing."""
    if not FFMPEG.is_file():
        raise FileNotFoundError(f"FFmpeg not found: {FFMPEG}")
    expected = {f"{scene}.wav" for scene in SCENES}
    present = {path.name for path in SEGMENTS.glob("S[0-9][0-9].wav")}
    if present != expected:
        raise ValueError(
            f"Require exactly 22 original scene WAVs. Missing: {sorted(expected - present)}; "
            f"unexpected: {sorted(present - expected)}"
        )
    inputs = {}
    for scene in SCENES:
        source = SEGMENTS / f"{scene}.wav"
        inputs[scene] = {"path": source, "audio": inspect_wav(source), "sha256": sha256(source)}

    prior = json.loads(REPORT.read_text(encoding="utf-8")) if REPORT.exists() else {}
    records = {row["scene"]: row for row in prior.get("scenes", [])}
    reusable = {}
    for scene in SCENES:
        output = NORMALIZED / f"{scene}.wav"
        if not output.exists():
            continue
        record = records.get(scene, {})
        if (
            prior.get("settings") != SETTINGS
            or record.get("status") != "validated"
            or record.get("source_sha256") != inputs[scene]["sha256"]
            or record.get("output_sha256") != sha256(output)
        ):
            raise FileExistsError(f"Preserving existing output without matching validation: {output}")
        actual = inspect_wav(output)
        if (
            actual != record.get("output_audio")
            or actual["frames"] != inputs[scene]["audio"]["frames"]
        ):
            raise ValueError(f"Existing output metadata/frame count differs: {output}")
        reusable[scene] = record
    return inputs, reusable


def main():
    report = {
        "schema_version": 1,
        "status": "preflight",
        "started_utc": utc_now(),
        "settings": SETTINGS,
        "ffmpeg": str(FFMPEG),
        "source_directory": str(SEGMENTS),
        "output_directory": str(NORMALIZED),
        "originals_modified": False,
        "scenes": [],
    }
    temporary_output = None
    try:
        inputs, reusable = preflight()
        NORMALIZED.mkdir(parents=True, exist_ok=True)
        version = subprocess.run(
            [str(FFMPEG), "-version"], capture_output=True, text=True,
            encoding="utf-8", errors="replace", timeout=20, check=True,
        )
        report["ffmpeg_version"] = version.stdout.splitlines()[0]
        report["scenes"] = [reusable[scene] for scene in SCENES if scene in reusable]
        report["status"] = "processing"
        write_report(report)

        for scene in SCENES:
            report["current_scene"] = scene
            if scene in reusable:
                write_report(report)
                print(json.dumps({"scene": scene, "status": "reused_validated"}), flush=True)
                continue
            source_info = inputs[scene]
            source = source_info["path"]
            output = NORMALIZED / f"{scene}.wav"
            first = loudnorm_statistics(run_ffmpeg([
                "-i", str(source), "-map", "0:a:0", "-af",
                "loudnorm=I=-18:TP=-2:LRA=7:print_format=json", "-f", "null", "NUL",
            ]))
            audio_filter = (
                "loudnorm=I=-18:TP=-2:LRA=7:"
                f"measured_I={first['input_i']}:measured_TP={first['input_tp']}:"
                f"measured_LRA={first['input_lra']}:measured_thresh={first['input_thresh']}:"
                f"offset={first['target_offset']}:linear=true:print_format=json"
            )
            temporary_output = NORMALIZED / f".{scene}.{uuid.uuid4().hex}.pending.wav"
            second = loudnorm_statistics(run_ffmpeg([
                "-n", "-i", str(source), "-map", "0:a:0", "-af", audio_filter,
                "-ar", "48000", "-ac", "1", "-c:a", "pcm_s16le",
                "-map_metadata", "-1", str(temporary_output),
            ]))
            output_audio = inspect_wav(temporary_output)
            if output_audio["frames"] != source_info["audio"]["frames"]:
                report["frame_mismatch"] = {
                    "scene": scene,
                    "source_frames": source_info["audio"]["frames"],
                    "output_frames": output_audio["frames"],
                    "pending_output": str(temporary_output),
                }
                raise ValueError(f"{scene}: normalization changed frame count; no trimming performed.")
            if sha256(source) != source_info["sha256"]:
                raise ValueError(f"Original audio changed during processing: {source}")
            if output.exists():
                raise FileExistsError(f"Preserving output created during this run: {output}")
            output_hash = sha256(temporary_output)
            temporary_output.rename(output)
            temporary_output = None
            record = {
                "scene": scene,
                "status": "validated",
                "source": str(source.relative_to(JOB)),
                "output": str(output.relative_to(JOB)),
                "source_sha256": source_info["sha256"],
                "output_sha256": output_hash,
                "source_audio": source_info["audio"],
                "output_audio": output_audio,
                "first_pass": first,
                "second_pass": second,
                "requested_loudness_gain_db": round(-18.0 - float(first["input_i"]), 3),
                "measured_loudness_gain_db": round(float(second["output_i"]) - float(first["input_i"]), 3),
                "gain_note": "Dynamic normalization/peak limiting may use time-varying gain; these are integrated loudness differences.",
            }
            report["scenes"].append(record)
            report["scenes"].sort(key=lambda row: row["scene"])
            write_report(report)
            print(json.dumps({"scene": scene, "status": "validated", "frames": output_audio["frames"]}), flush=True)

        # Recheck every original and output after all processing has completed.
        for record in report["scenes"]:
            scene = record["scene"]
            source = SEGMENTS / f"{scene}.wav"
            output = NORMALIZED / f"{scene}.wav"
            if sha256(source) != record["source_sha256"]:
                raise ValueError(f"Original changed before final validation: {source}")
            if sha256(output) != record["output_sha256"]:
                raise ValueError(f"Normalized output changed before final validation: {output}")
            if inspect_wav(output)["frames"] != inputs[scene]["audio"]["frames"]:
                raise ValueError(f"Final frame-count validation failed: {output}")
        report["status"] = "completed"
        report["completed_utc"] = utc_now()
        report.pop("current_scene", None)
        write_report(report)
        print(json.dumps({"status": "completed", "scenes": len(SCENES), "report": str(REPORT)}), flush=True)
        return 0
    except Exception as error:
        report["status"] = "failed"
        report["failed_utc"] = utc_now()
        report["error"] = f"{type(error).__name__}: {error}"
        if temporary_output is not None and temporary_output.exists():
            report["pending_output_preserved"] = str(temporary_output)
        # Avoid replacing an existing validation report when preflight fails.
        failure_report = REPORT if not REPORT.exists() or report["scenes"] else (
            SEGMENTS / f"normalization-failed-{uuid.uuid4().hex}.json"
        )
        if failure_report == REPORT:
            write_report(report)
        else:
            failure_report.write_text(json.dumps(report, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        print(json.dumps({"status": "failed", "error": report["error"], "report": str(failure_report)}), file=sys.stderr, flush=True)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
