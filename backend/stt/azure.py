from .base import STTProvider


class AzureSTT(STTProvider):
    def __init__(self, key: str | None = None, region: str | None = None) -> None:
        self.key = key
        self.region = region

    def transcribe(self, audio_chunk: bytes, language: str | None = None) -> str:
        # Placeholder for Azure Cognitive Services Speech SDK integration
        return ""


