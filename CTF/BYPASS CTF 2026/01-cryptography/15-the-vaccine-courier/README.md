[Team ARMOUR](../../README.md) / [Cryptography](../README.md) / 01.15

# The Vaccine Courier

**100 points** · Five code families and twenty-two notebook pages

## 01 · Problem

A courier’s medical dispatch arrived in a binary container marked VAC4. Its header describes the size of the enclosed payload, and the payload contains five outer code blocks followed by a notebook.

## 02 · Given files

- [The_Vaccine_Courier.dat](challenge/The_Vaccine_Courier.dat) · 139,188 bytes

## 03 · Technical overview

1. **Accounting for the header** The complete file measures 139,188 bytes. The header occupies eight bytes, leaving 139,180 bytes for the payload. This agrees with the declared length. The eight-byte difference is expected and gives no indication that the dispatch was cut short.

2. **Five families of records** The outer layer includes extended Hamming, Reed–Muller, linear block, convolutional and Reed–Solomon records. The file groups them together, but they use different definitions of a symbol or block. A count of five records describes the container layout, not the number of individual damaged symbols.

## 04 · Scripts and commands

[check_file.py](check_file.py) · Checks the original file size and SHA-256 fingerprint.

```bash
python3 check_file.py
```

## 05 · Output

[Captured output](output.txt)

```text
The_Vaccine_Courier.dat 139188 bytes
SHA-256 f7026dae470ed5785b440784f5006bba509e5efbbd1a07eff692bc85f49420c6
```

## 06 · Flag

```text
BYPASS_CTF{50m3wh3r3_83y0nd_7h3_w4ll}
```

## 07 · Key takeaways

Error-correcting codes exploit deliberate redundancy. Choosing the right decoding model is more important than trying unrelated algorithms.

## 08 · Conclusion

The notebook has 22 pages with individual SHA-256 checks. The recorded record identifies the last page as the final plaintext. A correct container length and the page-level checks cover separate parts of the evidence.
