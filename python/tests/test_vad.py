import numpy as np
from thorium_stt.vad import EnergyVAD

def test_silence_does_not_emit():
    vad = EnergyVAD(threshold=0.01, silence_chunks=2)
    silence = np.zeros(1600, dtype=np.float32)
    assert vad.process(silence) is None
    assert vad.process(silence) is None
