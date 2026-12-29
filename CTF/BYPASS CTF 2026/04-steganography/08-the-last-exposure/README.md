[Team ARMOUR](../../README.md) / [Steganography](../README.md) / 04.08

# The Last Exposure

**100 points** · Lossless video frame comparison and integrity-chain verification

## 01 · Problem

A fictional security camera has retained forty seconds of footage containing fragmented records and decoys. Recover the authentic message from differences between repeated exposures.

## 02 · Given files

- [The_Last_Exposure.zip](challenge/The_Last_Exposure.zip) · 77,310,243 bytes

## 03 · Solution notes

1. The nested ZIP holds footage.avi, with 960 uncompressed 480×270 grayscale frames at 24 fps. Raw frame inspection avoids introducing compression artifacts that could obscure very small intensity changes.

2. The opening and closing slates explain the challenge format: exposures with identical CAP-ID values correspond to the same scene, the chain begins with tag 9f07be62, ends with tag 61c61436, and contains five genuine records.

3. The solution groups corridor frames by matching CAP-ID regions and identifies 20 duplicate pairs. Signed pixel differences isolate a subtle +4 brightness overlay that is difficult to see in an individual frame.

4. Each exposed record supplies SEQ, PREV, NEXT and DATA fields. Fifteen are decoys. Checking the reported sequence numbers and truncated SHA-256 relationships identifies a five-part chain that starts and ends at the slate values.

5. Joining the DATA fields in sequence yields the recorded flag. The concluding tag matches the audit slate, providing a stronger verification criterion than the presence of a plausible flag-looking string.

## 04 · Scripts and commands

[exposure.py](exposure.py) · Pair frames by the display bitmap, export the difference sheet and validate the five manually transcribed fragments against their SHA-256 tags.

```bash
python3 -m pip install Pillow numpy
python3 exposure.py
```

[File check](check_file.py) · [Input fingerprint](output.txt)

## 05 · Output

[Run log](run.txt)

```text
CAP-ID pairs: 20
Record 01 verified: 693a93d0
Record 02 verified: 84437af6
Record 03 verified: 8238ab5a
Record 04 verified: d52a77bc
Record 05 verified: 61c61436
BYPASS_CTF{th3_c4m3r4_n3v3r_bl1nk3d}
```

[Inspect all 20 frame differences](overlays.png)

## 06 · Flag

```text
BYPASS_CTF{th3_c4m3r4_n3v3r_bl1nk3d}
```

## 07 · Key takeaways

Use lossless image data, compare like-for-like samples, and validate reordered records against independent integrity information.

## 08 · Conclusion

960 frames / 40 seconds; 20 duplicate exposure pairs; 5 authentic records and 15 decoys; final tag 61c61436.
