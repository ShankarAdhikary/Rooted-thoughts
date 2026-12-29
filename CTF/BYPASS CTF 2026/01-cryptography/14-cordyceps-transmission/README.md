[Team ARMOUR](../../README.md) / [Cryptography](../README.md) / 01.14

# Cordyceps Transmission

**150 points** · Error-correcting codes and multi-stage recovery

## 01 · Problem

A damaged communications tape holds eleven outer records. The formats vary across the tape, reflecting different ways of storing redundant information and representing messages.

## 02 · Given files

- [Cordyceps_Transmission.dat](challenge/Cordyceps_Transmission.dat) · 92,750 bytes

## 03 · Technical overview

1. **What redundancy contributes** Some recorded formats add check information so that damaged symbols can be detected or corrected. Other formats, such as Huffman coding, represent common symbols compactly. These roles differ, so treating every named format as an error-correcting code would misdescribe the tape.

2. **Two checkpoints on different objects** The recorded inner archive measured 109,567 bytes and matched its SHA-256 digest. A later 57-byte dispatch passed a CRC32 check. These measurements apply to two distinct objects. Neither size is the length of the complete tape file supplied in the companion folder.

## 04 · Scripts and commands

[check_file.py](check_file.py) · Checks the original file size and SHA-256 fingerprint.

```bash
python3 check_file.py
```

## 05 · Output

[Captured output](output.txt)

```text
Cordyceps_Transmission.dat 92750 bytes
SHA-256 dafaaae2b004bd3dcc96d51dfd0cd4024f91f1c396da9a01d27e98538664d135
```

## 06 · Flag

```text
BYPASS_CTF{4_wh15p3r_5urv1v3d_7h3_5p0r35}
```

## 07 · Key takeaways

Choose error-correction techniques according to the structure of the code and validate recovery with independent integrity information.

## 08 · Conclusion

The final sequence contains 19 records with two tasks each. Those 38 tasks precede terminal record 20, where the final message was recorded. The outer count of eleven refers to the original tape structure.
