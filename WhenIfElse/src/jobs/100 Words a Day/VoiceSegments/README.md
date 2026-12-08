# Voiceover settings

- Voice: **Charon**, Google's prebuilt synthetic male voice, described as informative.
- Provider: Google AI Studio, generated through the installed Google TTS MCP server.
- Reusable model setting: `gemini-3.1-flash-tts-preview`. Some completed scenes use `gemini-2.5-flash-preview-tts`; the manifest records each scene's actual model. The older model reached its provider daily quota, so generation continued with the newer model using the same Charon voice.
- Language/accent: English, General American (`en-US`).
- Delivery: warm, mature, restrained documentary narrator; natural conversational pace, gentle emotion, clear diction.
- Format: uncompressed PCM WAV, 48,000 Hz, 16-bit, mono.
- Final file: `../Voice.wav`.
- Original scene files: `S01.wav` through `S22.wav`; each contains only that scene's NARRATION.
- Final scene files: `normalized/S01.wav` through `normalized/S22.wav`, with volume balanced to a common EBU R128 target of -18 LUFS and a -2 dBTP ceiling. Originals remain available above.
- Joining: normalized scenes remain in source order, with 300 milliseconds of silence inserted between scenes. All narration is retained.

`voice-config.yaml` retains the reusable voice and delivery settings. Use Charon by name for future projects; the model may vary pacing and emphasis between takes even with identical settings.

`Narration.tts` contains only the 22 narration passages from `EditScript.txt`, separated by `---`. The MCP's configured chunk limit is 1,300 characters. These scenes are 197–323 characters each. Longer passages can be divided at sentence boundaries. Provider rate limits, daily quotas, and model availability also apply.

The installed SDK defaults to API `v1`, which rejected `speechConfig`. Generation used a temporary instance of the same MCP server with process-local `GOOGLE_GENAI_API_VERSION=v1beta`. Shared server files and configuration were not modified. The launcher is saved at `../.work/generate_voiceover_mcp.py`; launch with the installed TTS virtual environment's Python, using the installed server directory as the working directory.

The MCP automatically deletes its temporary partition files after merging. The capture helper preserved independent copies here before that cleanup. `mcp-output/` holds the server's complete merged WAV before volume balancing. `manifest.json` records source hashes, scene metadata, and validation details; `scene-timings.csv` contains measured scene boundaries within `Voice.wav` after finalization. `normalization-report.json` records the volume processing.

Content verification uses independent audio-only transcription with the same Google provider, then compares that transcript to the source locally. The final checks are `content-check-S01-S12.json` and `content-check-S13-S22.json`. Transcription is automated and may differ in spelling (for example, "all together" versus "altogether"). Scene 7 was re-recorded for clearer articulation without changing its text; its initial take and settings are retained under `retakes/S07/`.
