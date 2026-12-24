import queue
import sounddevice as sd
import numpy as np

class Microphone:
    def __init__(self, sample_rate: int, chunk_ms: int = 100, device=None):
        self.sample_rate = sample_rate
        self.chunk_size = int(sample_rate * chunk_ms / 1000)
        self.device = device
        self.queue = queue.Queue(maxsize=100)
        self.stream = None

    def _callback(self, indata, frames, time_info, status):
        if status:
            print(f"Microphone: {status}", file=__import__("sys").stderr, flush=True)
        chunk = np.asarray(indata[:, 0], dtype=np.float32).copy()
        try:
            self.queue.put_nowait(chunk)
        except queue.Full:
            pass

    def __enter__(self):
        self.stream = sd.InputStream(
            samplerate=self.sample_rate,
            channels=1,
            dtype="float32",
            blocksize=self.chunk_size,
            callback=self._callback,
            device=self.device,
        )
        self.stream.start()
        return self

    def read(self):
        return self.queue.get()

    def __exit__(self, exc_type, exc, tb):
        if self.stream is not None:
            self.stream.stop()
            self.stream.close()
