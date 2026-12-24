import numpy as np


def rms(samples: np.ndarray) -> float:
    if samples.size == 0:
        return 0.0
    data = np.asarray(samples, dtype=np.float32)
    if not np.isfinite(data).all():
        return 0.0
    return float(np.sqrt(np.mean(np.square(data, dtype=np.float64))))


def peak(samples: np.ndarray) -> float:
    if samples.size == 0:
        return 0.0
    data = np.asarray(samples, dtype=np.float32)
    if not np.isfinite(data).all():
        return 0.0
    return float(np.max(np.abs(data)))


def is_valid_audio(samples: np.ndarray, min_rms: float, max_peak: float = 1.0) -> bool:
    """Reject empty, non-finite, near-silent, or invalid PCM buffers."""
    if samples is None or samples.size == 0:
        return False
    if not np.isfinite(samples).all():
        return False
    level = rms(samples)
    sample_peak = peak(samples)
    return level >= min_rms and 0.0 < sample_peak <= max_peak
