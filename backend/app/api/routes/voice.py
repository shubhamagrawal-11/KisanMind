from fastapi import APIRouter, UploadFile, File, HTTPException
from app.services.whisper_service import transcribe_audio

router = APIRouter(prefix="/voice", tags=["Voice"])


@router.post("/transcribe")
async def transcribe_voice(audio: UploadFile = File(...)):
    """Transcribe Hindi audio to text using HuggingFace Whisper."""
    allowed_types = {"audio/mpeg", "audio/wav", "audio/ogg", "audio/webm", "audio/mp3"}
    if audio.content_type not in allowed_types:
        raise HTTPException(
            status_code=400,
            detail="Only audio files (mp3, wav, ogg, webm) are supported."
        )

    try:
        audio_bytes = await audio.read()
        text = await transcribe_audio(audio_bytes)
        return {"success": True, "text": text}
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Transcription failed: {str(e)}")
