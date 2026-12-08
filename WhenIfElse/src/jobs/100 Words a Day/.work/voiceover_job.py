"""Prepare verbatim scene narration and preserve the TTS MCP's temporary WAVs."""
import hashlib
import json
from pathlib import Path
import re
import shutil
import sys
import time
import wave

JOB = Path(__file__).resolve().parent.parent
OUT = JOB / "VoiceSegments"
RAW = OUT / "mcp-output"


def wav_info(path):
    with wave.open(str(path), "rb") as wav:
        frames = wav.getnframes()
        params = wav.getparams()
        data = wav.readframes(frames)
        if len(data) != frames * params.nchannels * params.sampwidth or not frames:
            raise ValueError(f"Incomplete or empty WAV: {path}")
    return {"frames": frames, "sample_rate": params.framerate,
            "channels": params.nchannels, "sample_width_bytes": params.sampwidth,
            "duration_seconds": frames / params.framerate}


def prepare():
    source = JOB / "EditScript.txt"
    text = source.read_text(encoding="utf-8-sig")
    matches = re.findall(r"(?ms)^(S\d{2})[^\n]*\n(?:(?!^S\d{2}).)*?^NARRATION:[ \t]*(.*?)\nIMAGE:", text)
    assert [m[0] for m in matches] == [f"S{i:02d}" for i in range(1, 23)]
    assert len(re.findall(r"(?m)^NARRATION:", text)) == len(matches)
    assert not (JOB / "Voice.wav").exists(), "Existing Voice.wav must be preserved."
    OUT.mkdir(exist_ok=False)
    RAW.mkdir()
    scenes = []
    for scene, narration in matches:
        narration = narration.strip()
        assert len(narration) <= 1300
        (OUT / f"{scene}.txt").write_text(narration + "\n", encoding="utf-8")
        scenes.append({"scene": scene, "narration": narration,
                       "characters": len(narration), "wav": f"{scene}.wav"})
    (OUT / "Narration.tts").write_text("\n\n---\n\n".join(s["narration"] for s in scenes) + "\n", encoding="utf-8")
    (OUT / "voice-config.yaml").write_text('''generator:
  model: gemini-3.1-flash-tts-preview
partitioning:
  max_chars_per_partition: 1300
  respect_existing_delimiters: true
voices:
  language_code: en-US
  default_voice: Charon
  scene: A single male narrator recording an intimate fictional documentary in a quiet studio.
  context: >-
    One consistent male narrator throughout. Warm, restrained documentary storytelling,
    observant and quietly curious, with natural measured pacing and General American English.
    Read every word of the transcript exactly, including the quoted dialogue in the same narrator voice.
    Treat Nina as NEE-nuh. Give questions and the invitation gentle emotional weight.
    Speak only the transcript. No introductions, commentary, music, or sound effects.
  speakers:
    "Speaker 1":
      voice_name: Charon
      profile: A warm, mature male documentary narrator with an informative, grounded voice.
      directors_note: >-
        General American English. Natural conversational pace, approximately 145 words per minute.
        Clear diction, gentle emotion, subtle pauses at sentence boundaries.
        Keep the same pitch, accent, volume, and pace across the recording.
audio:
  format: wav
  sample_rate: 48000
  sample_width_bytes: 2
  channels: 1
  inter_partition_pause_ms: 300
''', encoding="utf-8")
    manifest = {"source": source.name,
                "source_sha256": hashlib.sha256(source.read_bytes()).hexdigest(),
                "voice": "Charon", "provider": "Google AI Studio via Google TTS MCP",
                "model": "gemini-3.1-flash-tts-preview", "language": "en-US",
                "inter_scene_pause_ms": 300, "scenes": scenes}
    (OUT / "manifest.json").write_text(json.dumps(manifest, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(json.dumps({"scenes": len(scenes), "characters": sum(s["characters"] for s in scenes),
                      "largest_scene": max(s["characters"] for s in scenes), "output": str(OUT)}), flush=True)


def capture():
    deadline = time.monotonic() + 3600
    captured = set()
    while time.monotonic() < deadline and not (OUT / "STOP_CAPTURE").exists():
        for index in range(1, 23):
            scene = f"S{index:02d}"
            if scene in captured:
                continue
            source = RAW / f"Narration_part{index:02d}.wav"
            if source.is_file():
                try:
                    info = wav_info(source)
                    destination = OUT / f"{scene}.wav"
                    shutil.copyfile(source, destination)
                    assert wav_info(destination) == info
                except (OSError, EOFError, ValueError, wave.Error, AssertionError):
                    continue
                captured.add(scene)
                print(json.dumps({"captured": scene, **info}), flush=True)
        for name in ("progress.json", "generation.log"):
            source = RAW / name
            try:
                if source.is_file():
                    shutil.copyfile(source, OUT / ("mcp-" + name))
            except OSError:
                pass
        if len(captured) == 22:
            print("All 22 scene WAVs preserved.", flush=True)
            return
        time.sleep(0.025)
    print(f"Capture stopped; preserved {len(captured)}/22 scene WAVs.", flush=True)


if __name__ == "__main__":
    {"prepare": prepare, "capture": capture}[sys.argv[1]]()
