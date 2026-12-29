[Team ARMOUR](../../README.md) / [Cryptography](../README.md) / 01.16

# The Broken Compass

**150 points** · Fleissner turning grille reconstruction

## 01 · Problem

The Broken Compass presents seven fragments of a stencil and three square grids. The fragments carry edge labels and internal seams. A copper rivet marks a fixed orientation on the assembled object.

## 02 · Given files

- [The_Broken_Compass.html](challenge/The_Broken_Compass.html) · 44,815 bytes

## 03 · Technical overview

1. **What the dimensions tell us** A 20-by-20 square has 400 cells. The recorded record lists 100 apertures, so one quarter of the finished stencil is open. The 25 repaired cells form a separate count of damage. They are already part of the 400-cell square.

2. **Three transmissions** The puzzle names the transmissions EMBER, QUARRY and CACHE. Each contributes instructions about the compass, reading order or orientation. Keeping their labels attached to the respective grids avoids confusing a transmission name with a word from the final message.

## 04 · Scripts and commands

[check_file.py](check_file.py) · Checks the original file size and SHA-256 fingerprint.

```bash
python3 check_file.py
```

## 05 · Output

[Captured output](output.txt)

```text
The_Broken_Compass.html 44815 bytes
SHA-256 f0318fd7c81870f2201c7e9cc7059b0d39583ae01d375b7403222d9c69b498e9
```

## 06 · Flag

```text
BYPASS_CTF{IT_WAS_TURNING_GRILLE_CIPHER_007}
```

## 07 · Key takeaways

Group symmetry and exact-cover constraints can turn a seemingly physical puzzle into a manageable classical-cipher problem.

## 08 · Conclusion

The closing message presents four labelled word strips alongside decoys. The recorded phrase identifies a turning grille cipher and ends with the three-character suffix 007. Retaining the leading zeroes matters when quoting the flag.
