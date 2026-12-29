[Team ARMOUR](../../README.md) / [Miscellaneous](../README.md) / 05.07

# Butter+Flyyy

**150 points** · Image-strip reconstruction and pixel analysis

## 01 · Problem

Five fragments of a photograph each represent one word. Recover the intended sentence and reassemble the image before interpreting its concealed data.

## 02 · Given files

- [butterflyy.zip](challenge/butterflyy.zip) · 1,323,277 bytes

## 03 · Solution notes

1. The nested ZIP contains five vertical PNG strips, all 756 pixels high. Their widths total 1,344 pixels. The filenames i, am, a, good and boy suggest a grammatically coherent ordering: I am a good boy.

2. Check the proposed ordering against the picture itself. For each pair of adjacent strips, compare the rightmost RGB column of the left strip with the leftmost column of the next strip using the mean absolute difference. This gives independent numerical evidence of continuity.

3. The recorded boundary scores along the intended ordering are approximately 3.40, 2.42, 2.92 and 2.76, much smaller than those for incorrect neighbors. Assemble the five strips horizontally into one 1,344×756 RGB image.

4. The pixel representation must be interpreted after reassembly: reading separate strips changes the row-major ordering. The analysis examines the least-significant bits in RGB order and groups them into bytes, finding a flag-shaped plaintext at byte offset 151,302.

## 04 · Scripts and commands

[check_file.py](check_file.py) · Joins the strips, measures all four seams and extracts the embedded text.

```bash
python3 -m pip install Pillow numpy
python3 check_file.py
```

## 05 · Output

[Captured output](output.txt)

```text
butterflyy.zip 1323277 bytes
SHA-256 a599fc972f4411d53637cce5f8e491f03b229a1fe082cd2b1d6254b99f747931
Members 5
Uncompressed bytes 1321819
handout/a.png 268101
handout/am.png 238292
handout/boy.png 300766
handout/good.png 231669
handout/i.png 282991
Seam 3.40
Seam 2.42
Seam 2.92
Seam 2.76
Byte offset 151302
BYPASS_CTF{YOu_GOt_FlaG}
```

## 06 · Flag

```text
BYPASS_CTF{YOu_GOt_FlaG}
```

## 07 · Key takeaways

Use independent checks for image registration and preserve pixel order. Subtle changes in representation can invalidate a reconstruction even when the picture looks correct.

## 08 · Conclusion

Five strips; image size 1,344×756; expected flag byte offset 151,302.
