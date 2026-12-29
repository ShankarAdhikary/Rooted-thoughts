[Team ARMOUR](../../README.md) / [Forensics](../README.md) / 02.06

# Palimpsest Index

**250 points** · Sector carving and time-normalized journal reconstruction

## 01 · Problem

A recovered storage image contains a journal distributed across different media and a dependent archive.

## 02 · Given files

- [Palimpsest_Index.img](challenge/Palimpsest_Index.img) · 2,354,688 bytes

## 03 · Solution notes

1. The input consists of 512-byte sectors with several custom record signatures. Trailing CRC values allow corrupted records to be excluded.

2. Clock calibration identified constant offsets of +7,876 and +3,379 ticks for the two media. A 24-record journal was reconstructed by following its hash-linked headers back from the recorded terminal digest.

3. Payload fragments recorded on both media were paired using the corrected chronology and validated against each header digest. Decompressing the selected data produced the initial dispatch.

4. All 61 archive entries were reassembled. The first 60 contained two puzzle records each, with themes including routing, scheduling, timelines, matching and evidence repair. The terminal entry contained the final plaintext.

## 04 · Scripts and commands

[check_file.py](check_file.py) · Checks the input fingerprint and file structure.

```bash
python3 check_file.py
```

## 05 · Output

[Captured output](output.txt)

```text
Palimpsest_Index.img 2354688 bytes
SHA-256 f84cf7849233bcb907b483980a41e08a812039dce3aecc0a8101962955ba42be
First 16 bytes 50414c4d32002b781b8cce0b227706a9
512-byte units and remaining bytes (4599, 0)
```

## 06 · Flag

```text
BYPASS_CTF{palimpsest_index_3728eedc6adafdd0ff6359cb547e105e}
```

## 07 · Key takeaways

Clock normalization and hash-linked chronology help distinguish authentic events from reordered or corrupted storage fragments.

## 08 · Conclusion

24 linked journal records; 60 levels; 120 intermediate puzzle records; final entry 61.
