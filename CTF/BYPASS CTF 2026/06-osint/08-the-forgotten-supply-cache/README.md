[Team ARMOUR](../../README.md) / [OSINT](../README.md) / 06.08

# The Forgotten Supply Cache

**150 points** · Public storefront identification and map alignment

## 01 · Problem

A surveillance-style challenge image shows a storefront with its sign obscured. The objective is to identify the public store directly opposite it and normalize its name for the flag.

## 02 · Given files

- [surveillance_frame_09.png](challenge/surveillance_frame_09.png) · 1,091,457 bytes

## 03 · Solution notes

1. Inspect the full 1920×543 RGB panorama rather than relying on the obscured sign alone. The analysis identifies New York City from recognizable public street features, a subway entrance, storefront signage and the Church Street street blade.

2. The door number 44 and the neighboring Pret A Manger storefront help narrow the reference location. In the puzzle image, the reflection of the shop sign on a vehicle roof contains additional legible lettering. The archived crop records the name SALAD BOX.

3. The recorded map comparison associates the reference store with 44 Park Place in Lower Manhattan. This is a public commercial landmark; no personal identity is involved.

4. A Street View camera’s heading does not necessarily coincide with the perpendicular to a storefront. The trace reports that an apparent opposite-facing view led to The UPS Store, a misleading candidate.

5. The saved evidence compares the storefronts in an overhead map and a street-level view. The resulting directly opposite commercial storefront is 7-Eleven.

6. Normalize the public store name as required by the challenge: lowercase and underscore-separated, giving 7_eleven. The archived write-up reports acceptance of that flag. The live map lookup has not been repeated during preparation.

## 04 · Scripts and commands

[check_file.py](check_file.py) · Checks the input fingerprint and file structure.

```bash
python3 -m pip install Pillow
python3 check_file.py
```

## 05 · Output

[Captured output](output.txt)

```text
surveillance_frame_09.png 1091457 bytes
SHA-256 fe7e14001f1fb2fc96451ce5ce17ec5b25b10ec145d864d922afe5bbe20854f6
PNG (1920, 543) RGB frames 1
```

## 06 · Flag

```text
BYPASS_CTF{7_eleven}
```

## 07 · Key takeaways

Use several independent public landmarks and check map geometry instead of treating camera heading alone as proof of spatial alignment.

## 08 · Conclusion

1920×543 RGB PNG; public-store reference: Salad Box; opposite store identified as 7-Eleven.
