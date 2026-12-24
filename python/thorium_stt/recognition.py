from faster_whisper import WhisperModel
import numpy as np
import math


class Recognizer:
    """Local English transcription with conservative hallucination filtering."""
    def __init__(self, model_name: str, device: str = "cpu", compute_type: str = "int8"):
        self.model = WhisperModel(model_name, device=device, compute_type=compute_type)

    def transcribe(self, audio: np.ndarray, sample_rate: int) -> tuple[str, float]:
        audio = np.asarray(audio, dtype=np.float32).reshape(-1)
        if audio.size == 0 or not np.isfinite(audio).all():
            return "", 0.0

        # faster-whisper expects mono float32 audio at 16 kHz for this project.
        # Microphone is configured for 16 kHz; fail closed if that changes.
        if sample_rate != 16000:
            raise ValueError(f"Thorium expects 16000 Hz audio, got {sample_rate} Hz")

        segments, _info = self.model.transcribe(
            audio,
            language="en",
            task="transcribe",
            beam_size=5,
            best_of=1,
            temperature=0.0,
            vad_filter=False,
            condition_on_previous_text=False,
            compression_ratio_threshold=2.4,
            log_prob_threshold=-1.0,
            no_speech_threshold=0.6,
        )

        accepted = []
        quality_scores = []
        for segment in segments:
            text = (segment.text or "").strip()
            if not text:
                continue

            no_speech = float(getattr(segment, "no_speech_prob", 1.0))
            avg_logprob = float(getattr(segment, "avg_logprob", -99.0))
            compression = float(getattr(segment, "compression_ratio", 99.0))

            # Reject likely silence/noise and repetitive hallucinations.
            if no_speech > 0.55:
                continue
            if avg_logprob < -0.8:
                continue
            if compression > 2.4:
                continue

            accepted.append(text)
            quality_scores.append(min(1.0, math.exp(avg_logprob)))

        if not accepted:
            return "", 0.0

        # Use the weakest accepted segment score, not an average that can hide
        # one very poor segment. This is a heuristic, not a calibrated probability.
        score = min(quality_scores)
        if score < 0.40:
            return "", score
        return " ".join(accepted), score
