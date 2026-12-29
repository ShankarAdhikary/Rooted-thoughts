[Team ARMOUR](../../README.md) / [Cryptography](../README.md) / 01.10

# Firefly Archive

**200 points** · Finite-field algebraic geometry and moment reconstruction

## 01 · Problem

Two Firefly archives, Vellum and Glass, describe a mutation using different coordinate charts. A row in one record can look unfamiliar in the other even when both refer to the same underlying point.

## 02 · Given files

- [firefly-archive.zip](challenge/firefly-archive.zip) · 8,799 bytes

## 03 · Technical overview

1. **Why two charts matter** Coordinates depend on the reference system that produced them. A useful analogy is a city map with two different origins. A building can acquire a new pair of coordinates without moving. The archive presents this problem for mathematical observations rather than street addresses.

2. **Counting the records** Each archive describes 21 points. That gives 42 descriptions across both files, covering 21 paired locations. The recorded result records one consistent alignment among 48 possibilities. This uniqueness claim is limited to the alternatives permitted by the puzzle.

## 04 · Scripts and commands

[check_file.py](check_file.py) · Checks the original file size and SHA-256 fingerprint.

```bash
python3 check_file.py
```

## 05 · Output

[Captured output](output.txt)

```text
firefly-archive.zip 8799 bytes
SHA-256 ee0635b8611ddc80c011ca1e69eb2efab42229311f647c6f236d70adbdd50ecc
```

## 06 · Flag

```text
BYPASS_CTF{second_order_descent_7497eb5d25611640406119fd7a02f154}
```

## 07 · Key takeaways

Moment matrices and geometric invariants can expose relationships between two mathematical representations of the same dataset.

## 08 · Conclusion

The paired descriptions contained second-order data associated with each point. The final comparison produced a message with a reported matching authentication tag. The alignment and tag address different questions about the correspondence and the resulting message.
