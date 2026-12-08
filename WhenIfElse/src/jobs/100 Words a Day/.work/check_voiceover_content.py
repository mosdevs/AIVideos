"""Independently transcribe generated audio with the same provider, then compare."""
import audioop
import difflib
import hashlib
import io
import json
import os
from pathlib import Path
import re
import sys
import wave

from dotenv import load_dotenv
from google import genai
from google.genai import types

JOB = Path(__file__).resolve().parent.parent
OUT = JOB / "VoiceSegments"
SERVER = Path(r"C:\Users\Administrator\AppData\Local\Programs\google-tts-mcp")


def number_words(n):
    small = "zero one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen seventeen eighteen nineteen".split()
    tens = "zero ten twenty thirty forty fifty sixty seventy eighty ninety".split()
    if n < 20:
        return small[n]
    if n < 100:
        return tens[n // 10] + (" " + small[n % 10] if n % 10 else "")
    if n == 100:
        return "one hundred"
    return str(n)


def words(text):
    text = re.sub(r"\b\d+\b", lambda m: number_words(int(m[0])), text.lower())
    text = text.replace("’", "'").replace("'", "")
    return re.findall(r"[a-z0-9]+", text)


def main():
    start, end = map(int, sys.argv[1:3])
    manifest = json.loads((OUT / "manifest.json").read_text(encoding="utf-8"))
    selected = manifest["scenes"][start - 1:end]
    assert len(selected) == end - start + 1
    pcm_chunks = []
    for scene in selected:
        with wave.open(str(OUT / scene["wav"]), "rb") as wav:
            assert (wav.getframerate(), wav.getsampwidth(), wav.getnchannels()) == (48000, 2, 1)
            pcm_chunks.append(wav.readframes(wav.getnframes()))
    pcm = bytes(14400 * 2).join(pcm_chunks)
    pcm16, _ = audioop.ratecv(pcm, 2, 1, 48000, 16000, None)
    buf = io.BytesIO()
    with wave.open(buf, "wb") as wav:
        wav.setnchannels(1)
        wav.setsampwidth(2)
        wav.setframerate(16000)
        wav.writeframes(pcm16)
    load_dotenv(SERVER / ".env")
    raw_keys = os.environ.get("GEMINI_API_KEYS") or os.environ.get("GEMINI_API_KEY") or os.environ.get("GOOGLE_API_KEY")
    assert raw_keys, "Configured provider credential unavailable."
    api_key = raw_keys.split(",")[0].strip().strip('"').strip("'")
    client = genai.Client(api_key=api_key, http_options=types.HttpOptions(api_version="v1beta"))
    # The model receives audio only; the expected script is used locally afterward.
    response = client.models.generate_content(
        model="gemini-3.5-flash-lite",
        contents=[
            "Transcribe all speech in this audio verbatim in English, preserving spoken order. "
            "Output only the transcript. Do not summarize, repair grammar, infer missing speech, "
            "or add commentary. Mark unintelligible spans [inaudible].",
            types.Part.from_bytes(data=buf.getvalue(), mime_type="audio/wav"),
        ],
        config=types.GenerateContentConfig(temperature=0, max_output_tokens=6000),
    )
    transcript = response.text
    assert transcript and len(transcript) > 100
    base = f"content-check-S{start:02d}-S{end:02d}"
    (OUT / (base + ".txt")).write_text(transcript + "\n", encoding="utf-8")
    expected = words(" ".join(s["narration"] for s in selected))
    heard = words(transcript)
    matcher = difflib.SequenceMatcher(a=expected, b=heard, autojunk=False)
    differences = []
    for tag, a, b, c, d in matcher.get_opcodes():
        if tag != "equal":
            differences.append({"type": tag, "expected": " ".join(expected[a:b]),
                                "heard": " ".join(heard[c:d]),
                                "expected_context": " ".join(expected[max(0, a-5):min(len(expected), b+5)])})
    result = {"method": "Independent audio-only Gemini transcription; reference text compared locally afterward.",
              "model": "gemini-3.5-flash-lite", "start_scene": start, "end_scene": end,
              "scene_sha256": {s["scene"]: hashlib.sha256((OUT / s["wav"]).read_bytes()).hexdigest() for s in selected},
              "expected_words": len(expected), "transcribed_words": len(heard),
              "matching_ratio": matcher.ratio(), "differences": differences}
    (OUT / (base + ".json")).write_text(json.dumps(result, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(json.dumps(result, ensure_ascii=False), flush=True)


if __name__ == "__main__":
    main()
