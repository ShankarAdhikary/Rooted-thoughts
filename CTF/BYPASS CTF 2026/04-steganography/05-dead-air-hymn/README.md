[Team ARMOUR](../../README.md) / [Steganography](../README.md) / 04.05

# Dead Air Hymn

**200 points** · RIFF structure, differential audio analysis and puzzle-chain validation

## 01 · Problem

A damaged radio preserves the last fictional evacuation transmission. The WAV contains a signal and a sequence of mathematical challenges.

## 02 · Given files

- [Dead_Air_Hymn.wav](challenge/Dead_Air_Hymn.wav) · 6,391,070 bytes

## 03 · Solution notes

1. RIFF inspection reveals the custom chunks nrly, nIDX and nARC. The first describes the synthetic signal; the latter two describe an archive of 55 indexed records.

2. The solution compares stereo channels to remove the common-mode interference. A 16-symbol calibration burst spans 9,840 samples, rather than the nominal 9,600, establishing the clock factor of 41/40.

3. After timing calibration, eight synchronized bursts with alternating symbol lengths are interpreted. Hamming(7,4) error correction handles the simulated channel errors. A stream CRC32 check distinguishes the consistent reconstructed dispatch from contradictory duplicate packets.

4. Entries 1–54 contain 108 sub-puzzles spanning 74 distinct families. The solver record groups them into algebra and modular arithmetic, coding theory, exact-cover and integer optimization, image registration, grammar inference, sequence reconstruction and digital signal processing.

5. Examples include constraint-based placement, balanced cuts, finite-field polynomial fitting, reversible state models and geometric matching. Each recovered answer is checked as part of the sequential archive, so errors at one level disrupt later levels.

6. Entry 55 is the terminal record. Its recorded output is the final flag after all intermediate puzzle answers have been validated.

## 04 · Scripts and commands

[check_file.py](check_file.py) · Checks the input fingerprint and file structure.

```bash
python3 check_file.py
```

## 05 · Output

[Captured output](output.txt)

```text
Dead_Air_Hymn.wav 6391070 bytes
SHA-256 f574b3308c54677d47b43dcd2897b19643cc3760489994f5413e9862ead6151d
Channels 2 sample rate 8000
RIFF chunks {'fmt ': 1, 'nrly': 1, 'data': 1, 'nIDX': 1, 'nARC': 1}
```

## 06 · Flag

```text
BYPASS_CTF{dead_air_hymn_1d946854842a069aa56e4dec90da72fb}
```

## 07 · Key takeaways

Separate audio timing, error correction and higher-level mathematical interpretation; validate each stage rather than relying on perceptual audio quality.

## 08 · Conclusion

55 indexed entries; 54 intermediate levels; 108 puzzle records; 74 reported puzzle families; timing factor 41/40; stream CRC32 0x1f235eaf; terminal entry 55.
