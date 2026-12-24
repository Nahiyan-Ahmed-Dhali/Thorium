import json
import math
import sys
import traceback

from .audio_processing import is_valid_audio, rms, peak
from .config import load_settings
from .microphone import Microphone
from .recognition import Recognizer
from .vad import EnergyVAD


def emit(kind: str, text: str, confidence=None):
    payload = {"type": kind, "text": text}
    if confidence is not None:
        payload["confidence"] = confidence
    # stdout is reserved exclusively for JSON-lines IPC.
    print(json.dumps(payload, ensure_ascii=False), flush=True)


def main():
    settings = load_settings()
    emit("status", f"Loading local Whisper model: {settings.model}")
    recognizer = Recognizer(settings.model)
    chunk_ms = 100
    silence_chunks = max(2, math.ceil(settings.silence_seconds * 1000 / chunk_ms))
    vad = EnergyVAD(
        settings.energy_threshold,
        silence_chunks,
        min_voiced_chunks=settings.min_voiced_chunks,
    )
    emit("status", "Whisper loaded. Listening.")

    with Microphone(settings.sample_rate) as mic:
        while True:
            chunk = mic.read()
            completed = vad.process(chunk)
            if completed is None:
                continue

            duration = len(completed) / settings.sample_rate
            if duration < settings.min_speech_seconds:
                emit("debug", f"Rejected short audio segment ({duration:.2f}s)")
                continue
            if not is_valid_audio(completed, settings.min_audio_rms):
                emit("debug", "Rejected silent or invalid audio segment")
                continue

            level = rms(completed)
            peak_level = peak(completed)
            text, quality = recognizer.transcribe(completed, settings.sample_rate)
            if not text:
                emit("debug", f"Whisper rejected segment (RMS={level:.4f}, peak={peak_level:.4f})")
                continue

            emit("transcript", text, quality)


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        emit("status", "STT worker stopped.")
    except Exception as exc:
        print(f"STT worker error: {exc}", file=sys.stderr, flush=True)
        traceback.print_exc(file=sys.stderr)
        raise
