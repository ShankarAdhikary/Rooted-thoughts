[Team ARMOUR](../../README.md) / [Forensics](../README.md) / 02.15

# Firefly Radio Silence

**150 points** · Signal demixing, clock drift and error correction

## 01 · Problem

A stereo recording contains multiple bursts, interference and a concealed second recording.

## 02 · Given files

- [Firefly_Radio_Silence.wav](challenge/Firefly_Radio_Silence.wav) · 5,055,484 bytes

## 03 · Solution notes

1. The outer RIFF file includes bCFG and bDAT chunks. Ninety-six calibration frames identify a two-channel linear mixing model, allowing the original signal components to be separated.

2. Sixteen bursts span eight modulation families, with training symbols identifying the mapping between template observations and byte values. The recovered outer data leads to a verified inner WAV.

3. The inner recording contains differential dual tones. Subtracting stereo channels cancels their common-mode disturbance, while pilot timing indicates a 41/40 clock stretch relative to the nominal symbol duration.

4. Error correction, sequence matching and a CRC check identify the consistent inner transport. Its archive contains 16 pairs of intermediate forensic puzzles followed by a seventeenth entry.

## 04 · Scripts and commands

[check_file.py](check_file.py) · Checks the input fingerprint and file structure.

```bash
python3 check_file.py
```

## 05 · Output

[Captured output](output.txt)

```text
Firefly_Radio_Silence.wav 5055484 bytes
SHA-256 0feab6cc843c6450d2c518d4e70780826f853e39efc76b25c0169903d0a0502d
Channels 2 sample rate 16000
RIFF chunks {'fmt ': 1, 'data': 1, 'bCFG': 1, 'bDAT': 1}
```

## 06 · Flag

```text
BYPASS_CTF{7h3_57471c_l34rn3d_70_51n9}
```

## 07 · Key takeaways

Different forms of distortion require different signal-processing models. Calibration and checksum validation prevent plausible but incorrect reconstructions.

## 08 · Conclusion

16 outer bursts; 8 modulation families; 32 inner puzzle records; terminal entry 17.
