from collections import deque
import numpy as np
from .audio_processing import rms


class EnergyVAD:
    """Simple energy gate with pre-roll and minimum voiced-frame validation.

    This is not a neural speech detector: it only decides when to ask Whisper
    to inspect a segment. Recognition quality checks happen afterward.
    """
    def __init__(self, threshold: float, silence_chunks: int,
                 pre_roll_chunks: int = 5, min_voiced_chunks: int = 3):
        self.threshold = float(threshold)
        self.silence_chunks = max(1, int(silence_chunks))
        self.pre_roll = deque(maxlen=max(0, pre_roll_chunks))
        self.min_voiced_chunks = max(1, int(min_voiced_chunks))
        self.active = False
        self.silence_count = 0
        self.voiced_count = 0
        self.frames = []
        self.last_voiced_count = 0

    def process(self, chunk: np.ndarray):
        chunk = np.asarray(chunk, dtype=np.float32).reshape(-1)
        voiced = np.isfinite(chunk).all() and rms(chunk) >= self.threshold

        if not self.active:
            self.pre_roll.append(chunk.copy())
            if voiced:
                self.active = True
                self.frames = list(self.pre_roll)
                self.voiced_count = sum(
                    1 for frame in self.frames if rms(frame) >= self.threshold
                )
                self.silence_count = 0
            return None

        self.frames.append(chunk.copy())
        if voiced:
            self.voiced_count += 1
            self.silence_count = 0
        else:
            self.silence_count += 1

        if self.silence_count >= self.silence_chunks:
            result = np.concatenate(self.frames) if self.frames else np.array([], dtype=np.float32)
            self.last_voiced_count = self.voiced_count
            accepted = self.voiced_count >= self.min_voiced_chunks
            self.reset()
            return result if accepted else None
        return None

    def reset(self):
        self.active = False
        self.silence_count = 0
        self.voiced_count = 0
        self.frames = []
        self.pre_roll.clear()
