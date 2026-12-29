[Team ARMOUR](../../README.md) / [OSINT](../README.md) / 06.02

# Sable Waypoint

**200 points** · Map registration, distance consistency and encoded dispatch

## 01 · Problem

A lost Firefly lookout left a survey. Match the survey plates to the atlas and recover the message stored in the image.

## 02 · Given files

- [Sable_Waypoint.png](challenge/Sable_Waypoint.png) · 1,335,404 bytes

## 03 · Solution notes

1. Compare the geometry of the six survey plates against the atlas. Distances and relative positions supply more reliable matching clues than visual resemblance alone.

2. The analysis checks the redundant measurements and finds 14 valid distances. The AF reading is inconsistent: the listed value is 5233, while the reconstructed distance is 5096.

3. Read the numbered cells in order. The decoded Base32 text is a dispatch identifier. Keep it separate from the final submission string.

## 04 · Scripts and commands

[check_file.py](check_file.py) · Checks the image and calculates the difference between the two recorded AF distances.

```bash
python3 -m pip install Pillow
python3 check_file.py
```

## 05 · Output

[Captured output](output.txt)

```text
Sable_Waypoint.png 1335404 bytes
SHA-256 d17d88c6272a1f9e4b23a4f56000b9afc782bc604d3ee38a95d9933f14b427d4
PNG (1910, 1280) RGB frames 1
AF discrepancy 137
```

## 06 · Flag

```text
BYPASS_CTF{sable_waypoint_8b7d50e9025cd3bed12be7d41c92d9e6}
```

## 07 · Key takeaways

Use redundant distances to isolate a bad survey reading. Preserve intermediate dispatch identifiers separately.

## 08 · Conclusion

The distance discrepancy is 137 units. Fourteen other distances agree with the reconstructed survey.
