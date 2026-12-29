[Team ARMOUR](../../README.md) / [Forensics](../README.md) / 02.14

# The Silence of Fireflies

**150 points** · Spectrogram analysis and visual signal interpretation

## 01 · Problem

Three fragments of a radio transmission contain both an audible decoy and a separate visual message.

## 02 · Given files

- [The_Silence_of_Fireflies.zip](challenge/The_Silence_of_Fireflies.zip) · 1,269,319 bytes

## 03 · Solution notes

1. The archive contains three 24 kHz, 16-bit mono WAV recordings. Each has 233,520 samples and a duration of 9.73 seconds; concatenating them in sequence gives 29.19 seconds.

2. An audible tone around 700 Hz decodes into a Morse-code message, but the challenge narrative suggests that it is a deliberate decoy.

3. A spectrogram reveals two rows of visual glyphs at higher frequencies. The analysis recognized a fictional Hylian alphabet and interpreted sixteen glyphs on the upper band and eleven on the lower band.

4. The recovered text was interpreted as the event wrapper followed by YOU CAN TRUST SPECTRO. The final formatted phrase is the recorded flag.

## 04 · Scripts and commands

[silence.py](silence.py) · Join the three transmissions in filename order. Use a 512-sample Hann window, a hop of 280 samples and an upward frequency axis. Read the glyphs visually.

```bash
python3 -m pip install Pillow numpy
python3 silence.py
```

[File check](check_file.py) · [Input fingerprint](output.txt)

## 05 · Output

[Run log](run.txt)

```text
Transmission_01.wav 233520 samples
Transmission_02.wav 233520 samples
Transmission_03.wav 233520 samples
Combined duration: 29.19 s
Spectrum: 2501 columns by 160 rows
```

![Transmission spectrum](spectrum.png)

## 06 · Flag

```text
BYPASS_CTF{YOU_CAN_TRUST_SPECTRO}
```

## 07 · Key takeaways

Inspect a signal in both time and frequency domains. The most audible message is not necessarily the intended one.

## 08 · Conclusion

3×9.73-second recordings; 29.19 seconds combined; 27 glyphs interpreted.
