"""Call the installed Google TTS server over MCP with job-local API compatibility."""
import asyncio
from datetime import timedelta
import json
import os
from pathlib import Path
import sys

from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client

JOB = Path(__file__).resolve().parent.parent
OUT = JOB / "VoiceSegments"


async def main():
    input_file = Path(sys.argv[1]) if len(sys.argv) > 1 else OUT / "Narration.tts"
    output_dir = Path(sys.argv[2]) if len(sys.argv) > 2 else OUT / "mcp-output"
    config_file = Path(sys.argv[3]) if len(sys.argv) > 3 else OUT / "voice-config.yaml"
    child_env = dict(os.environ)
    child_env["GOOGLE_GENAI_API_VERSION"] = "v1beta"
    child_env["PYTHONIOENCODING"] = "utf-8"
    child_env["PYTHONUTF8"] = "1"
    server = StdioServerParameters(
        command=sys.executable,
        args=["-m", "google_tts_mcp.server"],
        env=child_env,
    )
    async with stdio_client(server) as (read, write):
        async with ClientSession(read, write, read_timeout_seconds=timedelta(hours=1)) as session:
            await session.initialize()
            print("Connected to Google TTS MCP with API v1beta.", flush=True)
            result = await session.call_tool("generate_tts_from_file", {
                "file_path": str(input_file),
                "output_dir": str(output_dir),
                "config_path": str(config_file),
                "dry_run": False,
                "resume": True,
            })
            text = "\n".join(item.text for item in result.content if hasattr(item, "text"))
            result_path = OUT / "mcp-result.json" if len(sys.argv) == 1 else input_file.with_suffix(".result.json")
            result_path.write_text(text + "\n", encoding="utf-8")
            data = json.loads(text)
            print(json.dumps({k: data.get(k) for k in ["status", "reason", "message", "total_partitions", "completed_partitions", "elapsed_seconds", "complete_file"]}), flush=True)


if __name__ == "__main__":
    asyncio.run(main())
