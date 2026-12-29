[Team ARMOUR](../../README.md) / [Miscellaneous](../README.md) / 05.06

# Residual Signal

**250 points** · PNG channels and audio

## 01 · Problem

Scrolling revealed a narrow streak at the right edge of the page. The 32 × 8,192 PNG contained an instruction block and an audio recording.

## 02 · Given files

[streak-real.png](challenge/streak-real.png) · 735,859 bytes

## 03 · Solution notes

1. Read the PNG’s Description field and preserve RGBA samples even where alpha is zero. A rendered screenshot loses those invisible color values.

2. In the first 128 rows, read the low two blue bits in row order. Four samples form a byte, starting at bit six. That yields a 1,024-byte instruction area.

3. For each remaining row, sum alpha modulo 32 to select the starting column. Walk east on even rows and west on odd rows. Cycle through red, green and blue continuously. The packed byte differences give a stream whose CRC32 is 4E82E224.

4. Keep the 44-byte WAV header at offset 340. Reorder the 16 strips by seat, reverse odd seats and interleave them one byte at a time. Check the complete WAV against CCE47224.

5. Plot a spectrogram with a 256-sample Hann window and a 128-sample hop. Time runs to the right, with low frequencies at the bottom. Inspect the strokes of the digits 4 and 1 before transcribing.

## 04 · Scripts and commands

[spectrogram.py](spectrogram.py) · Reads the original PNG and checks both recovered streams. The final answer is visible in the plot.

```bash
python3 -m pip install Pillow numpy
python3 spectrogram.py challenge/streak-real.png
```

## 05 · Output

[Run log](run.txt)

```text
Stream CRC32: 4E82E224
WAV CRC32: CCE47224
Wrote relay.wav and signal.png
```

[Reconstructed WAV](relay.wav)

![Residual Signal spectrogram](signal.png)

## 06 · Flag

```text
BYPASS_CTF{DUSK_F4LLS_TW1CE}
```

## 07 · Key takeaways

A PNG’s invisible pixels can preserve information that a screenshot discards.

## 08 · Conclusion

The message appears in the frequency plot of the reconstructed audio.
