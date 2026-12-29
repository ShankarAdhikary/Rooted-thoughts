[Team ARMOUR](../../README.md) / [Pwn](../README.md) / 09.02

# Obelisk

**100 points** · Type consistency

## 01 · Problem

A command-driven binary manages several kinds of objects. Its record metadata determines which interpretation of storage is valid.

## 02 · Given files

- [obelisk-handout.tar.gz](challenge/obelisk-handout.tar.gz) · 1,072,961 bytes

## 03 · Technical overview

1. Write down the expected type and size associated with each object kind. The same bytes have different meanings under different layouts.

2. The recorded failure involved a mismatch between the object’s actual type and the interpretation selected by the program. A size check cannot establish the identity of the object by itself.

3. A defensive test should reject mismatched object kinds before any field access and verify that a rejected operation leaves the record unchanged.

## 04 · Scripts and commands

[check_file.py](check_file.py) · Checks the input fingerprint and file structure.

```bash
python3 check_file.py
```

## 05 · Output

[Captured output](output.txt)

```text
obelisk-handout.tar.gz 1072961 bytes
SHA-256 843ba72eeb1101485d5a5c0e4d79592b567556f1e8c33c934cf23bd4c3b677a3
Regular files 4
```

## 06 · Flag

```text
BYPASS_CTF{0b3l1sk_c00k13_typ3_c0nfus10n_4bf63c49}
```

## 07 · Key takeaways

Keep type metadata under the same ownership as the object it describes.

## 08 · Conclusion

Type consistency and valid bounds are separate invariants in this design.
