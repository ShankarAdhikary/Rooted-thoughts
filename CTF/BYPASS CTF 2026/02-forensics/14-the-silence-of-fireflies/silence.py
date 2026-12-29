"""Render the three ordered WAV parts as one log-magnitude spectrogram."""
from pathlib import Path
import wave
import zipfile
import numpy as np
from PIL import Image

root = Path(__file__).resolve().parent
pieces = []
with zipfile.ZipFile(root / "challenge" / "The_Silence_of_Fireflies.zip") as archive:
    for member in sorted(archive.namelist()):
        if not member.lower().endswith(".wav"):
            continue
        with archive.open(member) as fp, wave.open(fp) as audio:
            params = audio.getnchannels(), audio.getsampwidth(), audio.getframerate()
            if params != (1, 2, 24000):
                raise ValueError("Expected mono 16-bit PCM at 24 kHz")
            values = np.frombuffer(audio.readframes(audio.getnframes()), dtype="<i2")
            print(member, len(values), "samples")
            pieces.append(values)
track = np.concatenate(pieces)
print("Combined duration: %.2f s" % (len(track) / 24000))
windows = np.lib.stride_tricks.sliding_window_view(track, 512)[::280]
magnitude = np.abs(np.fft.rfft(windows * np.hanning(512), axis=1))
# Rows run from high to low frequency so the letters appear upright.
band = 20 * np.log10(1 + magnitude[:, 37:197][:, ::-1].T)
black, white = np.percentile(band, [25, 99.7])
pixels = np.clip(255*(band-black)/(white-black), 0, 255).astype("uint8")
Image.fromarray(pixels).save(root / "spectrum.png")
print("Spectrum:", pixels.shape[1], "columns by", pixels.shape[0], "rows")
