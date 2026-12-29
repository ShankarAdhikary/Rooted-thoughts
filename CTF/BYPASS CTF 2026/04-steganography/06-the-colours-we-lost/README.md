[Team ARMOUR](../../README.md) / [Steganography](../README.md) / 04.06

# The Colours We Lost

**150 points** · RGB-channel inspection and location-word puzzle

## 01 · Problem

A visually monochrome photograph contains three words, one per color channel. The original instructions require RGB order and a coordinate answer rounded to exactly three decimal places.

## 02 · Given files

- [The_Colours_We_Lost.png](challenge/The_Colours_We_Lost.png) · 1,296,425 bytes

## 03 · Solution notes

1. The apparent grayscale image is stored as an RGB PNG. A genuinely grayscale pixel represented in RGB normally has identical red, green and blue sample values.

2. The analysis detects small, one-unit channel differences concentrated in the dark region of the image. Inspecting the least significant planes separately isolates three words.

3. The red plane reads IRONIC, the green plane reads PARTIES and the blue plane reads SOGGY. The clue fixes their order as ironic.parties.soggy, a three-word geographic address.

4. The map reading identifies the resulting location as the AIT campus in Pune and records the coordinate pair 18.606929, 73.8751. Rounding to three decimal places produces the required flag.

## 04 · Scripts and commands

[check_file.py](check_file.py) · Exports the [red](R.png), [green](G.png) and [blue](B.png) planes. Rounding uses the recorded coordinates.

```bash
python3 -m pip install Pillow
python3 check_file.py
```

## 05 · Output

[Captured output](output.txt)

```text
The_Colours_We_Lost.png 1296425 bytes
SHA-256 cc42e8b7330239356e7f82677299c56a7f30374e17459e738596848700d7d3da
PNG (1920, 1080) RGB frames 1
Wrote R.png
Wrote G.png
Wrote B.png
Rounded location: 18.607,73.875
```

## 06 · Flag

```text
BYPASS_CTF{18.607,73.875}
```

## 07 · Key takeaways

Visual appearance is not proof of a file’s color representation. Inspect individual channels before concluding that an image contains no color information.

## 08 · Conclusion

R = IRONIC; G = PARTIES; B = SOGGY; recorded coordinates 18.606929, 73.8751; rounded result 18.607, 73.875.
