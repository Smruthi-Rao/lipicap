from .base import STTProvider


class MockSTT(STTProvider):
    def transcribe(self, audio_chunk: bytes, language: str | None = None) -> str:
        return ""


