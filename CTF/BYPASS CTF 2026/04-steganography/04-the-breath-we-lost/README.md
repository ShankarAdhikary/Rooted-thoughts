[Team ARMOUR](../../README.md) / [Steganography](../README.md) / 04.04

# The Breath we lost

**100 points** · Multi-image least-significant-bit comparison

## 01 · Problem

Four fictional medical radiographs and a coded transmission remain in an abandoned ward. The clue suggests that the vocabulary is distributed across the images and not visible on any individual plate.

## 02 · Given files

- [The_Breath_We_Lost.zip](challenge/The_Breath_We_Lost.zip) · 3,183,939 bytes

## 03 · Solution notes

1. The archive contains four 1024×1024 RGB images, named Patient_01.png through Patient_04.png. The suggestion that tiny traces cancel motivates inspecting their low-order bit information instead of visible intensity alone.

2. At every pixel, the recorded analysis compares the least significant bits from all four plates using XOR. This removes mutually cancelling contributions and reveals a Quarantine Field Lexicon.

3. The recovered lexicon is a substitution alphabet for three-letter tokens. For example, bat maps to B, yak to Y, pin to P, ape to A, sun to S and rut to an underscore. Case and punctuation are meaningful.

4. Reading the 30 tokens in their original order reconstructs the flag. The decoded prefix and braces match the event’s expected flag syntax.

## 04 · Scripts and commands

[check_file.py](check_file.py) · Produces the combined bit plane as [lexicon.png](lexicon.png) for visual transcription.

```bash
python3 -m pip install Pillow numpy
python3 check_file.py
```

## 05 · Output

[Captured output](output.txt)

```text
The_Breath_We_Lost.zip 3183939 bytes
SHA-256 b8e3127cfb38152e3bf367811c5dc78ea6be3af0e69ebcb332a324146f1ae9aa
Members 5
Uncompressed bytes 3196711
Patient_01.png 800561
Patient_02.png 794010
Patient_03.png 802230
Patient_04.png 799505
SHA256SUMS.txt 405
Wrote lexicon.png (1024, 1024, 3)
```

![Recovered field lexicon](lexicon.png)

## 06 · Flag

```text
BYPASS_CTF{endure_and_survive}
```

## 07 · Key takeaways

A message can be split across multiple files. Preserve original pixel values and combine corresponding samples before interpreting the result.

## 08 · Conclusion

Four RGB radiographs; 30 decoded tokens; recovered lexicon; plaintext phrase endure_and_survive.
