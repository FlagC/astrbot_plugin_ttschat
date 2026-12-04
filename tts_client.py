from pathlib import Path
from uuid import uuid4

import httpx
from astrbot.api import AstrBotConfig


class TTSClient:
    def __init__(self, cfg: AstrBotConfig, output_dir: Path):
        self.host = cfg.host
        self.port = cfg.port
        self.tone = cfg.tone
        self.output_dir = output_dir / "output"
        self.output_dir.mkdir(parents=True, exist_ok=True)

    async def generate_voice(self, input_char: str) -> str:
        """使用服务端音色预设生成 WAV，保存后返回文件路径。"""
        url = f"http://{self.host}:{self.port}/speech_tone"
        payload = {
            "tone": self.tone,
            "input": input_char,
            "response_format": "wav",
        }

        async with httpx.AsyncClient(timeout=180.0) as client:
            response = await client.post(url, json=payload)
            response.raise_for_status()
            audio_bytes = response.content

        audio_path = self.output_dir / f"{uuid4().hex}.wav"
        audio_path.write_bytes(audio_bytes)
        return str(audio_path)
