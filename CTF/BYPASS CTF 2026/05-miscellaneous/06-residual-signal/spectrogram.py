"""Reassemble the original challenge image into a WAV and a spectrogram."""
import sys
from pathlib import Path
from zlib import crc32

import numpy as np
from PIL import Image
import wave

def pack(samples):
    groups = np.asarray(samples, dtype=np.uint8).reshape(-1, 4)
    return ((groups & 3) @ np.array([64, 16, 4, 1], dtype=np.uint8)).tobytes()

pixels = np.array(Image.open(sys.argv[1]).convert("RGBA"))
if pixels.shape != (8192, 32, 4):
    raise ValueError("Expected the original 32 by 8192 streak PNG")
print(pack(pixels[:128, :, 2]).rstrip(b"\0").decode(errors="replace"))
samples = []
for row in range(128, len(pixels)):
    start = int(pixels[row, :, 3].sum()) % 32
    direction = 1 if row % 2 == 0 else -1
    for step in range(32):
        samples.append(pixels[row, (start + step*direction) % 32, len(samples) % 3])
wire = pack(samples)
clear = bytes((b-a) % 256 for a,b in zip(b"I" + wire,wire))
if crc32(clear) != 0x4e82e224:
    raise ValueError("Incorrect relay checksum")
order = [7,2,13,5,0,11,4,15,8,1,12,3,14,6,9,10]
chunks = np.frombuffer(clear[384:], dtype=np.uint8).reshape(16, -1)
seats = chunks[np.argsort(order)].copy()
seats[1::2] = seats[1::2, ::-1].copy()
audio = clear[340:384] + seats.T.tobytes()
if crc32(audio) != 0xcce47224:
    raise ValueError("Incorrect audio checksum")
print("Stream CRC32: %08X" % crc32(clear))
print("WAV CRC32: %08X" % crc32(audio))
Path("relay.wav").write_bytes(audio)
with wave.open("relay.wav") as stream:
    raw = stream.readframes(stream.getnframes())
    samples = np.frombuffer(raw, dtype={1:"u1", 2:"<i2"}[stream.getsampwidth()])
    x = samples.reshape(-1,stream.getnchannels()).mean(axis=1)
blocks = np.lib.stride_tricks.sliding_window_view(x-x.mean(),256)[::128]
spectrum = np.log1p(abs(np.fft.rfft(blocks*np.hanning(256)))).T[::-1]
low,high = np.percentile(spectrum,[10,99.9])
Image.fromarray(np.clip((spectrum-low)*255/(high-low),0,255).astype("uint8")).save("signal.png")
print("Wrote relay.wav and signal.png")
