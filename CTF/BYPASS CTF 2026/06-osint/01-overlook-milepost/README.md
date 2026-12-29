[Team ARMOUR](../../README.md) / [OSINT](../README.md) / 06.01

# Overlook Milepost

**100 points** · Survey reconstruction and integrity validation

## 01 · Problem

A patrol map preserves measurements made from landmarks, including conflicting readings. Reconstruct where the missing scouts stopped and interpret the recovered records.

## 02 · Given files

- [Overlook_Milepost.png](challenge/Overlook_Milepost.png) · 171,506 bytes

## 03 · Solution notes

1. Begin with the original map and surviving measurement report. Treat measured distances as constraints on the unknown locations rather than trusting a single reading.

2. Cross-check overlapping observations. The analysis reports reconstructing 28 locations from the available map constraints and resolving inconsistent measurements.

3. The recovered data led to a sequence of 19 interdependent offline mathematical puzzles. A canonical answer was required at each stage; mismatched answers were detected through the next record’s expected digest.

4. The 19 puzzle transitions and the final record account for 20 matching SHA-256 checks.

## 04 · Scripts and commands

[check_file.py](check_file.py) · Checks the input fingerprint and file structure.

```bash
python3 -m pip install Pillow
python3 check_file.py
```

## 05 · Output

[Captured output](output.txt)

```text
Overlook_Milepost.png 171506 bytes
SHA-256 a2139f2fd4480cefe6e56b2bb9e4d378b4ef4440abbf35d7455adf39912f2e3e
PNG (148, 37) RGB frames 1
```

## 06 · Flag

```text
BYPASS_CTF{7h3_r04d_83nd5_70w4rd_h0m3}
```

## 07 · Key takeaways

Redundant landmark observations and independent digests help distinguish plausible reconstructions from consistent ones.

## 08 · Conclusion

28 reconstructed locations; 19 puzzles; 20 matching SHA-256 checks.
