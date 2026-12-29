[Team ARMOUR](../../README.md) / [Forensics](../README.md) / 02.03

# Firefly Darkroom

**150 points** · Photographic differential analysis

## 01 · Problem

Twelve pairs of photographic exposures contain differences concealed by rotation, channel reordering, displacement and brightness changes.

## 02 · Given files

- [Firefly_Darkroom.bmp](challenge/Firefly_Darkroom.bmp) · 641,826 bytes

## 03 · Solution notes

1. The BMP contact sheet contains 12 paired 23×23 exposures. Each transformed exposure was aligned with its reference using image symmetry, cyclic shifts, channel arrangement and calibration values.

2. Small differences between corresponding pixels in the aligned images encoded the outer puzzle information. The resulting archive was decompressed, producing a 653,271-byte inner image.

3. The inner BMP contains two 128×128 halves. Blue-channel differences preserve a 456-bit dispatch, which passed CRC32 validation in the recorded analysis.

4. The next archive contained eighteen pairs of survey and analysis puzzles. The reported solution included image calibration, path analysis, landmark alignment, matching and error correction before reaching record 19.

## 04 · Scripts and commands

[check_file.py](check_file.py) · Checks the input fingerprint and file structure.

```bash
python3 check_file.py
```

## 05 · Output

[Captured output](output.txt)

```text
Firefly_Darkroom.bmp 641826 bytes
SHA-256 8d12f9ce99763ae8c740de29db78fe94400696fda92526ce1fb7ca87179cbf6b
Dimensions 576 23
Bytes beyond declared BMP 602028
Trailer signature 534e545241494c31
```

## 06 · Flag

```text
BYPASS_CTF{wh47_7h3_l19h7_l3f7_83h1nd}
```

## 07 · Key takeaways

Normalize orientation and channel differences before interpreting subtle pixel changes. Independent checksums are important when recovering hidden binary content.

## 08 · Conclusion

12 exposure pairs; 456-bit inner dispatch; 18 records and 36 sub-challenges; terminal record 19.
