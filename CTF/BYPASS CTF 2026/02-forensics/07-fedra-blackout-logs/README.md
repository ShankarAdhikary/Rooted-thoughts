[Team ARMOUR](../../README.md) / [Forensics](../README.md) / 02.07

# FEDRA Blackout Logs

**150 points** · Damaged sector storage and parity recovery

## 01 · Problem

A partially unreadable storage device includes overlapping sector copies and a damaged checkpoint tree.

## 02 · Given files

- [FEDRA_Blackout_Logs.img](challenge/FEDRA_Blackout_Logs.img) · 1,440,317 bytes

## 03 · Solution notes

1. The custom BLKCAP7 image uses a metadata header and 1,040-byte sector records. All 57 address-calibration pairs agreed with the recovered mapping; CRC filtering retained 1,383 valid records.

2. The committed checkpoint tree identified 205 ordered extents. Each extent had five data lanes plus one parity lane, with exactly one data lane missing. XOR parity reconstruction restored each extent and all 205 expected digests matched.

3. The decompressed inner volume contained 2,076 sectors. Thirty calibration records established two media-clock offsets; 24 hash-linked journal records then permitted the correct split payloads to be identified.

4. The final 17-entry archive contained 32 intermediate puzzles spanning storage repair, record carving, timelines and algebra. Its terminal record contained the recovered flag.

## 04 · Scripts and commands

[check_file.py](check_file.py) · Checks the input fingerprint and file structure.

```bash
python3 check_file.py
```

## 05 · Output

[Captured output](output.txt)

```text
FEDRA_Blackout_Logs.img 1440317 bytes
SHA-256 ca764f0235df5538c94a37b7617dc462aa41fc6ea4d293c319a70f68d24525b8
First 16 bytes 424c4b4341503700bd07000067050000
512-byte units and remaining bytes (2813, 61)
```

## 06 · Flag

```text
BYPASS_CTF{7h3_c17y_n3v3r_w0k3}
```

## 07 · Key takeaways

Parity can recover a missing lane when redundancy is intact. A checkpoint tree can identify the authoritative revision rather than merely the newest sector.

## 08 · Conclusion

57/57 calibration pairs; 1,383 CRC-valid sectors; 205/205 extent hashes; 17 archive entries.
