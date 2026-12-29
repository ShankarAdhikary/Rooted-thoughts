[Team ARMOUR](../../README.md) / [Steganography](../README.md) / 04.01

# The Ladder Tax

**150 points** · Animated PNG, finite-field tomography and constrained optimization

## 01 · Problem

A stack of faulty exposures from a Firefly survey contains a hidden route. The task is to reconstruct the survey and recover its final message.

## 02 · Given files

- [The_Ladder_Tax.png](challenge/The_Ladder_Tax.png) · 9,654,177 bytes

## 03 · Solution notes

1. The PNG is actually an animated PNG (APNG). Its 129 frames include one 960×960 reference frame, eight exposure frames and 120 projection frames. Examining differences rather than the visible picture distinguishes the encoded measurements from the cover image.

2. The eight exposure differences form an eight-dimensional Hadamard structure. Orthogonal unmixing separates eight binary planes. The first plane carries the survey instructions; the recorded record describes combining the remaining planes to recover two integrity-checked pieces of a JSON specification.

3. The scanline filter sequence supplies 250 anchor values for a 43×43 grid. Repeated projection frames provide redundant measurements. Majority agreement and conservation of total intensity repair damaged bins, while finite-field Radon moment relationships identify their shuffled slopes.

4. Four missing views are recovered using the anchor constraints and a full-rank linear system with 254 equations and 172 unknowns. The reconstructed grid has 1,849 cells and a reported zero residual.

5. A constrained path puzzle then requires four rightward and six downward three-cell ladders, 22 turns and a stamp residue of 5 modulo 11. Dynamic programming tracks both position and accumulated constraints, giving recorded objective values of 237 and 31,603.

## 04 · Scripts and commands

[check_file.py](check_file.py) · Checks the input fingerprint and file structure.

```bash
python3 -m pip install Pillow
python3 check_file.py
```

## 05 · Output

[Captured output](output.txt)

```text
The_Ladder_Tax.png 9654177 bytes
SHA-256 d400796f711da660f73b3187fa5ed9963dd17193204fece56702d0e1693ce8e3
PNG (960, 960) RGB frames 129
```

## 06 · Flag

```text
BYPASS_CTF{gr4v17y_h45_n0_jur15d1c710n}
```

## 07 · Key takeaways

A visible image can be only one layer of a challenge. Frame differencing, redundant measurements and independent checks make complex reconstructions tractable.

## 08 · Conclusion

129 APNG frames; 250 anchors; projection total 58,551; 1,849 reconstructed cells; missing slopes 9, 17, 25 and 36; path objective (237, 31,603); 34 consistent modular observations.
