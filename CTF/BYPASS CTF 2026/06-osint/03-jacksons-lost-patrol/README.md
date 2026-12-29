[Team ARMOUR](../../README.md) / [OSINT](../README.md) / 06.03

# Jackson's Lost Patrol

**150 points** · Fragmented survey evidence and nested archive recovery

## 01 · Problem

Reconstruct the lost patrol’s observations and identify the message preserved in the challenge data.

## 02 · Given files

[Jacksons_Lost_Patrol.png](challenge/Jacksons_Lost_Patrol.png) · 301,455 bytes

## 03 · Solution notes

1. Open the original PNG with its metadata intact. The visible canvas is only 186 × 31 pixels. Its `Survey` field describes six square panels and five anchor colors.
2. Each panel has nine observations, for 54 in total. Each observation covers a 5 × 5 region and may be rotated or reflected. The survey permits up to two cell discrepancies.
3. A separate `caPT` chunk holds the archive. Re-encoding the visible pixels alone would discard this payload. Read the raw chunks and check their CRCs before interpreting the file.
4. The recorded solve covers 32 further puzzles. The intermediate answers for those puzzles are unavailable.

## 04 · Scripts and commands

[patrol.py](patrol.py) · Counts the sightings in each panel and validates the PNG chunks. This check stops at the embedded archive.

```bash
python3 -m pip install Pillow
python3 patrol.py
```

## 05 · Output

[Run log](run.txt)

```text
Jackson's Lost Patrol
Panels: 6
Panel dimensions: 31 x 31
Sighting count: 54
Anchor colours: 5
Embedded archive: caPT 292993 bytes
PNG chunk checks passed
```

## 06 · Flag

```text
BYPASS_CTF{7h3_5n0w_k3p7_0ur_53cr37}
```

## 07 · Key takeaways

For image-based puzzles, a converted thumbnail is not a substitute for the original evidence.

## 08 · Conclusion

54 reconstructed sightings; hidden archive SHA-256 match; 32 internal puzzles.
