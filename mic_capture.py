# mic_capture.py
import logging
from collections import deque
import pyaudio

log = logging.getLogger("audio")
mic_buffer = deque(maxlen=10_000)

CHUNK = 1024
FORMAT = pyaudio.paInt16
CHANNELS = 1
RATE = 44100

def start_audio():
    pa = pyaudio.PyAudio()
    stream = pa.open(format=FORMAT,
        channels=CHANNELS,
        rate=RATE,
        input=True,
        frames_per_buffer=CHUNK)
    log.info("Microphone capture started")
    try:
        while True:
            data = stream.read(CHUNK, exception_on_overflow=False)
            mic_buffer.append(data)  # raw PCM bytes
    finally:
        stream.stop_stream()
        stream.close()
        pa.terminate()
