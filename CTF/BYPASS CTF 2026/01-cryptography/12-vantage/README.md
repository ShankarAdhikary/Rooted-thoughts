[Team ARMOUR](../../README.md) / [Cryptography](../README.md) / 01.12

# VANTAGE

**200 points** · The role of nonlinearity in block ciphers

## 01 · Problem

VANTAGE pairs a Python implementation with a text file containing a sample transmission. The design operates on 128-bit blocks and uses ten rounds. The transmission includes a public header.

## 02 · Given files

- [cipher.py](challenge/cipher.py) · 2,577 bytes
- [output.txt](challenge/output.txt) · 297 bytes

## 03 · Technical overview

1. **Two files with different roles** The Python file describes the transformation. The text file preserves one example of its output. Their separate fingerprints let a reader check which implementation and which sample belong together without running the program.

2. **Understanding the byte counts** A 128-bit block occupies 16 bytes. The recorded transmission contains 76 bytes, which accounts for four complete blocks and a further 12 bytes. The text file itself is longer because it stores a printable representation and formatting. Its size should not be used as the message length.

## 04 · Scripts and commands

[check_file.py](check_file.py) · Checks the original file size and SHA-256 fingerprint.

```bash
python3 check_file.py
```

## 05 · Output

[Captured output](output.txt)

```text
cipher.py 2577 bytes
SHA-256 ef440617c8ff22fd45478bd3f72d97a6dfb85486b3aca8bba99cd11e73652403
output.txt 297 bytes
SHA-256 f810aa4168cb786a12a69538331199283ef2b8b2e3d4d4d48a7abcc08e238076
```

## 06 · Flag

```text
BYPASS_CTF{4ff1n3_c1ph3r_f4k3_sb0x_l1n34r_br34k_129_qu3r13s}
```

## 07 · Key takeaways

Multiple rounds cannot repair a fundamentally linear design. Prefer well-reviewed standard cipher constructions rather than custom block ciphers.

## 08 · Conclusion

The recorded result concerns the content of one fixed transmission. It makes no claim that the master key was recovered. The distinction matters because a readable sample and possession of a reusable key are different outcomes.
