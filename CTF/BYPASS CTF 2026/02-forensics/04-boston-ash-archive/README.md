[Team ARMOUR](../../README.md) / [Forensics](../README.md) / 02.04

# Boston Ash Archive

**150 points** · Multi-layer database and corrupted storage recovery

## 01 · Problem

A damaged SQLite archive includes sector fragments, overlapping revisions and a final sealed recorded record.

## 02 · Given files

- [Boston_Ash_Archive.sqlite](challenge/Boston_Ash_Archive.sqlite) · 675,840 bytes

## 03 · Solution notes

1. The first layer used calibration probes for sector addresses, physical byte arrangements and finite-field evaluation points. Invalid probes were rejected, and CRC-valid sector records were compared against their expected stripe hashes.

2. The archived solution rebuilt 234 stripes and decompressed the result into a 286,720-byte second SQLite database, whose SHA-256 digest matched.

3. A second calibration and journal-replay stage resolved 116 logical pages from conflicting revision histories. This yielded a third SQLite database of 131,072 bytes.

4. The third database contained a linked catalogue of 32 heterogeneous recovery objects covering parity, compression, allocation, codewords and record reconstruction. Their verified combination produced a 159,744-byte inner database.

5. The terminal archive consisted of 19 chained puzzle records and a twentieth entry containing the reported flag.

## 04 · Scripts and commands

[check_file.py](check_file.py) · Checks the input fingerprint and file structure.

```bash
python3 check_file.py
```

## 05 · Output

[Captured output](output.txt)

```text
Boston_Ash_Archive.sqlite 675840 bytes
SHA-256 99b9257ff91d8110ebb1dfcb8709574ee7705ffe945285e0a0bfec74f8fa2574
Integrity ok
Table address_probe
Table bus_probe
Table field_probe
Table sealed_evidence
Table sectors
Table stripe_hash
Table volume
```

## 06 · Flag

```text
BYPASS_CTF{c1nd3r5_c4nn07_8ury_7ru7h}
```

## 07 · Key takeaways

Recover storage in layers. Verify the integrity of each reconstructed volume before interpreting the next.

## 08 · Conclusion

234 stripes; 116 pages; 32 catalogue objects; multiple archive SHA-256 checks matched; terminal record 20.
