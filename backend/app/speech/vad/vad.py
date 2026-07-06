import math
from backend.app.core.events import EventBus

class RMSEnergyVAD:
    """Voice Activity Detection using RMS Energy computation."""
    def __init__(self, event_bus: EventBus, threshold: float = 0.02, silence_chunks: int = 25):
        self.event_bus = event_bus
        self.threshold = threshold
        self.silence_chunks_limit = silence_chunks
        self.is_speaking = False
        self.silence_counter = 0
        self.audio_buffer = bytearray()

    def detect(self, chunk: bytes) -> bytes:
        """Returns the completed speech audio buffer when speech ends, else None."""
        # Convert bytes to 16-bit PCM ints
        rms = self._compute_rms(chunk)

        if rms > self.threshold:
            if not self.is_speaking:
                self.is_speaking = True
                self.event_bus.publish("speech.started")
            self.silence_counter = 0
            self.audio_buffer.extend(chunk)
        else:
            if self.is_speaking:
                self.audio_buffer.extend(chunk)
                self.silence_counter += 1
                if self.silence_counter >= self.silence_chunks_limit:
                    self.is_speaking = False
                    self.event_bus.publish("speech.ended")
                    final_audio = bytes(self.audio_buffer)
                    self.audio_buffer.clear()
                    return final_audio
        return None

    def _compute_rms(self, pcm_bytes: bytes) -> float:
        import struct
        count = len(pcm_bytes) // 2
        if count == 0: return 0.0
        shorts = struct.unpack(f'<{count}h', pcm_bytes)
        sum_squares = sum((s / 32768.0) ** 2 for s in shorts)
        return math.sqrt(sum_squares / count)
