import httpx
import base64
from app.core.config import get_settings

settings = get_settings()

HF_WHISPER_URL = "https://api-inference.huggingface.co/models/openai/whisper-large-v3"


async def transcribe_audio(audio_bytes: bytes) -> str:
    """Convert Hindi speech audio to text using HuggingFace Whisper."""
    headers = {"Authorization": f"Bearer {settings.hf_api_key}"}

    async with httpx.AsyncClient(timeout=30) as client:
        response = await client.post(
            HF_WHISPER_URL,
            headers=headers,
            content=audio_bytes
        )
        response.raise_for_status()
        result = response.json()

    return result.get("text", "")
