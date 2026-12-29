[Team ARMOUR](../../README.md) / [Pwn](../README.md) / 09.01

# Reliquary

**150 points** · Object lifetime

## 01 · Problem

A binary challenge models the lifetime of records stored in a managed collection. The central question is what happens to references when an entry is retired.

## 02 · Given files

- [reliquary.tar.gz](challenge/reliquary.tar.gz) · 1,072,094 bytes

## 03 · Technical overview

1. Document the permitted states of a slot and the owner of its backing storage. Distinguish an allocated entry from a reference that merely retains an old identifier.

2. The recorded defect involved a stale reference after release. Reusing the same storage for another record changes the object associated with that address.

3. A regression test should retire an entry, allocate a replacement and confirm that the retired identifier stays invalid. Run that test under a memory sanitizer in a development build.

## 04 · Scripts and commands

[check_file.py](check_file.py) · Checks the input fingerprint and file structure.

```bash
python3 check_file.py
```

## 05 · Output

[Captured output](output.txt)

```text
reliquary.tar.gz 1072094 bytes
SHA-256 9929634dc20e877f1e75985902fe7f99d383a1a9661adce2e6cf9f7093b31775
Regular files 3
```

## 06 · Flag

```text
BYPASS_CTF{sl4b_uaf_d3r1v3d_l34ks_orw_345b817a}
```

## 07 · Key takeaways

Invalidate all aliases on release and include a generation in reusable handles.

## 08 · Conclusion

The lifetime of the handle must follow the lifetime of its object.
