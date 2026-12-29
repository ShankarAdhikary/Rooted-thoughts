[Team ARMOUR](../../README.md) / [Steganography](../README.md) / 04.02

# Nocturne Relay

**250 points** · Stereo signal analysis, error correction and sequential puzzle records

## 01 · Problem

An abandoned radio station emits a final transmission. The objective is to identify the message preserved in the WAV.

## 02 · Given files

- [Nocturne_Relay.wav](challenge/Nocturne_Relay.wav) · 8,549,346 bytes

## 03 · Solution notes

1. Inspecting the WAV as a RIFF container reveals ordinary audio chunks alongside custom nrly, nIDX and nARC chunks. The accompanying metadata describes a synthetic transmission and an indexed sequence of 61 puzzle records.

2. Comparing the two stereo channels isolates the differential signal from the shared interference. A 16-symbol pilot supports calibration of the dual-tone alphabet and reveals a 2.5% clock discrepancy. Calibration must precede symbol interpretation because a nominal frequency table does not match the observed timings.

3. The eight packet bursts contain redundancy and Hamming(7,4) error correction. Packet-level integrity checks alone are insufficient because duplicate decoys are also present. The recorded stream-level CRC32 identifies the coherent packet sequence; decompression yields the initial dispatch.

4. The indexed archive comprises 60 intermediate levels with two tasks per level. These cover finite-field arithmetic, error correction, linear systems, combinatorial optimization, signal interpretation, geometric registration, finite-state inference and language puzzles.

5. Each level has a canonical answer format and an integrity relationship to the next record. The recorded solution progresses through the 120 intermediate sub-puzzles before reaching the terminal message at entry 61.

## 04 · Scripts and commands

[check_file.py](check_file.py) · Checks the input fingerprint and file structure.

```bash
python3 check_file.py
```

## 05 · Output

[Captured output](output.txt)

```text
Nocturne_Relay.wav 8549346 bytes
SHA-256 a29c59cfcb8937f0318b95632eb37d5d481eea1699aa57fbf18facebb83f3638
Channels 2 sample rate 8000
RIFF chunks {'fmt ': 1, 'nrly': 1, 'data': 1, 'nIDX': 1, 'nARC': 1}
```

## 06 · Flag

```text
BYPASS_CTF{nocturne_relay_155faf4e66694bf62f8d6094d2c275e6}
```

## 07 · Key takeaways

In signal analysis, calibrate first, separate shared interference and validate the reconstructed data with independent integrity checks.

## 08 · Conclusion

61 archive entries; 60 intermediate levels / 120 puzzle records; 73 reported puzzle families; initial stream CRC32 0x3ce58395; final entry 61.
