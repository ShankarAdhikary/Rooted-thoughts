[Team ARMOUR](../../README.md) / [Forensics](../README.md) / 02.08

# Ashen Testament

**200 points** · Hash-chain recovery and archive reconstruction

## 01 · Problem

A burned records-office storage volume contains two custom forensic data structures.

## 02 · Given files

- [Ashen_Testament.img](challenge/Ashen_Testament.img) · 2,319,360 bytes

## 03 · Solution notes

1. The image is organized into 4,530 sectors of 512 bytes. The first portion contains a journal with clock calibration, linked header records and split payload fragments.

2. The recorded clock offsets were +4,311 and +6,340 ticks. Corrected timestamps, CRC checks and the journal hash chain selected the 24 authentic records. Three compressed dispatch chunks yielded the initial message.

3. The second archive contained 55 stages. Sector validation retained 2,664 records and rejected 225 corrupt decoys. Sequence metadata made it possible to assemble fragments in logical order.

4. The first 54 stages contained 108 puzzle records, covering coding theory, DSP, finite-field algebra, optimization, image processing and language puzzles. The final stage yielded the flag.

## 04 · Scripts and commands

[check_file.py](check_file.py) · Checks the input fingerprint and file structure.

```bash
python3 check_file.py
```

## 05 · Output

[Captured output](output.txt)

```text
Ashen_Testament.img 2319360 bytes
SHA-256 230a93418c5a1c12889c1f7135a2688a4831a8ea935a435fc5baded7737be306
First 16 bytes 4153484e3200d476099a08e7d7b90ee9
512-byte units and remaining bytes (4530, 0)
```

## 06 · Flag

```text
BYPASS_CTF{ashen_testament_f2bb92ca22d2d6683f745cf3da6b7e86}
```

## 07 · Key takeaways

Record-level validation and chronology reconstruction are key to understanding damaged volumes. Keep the original image unchanged.

## 08 · Conclusion

4,530 sectors; 24 journal records; 2,664 valid archive sectors; 225 rejected; terminal stage 55.
