[Team ARMOUR](../../README.md) / [Forensics](../README.md) / 02.02

# Seattle Subway Echo

**150 points** · Stereo signal processing and echo cancellation

## 01 · Problem

The audio file contains overlapping transmissions distorted by echoes from a fictional subway tunnel.

## 02 · Given files

- [Seattle_Subway_Echo.wav](challenge/Seattle_Subway_Echo.wav) · 425,414 bytes

## 03 · Solution notes

1. The outer WAV contains additional RIFF chunks carrying the signal specification and a compressed inner recording. Fourteen stereo segments each contain 112 frames.

2. Two isolated calibration impulses were used to estimate the finite impulse response between the two channels. In the recorded solution, causal deconvolution removed the repeated echoes and recovered data-bearing samples in each segment.

3. The restored inner WAV matched its expected SHA-256 digest. A calibrated dual-tone spectrum and Base32 representation were used to recover the dispatch, with CRC validation.

4. The inner archive was solved as 18 successive levels, followed by the terminal nineteenth entry.

## 04 · Scripts and commands

[check_file.py](check_file.py) · Checks the input fingerprint and file structure.

```bash
python3 check_file.py
```

## 05 · Output

[Captured output](output.txt)

```text
Seattle_Subway_Echo.wav 425414 bytes
SHA-256 3d9d5702e5e333a5699fb8d433784be900d3836e025ede04134d0153734c766a
Channels 2 sample rate 16000
RIFF chunks {'fmt ': 1, 'data': 1, 'bCFG': 1, 'bDAT': 1}
```

## 06 · Flag

```text
BYPASS_CTF{7h3_w4ll5_wh15p3r_84ck}
```

## 07 · Key takeaways

Calibration signals can identify channel effects in a recording. Validate recovered audio data before using it to interpret a subsequent layer.

## 08 · Conclusion

14 stereo segments; verified inner WAV; 18 intermediate puzzle levels; final entry 19.
