[Team ARMOUR](../../README.md) / [Cryptography](../README.md) / 01.03

# Ferrite Cathedral

**250 points** · Noisy polynomial data and chained mathematical puzzles

## 01 · Problem

An instrument called FC9 survived alongside a long research transcript. Its bench log contains conflicting readings, and the archive uses different units for records, individual puzzles and the closing message.

## 02 · Given files

- [Ferrite_Cathedral.json](challenge/Ferrite_Cathedral.json) · 1,490,447 bytes

## 03 · Technical overview

1. **The damaged bench log** Fifteen of eighteen observations agreed. That leaves three inconsistent readings, or one sixth of the log. The distinction matters because a complete file can still contain measurements that disagree with one another.

2. **Three levels of evidence** The opening dispatch was 57 bytes long and passed a recorded CRC32 check. That check concerns accidental corruption in the dispatch. The archive then lists 60 paired records. Counting both puzzles on every record gives 120 tasks, while the final message occupies a separate record.

## 04 · Scripts and commands

[check_file.py](check_file.py) · Checks the original file size and SHA-256 fingerprint.

```bash
python3 check_file.py
```

## 05 · Output

[Captured output](output.txt)

```text
Ferrite_Cathedral.json 1490447 bytes
SHA-256 a707fe2ae8fe0f320700f301538ea60493ea52b2f120f6caf240764aff2da869
```

## 06 · Flag

```text
BYPASS_CTF{ferrite_cathedral_37dce52831380bc71f42511bdab8c12c}
```

## 07 · Key takeaways

Redundancy and exact finite-field arithmetic are valuable when recovering information from noisy measurements.

## 08 · Conclusion

Record 61 contains the closing message. It contributes one archive entry and zero additional puzzle pairs. This accounts for the apparently different totals of 60 records, 61 entries and 120 tasks.
