[Team ARMOUR](../../README.md) / [Cryptography](../README.md) / 01.09

# The Shifting Transmission

**150 points** · Reassembling a rotating substitution grid

## 01 · Problem

A 65-second Motion JPEG video shows a sequence of still slides. Among them are incomplete views of a changing five-by-five symbol grid. Two of the ten candidate plates are damaged.

## 02 · Given files

- [The_Shifting_Transmission.avi](challenge/The_Shifting_Transmission.avi) · 45,707,214 bytes

## 03 · Technical overview

1. **Frames, slides and plates** The video runs at 12 frames per second. That gives 780 frame positions across the recording, but the content consists of only 15 static slides. Ten slides supply candidate plates. The remaining material belongs to the presentation around the puzzle.

2. **What the grid measures** A five-by-five grid contains 25 positions. The recorded result describes eight consistent plates covering all 25 positions, with two plates excluded. Coverage refers to agreement across the entire grid. It does not require every individual view to show all 25 cells.

## 04 · Scripts and commands

[check_file.py](check_file.py) · Checks the original file size and SHA-256 fingerprint.

```bash
python3 check_file.py
```

## 05 · Output

[Captured output](output.txt)

```text
The_Shifting_Transmission.avi 45707214 bytes
SHA-256 b1279aa80cfa5fa84c5fad9c43d9c867434d29825e8190733337f7d43d11f1a9
```

## 06 · Flag

```text
BYPASS_CTF{ashes_remember_every_footstep_through_the_snow}
```

## 07 · Key takeaways

Constraint satisfaction and consistent orientation tracking are effective techniques for classical cipher puzzles.

## 08 · Conclusion

The seven words in the closing line contain 40 letters. The submission preserves the word boundaries with underscores.
