[Team ARMOUR](../../README.md) / [Forensics](../README.md) / 02.09

# A Photograph for Sarah

**100 points** · Contact-sheet comparison and image calibration

## 01 · Problem

A contact sheet preserves a hidden message in small differences between paired photographs.

## 02 · Given files

- [A_Photograph_for_Sarah.bmp](challenge/A_Photograph_for_Sarah.bmp) · 715,774 bytes

## 03 · Solution notes

1. Inspection of the 312×19 24-bit BMP revealed a trailing PHOT4 data container after the pixel area. Eight pairs of 19×19 panels used altered coordinate and brightness conventions.

2. The analysis normalized each panel to its reference orientation and brightness scale. The ±1 differential observations then distinguished the intended encoded bits from the visual transformations.

3. The decoded information led to a 21-note archive. Notes 1–20 covered plate alignment, coordinate calibration, jigsaws, parity, image reconstruction, mathematical calibration and sequence consensus.

4. Per-note SHA-256 checks verified the transitions. The final note was decoded after the twentieth puzzle was completed.

## 04 · Scripts and commands

[check_file.py](check_file.py) · Checks the input fingerprint and file structure.

```bash
python3 check_file.py
```

## 05 · Output

[Captured output](output.txt)

```text
A_Photograph_for_Sarah.bmp 715774 bytes
SHA-256 bcd0230f5b2dd0e10d4a6db22d30b09076bbd0b763e7f854f99c22efdaef3b53
Dimensions 312 19
Bytes beyond declared BMP 697936
Trailer signature 50484f54340046a6
```

## 06 · Flag

```text
BYPASS_CTF{4_m3m0ry_7h3_w0rld_c4nn07_3r453}
```

## 07 · Key takeaways

Small visual changes may carry information only after coordinate systems and intensity ranges have been aligned.

## 08 · Conclusion

8 exposure pairs; 20 intermediate notes; final note 21; final SHA-256 check reported successful.
