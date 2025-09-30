from .base import STTProvider


class WhisperLocalSTT(STTProvider):
    def __init__(self, model: str = "small", device: str = "cpu") -> None:
        self.model = model
        self.device = device

    def transcribe(self, audio_chunk: bytes, language: str | None = None) -> str:
        # Placeholder; integrate whisper.cpp or openai-whisper later
        return ""


