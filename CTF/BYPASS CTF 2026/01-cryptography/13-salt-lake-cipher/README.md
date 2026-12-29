[Team ARMOUR](../../README.md) / [Cryptography](../README.md) / 01.13

# Salt Lake Cipher

**150 points** · Three-stage laboratory notebook

## 01 · Problem

A laboratory notebook contains a sequence of 44 experiments and a second archive with its own numbering. The final page of the experiment series marks the transition into the inner collection.

## 02 · Given files

- [Salt_Lake_Cipher.json](challenge/Salt_Lake_Cipher.json) · 133,408 bytes

## 03 · Technical overview

1. **Two numbering systems** The experiment labels run from A01 through A44. Inside the archive, numbering starts again. An entry described only as “19” is therefore ambiguous unless the surrounding notes identify the collection it belongs to.

2. **What a folio represents** The inner collection has 18 folios with two puzzles per folio. That accounts for 36 tasks. The folios cover different mathematical subjects, but the unit of progress remains a pair. A completed first task on a folio does not by itself count as a completed folio.

## 04 · Scripts and commands

[check_file.py](check_file.py) · Checks the original file size and SHA-256 fingerprint.

```bash
python3 check_file.py
```

## 05 · Output

[Captured output](output.txt)

```text
Salt_Lake_Cipher.json 133408 bytes
SHA-256 6d763fbb8dde4542ad5658e7a4956684e97a8c3539b2a3b68ca271ae8be7e188
```

## 06 · Flag

```text
BYPASS_CTF{7h3_7ru7h_5urv1v35_7h3_f1r3}
```

## 07 · Key takeaways

Break long puzzle chains into independently verifiable stages and retain checkpoints.

## 08 · Conclusion

The recorded record includes a matching SHA-256 digest for the archive and completion of all 36 inner tasks. The closing message appears at inner entry 19. It follows the 18 paired folios and does not add another pair.
