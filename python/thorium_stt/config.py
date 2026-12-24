from dataclasses import dataclass
import os
import tomllib
from pathlib import Path


@dataclass
class Settings:
    model: str = "small.en"
    sample_rate: int = 16000
    silence_seconds: float = 0.7
    energy_threshold: float = 0.012
    min_speech_seconds: float = 0.65
    min_audio_rms: float = 0.008
    min_voiced_chunks: int = 4
    wake_phrase: str = "thorium"


def load_settings() -> Settings:
    path = Path(os.environ.get("THORIUM_SETTINGS", "config/settings.toml"))
    if not path.exists():
        return Settings()
    with path.open("rb") as f:
        data = tomllib.load(f)
    audio = data.get("audio", {})
    speech = data.get("speech", {})
    assistant = data.get("assistant", {})
    return Settings(
        model=speech.get("model", "small.en"),
        sample_rate=audio.get("sample_rate", 16000),
        silence_seconds=audio.get("silence_seconds", 0.7),
        energy_threshold=audio.get("energy_threshold", 0.012),
        min_speech_seconds=audio.get("min_speech_seconds", 0.65),
        min_audio_rms=audio.get("min_audio_rms", 0.008),
        min_voiced_chunks=audio.get("min_voiced_chunks", 4),
        wake_phrase=assistant.get("wake_phrase", "thorium"),
    )
