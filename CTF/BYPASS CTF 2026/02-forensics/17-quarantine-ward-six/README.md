[Team ARMOUR](../../README.md) / [Forensics](../README.md) / 02.17

# Quarantine Ward Six

**100 points** · SQLite revision history and committed-state validation

## 01 · Problem

A synthetic patient-register database contains corrupted patches and competing state histories.

## 02 · Given files

- [Quarantine_Ward_Six.sqlite](challenge/Quarantine_Ward_Six.sqlite) · 282,624 bytes

## 03 · Solution notes

1. The SQLite database contains tables for notes, patient revisions, committed terminal digests and a sealed notebook. Later generations can include uncommitted branches, so choosing the maximum revision number alone is unreliable.

2. The analysis first checked row-level CRC values. Committed terminal digests selected the authoritative branch of each of the 31 synthetic patient histories.

3. Replaying the selected branches chronologically and checking the intermediate SHA-256 values established consistency between successive records. The final reconstructed register supplied the starting value for the notebook.

4. The notebook contained 22 pages. The documented result reports completion of the final page; an earlier independent conversation had only reached an intermediate checkpoint, so the final recorded result is not newly verified.

## 04 · Scripts and commands

[check_file.py](check_file.py) · Checks the input fingerprint and file structure.

```bash
python3 check_file.py
```

## 05 · Output

[Captured output](output.txt)

```text
Quarantine_Ward_Six.sqlite 282624 bytes
SHA-256 791f09c620fab477a036c83924e83167295ed824c31643f58db01a708ee61314
Integrity ok
Table commits
Table note
Table patient
Table sealed_notes
```

## 06 · Flag

```text
BYPASS_CTF{7h3_d00r5_cl053d_47_d4wn}
```

## 07 · Key takeaways

A forensic investigation should distinguish committed states from abandoned or divergent revisions and preserve chain integrity.

## 08 · Conclusion

31 committed histories; 22 notebook pages; reported terminal result.
