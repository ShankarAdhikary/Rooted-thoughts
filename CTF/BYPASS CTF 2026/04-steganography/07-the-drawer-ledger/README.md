[Team ARMOUR](../../README.md) / [Steganography](../README.md) / 04.07

# The Drawer Ledger

**150 points** · Indexed-color inspection, exact cover and Reed–Muller decoding

## 01 · Problem

An archive contains duplicate-colored filing labels that were shuffled during a blackout. Recover the uniquely valid selection from the conflicting inventory registers.

## 02 · Given files

- [The_Drawer_Ledger.png](challenge/The_Drawer_Ledger.png) · 1,522,378 bytes

## 03 · Solution notes

1. The 2304×2304 indexed PNG uses 256 palette entries but only 64 distinct RGB colors, each with four aliases. Converting to RGB prematurely would erase the distinction between indices that display the same color.

2. Across 8×8 tiles, co-occurring palette indices identify four consistent ink classes. A union-find partition separates all 256 indices into four groups of 64. The resulting tile representation exposes a 208×208 logical data matrix.

3. Known anchors and periodic rails constrain row and column symbol permutations. Restoring the order of the inner 192×192 matrix yields 9,216 bytes, including a DRWR container with a 4,713-byte JSON header and 256 nine-byte cell records.

4. The first mathematical layer involves three mutually orthogonal 16×16 Latin squares with candidate masks, irregular groups and coupled modular relations. Per-symbol matching reduces the search space. Algorithm X with Dancing Links selects disjoint placements and allows pairwise orthogonality to be checked across the 256 cells.

5. The next layer selects 16 cells covering every row, column, irregular group and Latin-square symbol exactly once. A 256-variable mixed-integer optimization model with 112 equality constraints yields the reported minimum cost of 467,324.

6. The last stage contains three corrupted views of a Reed–Muller RM(4,10) codeword. Registration and majority agreement remove view-specific errors. The code has length 1,024, dimension 386 and minimum distance 64; its unique-correction radius is 31 bits. The reported shared error count of 28 is inside this radius.

7. Majority-logic decoding reconstructs the Boolean function. The recovered coefficients pass the recorded consistency checks and identify the final puzzle result.

## 04 · Scripts and commands

[check_file.py](check_file.py) · Checks the input fingerprint and file structure.

```bash
python3 -m pip install Pillow
python3 check_file.py
```

## 05 · Output

[Captured output](output.txt)

```text
The_Drawer_Ledger.png 1522378 bytes
SHA-256 37a191b9c18f4c2edede297ff624b951aad3461a08671de3fc78f1e19e49b2bc
PNG (2304, 2304) P frames 1
Palette entries 256
Distinct RGB values 64
```

## 06 · Flag

```text
BYPASS_CTF{l457_5p00n_54v3d_c1v1l1z4710n}
```

## 07 · Key takeaways

For indexed images, examine palette indices before color conversion. Combine exact-cover checks and code-distance bounds to establish confidence in a recovered result.

## 08 · Conclusion

256 palette entries / 64 unique colors; four 64-entry groups; 9,216 logical payload bytes; three 16×16 Latin squares; optimal cost 467,324; 28 residual bit errors within the 31-bit correction radius.
