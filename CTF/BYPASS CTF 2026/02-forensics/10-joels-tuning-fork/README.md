[Team ARMOUR](../../README.md) / [Forensics](../README.md) / 02.10

# Joel's Tuning Fork

**100 points** · Audio calibration and multi-modulation symbol recognition

## 01 · Problem

A recorder contains short tones and calibration signals rather than an ordinary musical recording.

## 02 · Given files

- [Joels_Tuning_Fork.wav](challenge/Joels_Tuning_Fork.wav) · 397,358 bytes

## 03 · Solution notes

1. The RIFF structure includes a qCFG chunk with signal specifications and a sealed notebook. The initial 32 calibration frames identify the five-tap impulse response [4, 0, −1, 0, 2].

2. The documented reconstruction separated six burst types: two-tone, phase, chirp, position, amplitude and parallel modulation. Signal templates and known training symbols established the meaning of each observation.

3. The decoded data provided the starting value for a 19-page notebook. Additional pages covered scrambled archives, Base32, differential phase modulation, chirp slope and transformed image data.

4. SHA-256 checks validated each page in the chain. The nineteenth page contained the final message.

## 04 · Scripts and commands

[check_file.py](check_file.py) · Checks the input fingerprint and file structure.

```bash
python3 check_file.py
```

## 05 · Output

[Captured output](output.txt)

```text
Joels_Tuning_Fork.wav 397358 bytes
SHA-256 f0910b4eee1db2974746fe18070e77948f4af899c242d531ac8e38ae9d72eec1
Channels 1 sample rate 16000
RIFF chunks {'fmt ': 1, 'data': 1, 'qCFG': 1}
```

## 06 · Flag

```text
BYPASS_CTF{qu137_57r1n95_571ll_51n9}
```

## 07 · Key takeaways

Reference waveforms and labeled pilot symbols make it easier to distinguish channel distortion from intentionally encoded information.

## 08 · Conclusion

6 audio bursts; 19 notebook pages; per-page SHA-256 validation.
