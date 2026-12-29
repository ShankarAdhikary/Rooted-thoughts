[Team ARMOUR](../../README.md) / [Cryptography](../README.md) / 01.08

# The Last Ration

**200 points** · Projective correspondences and modular receipt reconstruction

## 01 · Problem

Three dispatchers kept ration ledgers for the same settlement. Each used a different local labelling system. The challenge asks whether the apparently different receipts describe one common inventory.

## 02 · Given files

- [the_last_ration.zip](challenge/the_last_ration.zip) · 57,667 bytes

## 03 · Technical overview

1. **Tickets versus receipts** The three ledgers have 64 tickets in common. Each dispatcher supplied 26 receipt observations. A receipt can describe multiple tickets, so the number of observations need not equal the number of tickets.

2. **What complete coverage means** Three sets of 26 observations give 78 recorded relationships. All 78 were marked consistent. That figure measures agreement with the receipts. It does not imply that the settlement issued exactly 78 individual rations.

## 04 · Scripts and commands

[check_file.py](check_file.py) · Checks the original file size and SHA-256 fingerprint.

```bash
python3 check_file.py
```

## 05 · Output

[Captured output](output.txt)

```text
the_last_ration.zip 57667 bytes
SHA-256 ba2110aa2275e06dd0b09e51360ac87524d0a20f50445037604da16a3d921f4e
```

## 06 · Flag

```text
BYPASS{the_last_ration_off_western_avenue_8d168f7023313690cb5ae2066e48d87c}
```

## 07 · Key takeaways

Projective invariants can match records with different coordinate systems, and multiple independent constraints can resolve ambiguity.

## 08 · Conclusion

The recorded result also includes a matching HMAC-SHA256 tag for the final message. This is a separate check from receipt agreement. The recorded flag uses BYPASS rather than the longer prefix found in most entries.
