"""Validate every scene WAV, concatenate in scene order, and record measured timings."""
import csv
import hashlib
import io
import json
from pathlib import Path
import wave

import numpy as np

JOB = Path(__file__).resolve().parent.parent
OUT = JOB / "VoiceSegments"


def sha256(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main():
    manifest = json.loads((OUT / "manifest.json").read_text(encoding="utf-8"))
    assert sha256(JOB / "EditScript.txt") == manifest["source_sha256"], "Source script changed."
    normalization = json.loads((OUT / "normalization-report.json").read_text(encoding="utf-8"))
    assert normalization["status"] == "completed" and len(normalization["scenes"]) == 22
    normalized_scenes = {s["scene"]: s for s in normalization["scenes"]}
    content_hashes = {}
    for name in ("content-check-S01-S12.json", "content-check-S13-S22.json"):
        check = json.loads((OUT / name).read_text(encoding="utf-8"))
        content_hashes.update(check["scene_sha256"])
    final = JOB / "Voice.wav"
    assert not final.exists(), "Preserve existing final."
    pause_frames = 14400
    pause = bytes(pause_frames * 2)
    cursor = 0
    chunks = []
    warnings = []
    for index, scene in enumerate(manifest["scenes"]):
        source_path = OUT / scene["wav"]
        path = OUT / "normalized" / scene["wav"]
        assert sha256(source_path) == content_hashes[scene["scene"]]
        assert sha256(source_path) == normalized_scenes[scene["scene"]]["source_sha256"]
        assert sha256(path) == normalized_scenes[scene["scene"]]["output_sha256"]
        with wave.open(str(path), "rb") as wav:
            assert (wav.getframerate(), wav.getsampwidth(), wav.getnchannels(), wav.getcomptype()) == (48000, 2, 1, "NONE")
            frames = wav.getnframes()
            pcm = wav.readframes(frames)
        assert len(pcm) == frames * 2 and frames > 48000
        samples = np.frombuffer(pcm, dtype="<i2").astype(np.float64)
        rms = float(np.sqrt(np.mean(samples ** 2)))
        assert rms > 30, f"Silent or nearly silent {scene['scene']}"
        peak = float(np.max(np.abs(samples)))
        speech = np.flatnonzero(np.abs(samples) > 104)
        lead = float(speech[0] / 48000) if speech.size else frames / 48000
        trail = float((frames - 1 - speech[-1]) / 48000) if speech.size else frames / 48000
        clipped = int(np.count_nonzero(np.abs(samples) >= 32767))
        if clipped:
            warnings.append(f"{scene['scene']}: {clipped} samples at full scale")
        if trail > 2 or lead > 2:
            warnings.append(f"{scene['scene']}: edge silence {lead:.2f}s / {trail:.2f}s")
        scene.update({"source_sha256": sha256(source_path), "normalized_wav": "normalized/" + scene["wav"],
                      "sha256": sha256(path), "frames": frames,
                      "start_seconds": cursor / 48000, "end_seconds": (cursor + frames) / 48000,
                      "duration_seconds": frames / 48000,
                      "rms_dbfs": round(20 * np.log10(rms / 32768), 2),
                      "peak_dbfs": round(20 * np.log10(peak / 32768), 2),
                      "full_scale_samples": clipped,
                      "leading_silence_seconds": round(lead, 3),
                      "trailing_silence_seconds": round(trail, 3)})
        chunks.append(pcm)
        cursor += frames
        if index + 1 < len(manifest["scenes"]):
            chunks.append(pause)
            cursor += pause_frames
    combined = b"".join(chunks)
    temp = OUT / "Voice.pending.wav"
    with wave.open(str(temp), "wb") as wav:
        wav.setnchannels(1)
        wav.setsampwidth(2)
        wav.setframerate(48000)
        wav.writeframes(combined)
    with wave.open(str(temp), "rb") as wav:
        assert wav.getnframes() == cursor
        assert wav.readframes(cursor) == combined
    # Every normalized segment, including its first/last samples, survives the join unchanged.
    temp.replace(final)
    manifest.update({"api_version": "v1beta", "final_file": "../Voice.wav",
                     "sample_rate": 48000, "sample_width_bytes": 2, "channels": 1,
                     "duration_seconds": cursor / 48000, "frames": cursor,
                     "final_sha256": sha256(final), "technical_warnings": warnings,
                     "loudness_normalization": {"integrated_lufs": -18, "true_peak_dbfs": -2, "lra": 7,
                                                "report": "normalization-report.json"},
                     "content_checks": ["content-check-S01-S12.json", "content-check-S13-S22.json"],
                     "content_check_review": "S01-S12 transcription differs only in orthographic rendering of altogether as all together; S13-S22 matches all normalized words. No missing or added spoken content identified.",
                     "validation": "All 22 PCM WAVs fully decoded; narration source verified verbatim; independent audio-only transcription checked against source. Scene loudness balanced with EBU R128; originals retained. Final PCM equals ordered normalized scene samples plus 300ms gaps. No human listening review performed."})
    (OUT / "manifest.json").write_text(json.dumps(manifest, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    with (OUT / "scene-timings.csv").open("w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        writer.writerow(["scene", "start_seconds", "end_seconds", "duration_seconds", "file", "narration"])
        for scene in manifest["scenes"]:
            writer.writerow([scene["scene"], f"{scene['start_seconds']:.6f}", f"{scene['end_seconds']:.6f}", f"{scene['duration_seconds']:.6f}", scene["normalized_wav"], scene["narration"]])
    print(json.dumps({"file": str(final), "duration_seconds": cursor / 48000,
                      "size_bytes": final.stat().st_size, "scenes": len(manifest["scenes"]),
                      "warnings": warnings}), flush=True)


if __name__ == "__main__":
    main()
