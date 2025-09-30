from typing import Optional


class STTProvider:
    def transcribe(self, audio_chunk: bytes, language: Optional[str] = None) -> str:
        raise NotImplementedError


