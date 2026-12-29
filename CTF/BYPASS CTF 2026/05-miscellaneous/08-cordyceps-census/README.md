[Team ARMOUR](../../README.md) / [Miscellaneous](../README.md) / 05.08

# Cordyceps Census

**200 points** · CSV reconstruction, Sudoku and mathematical puzzle analysis

## 01 · Problem

A transcribed quarantine register contains a deliberately buried account. Recover the structured records and work through their related puzzles.

## 02 · Given files

- [Cordyceps_Census.csv](challenge/Cordyceps_Census.csv) · 1,779,901 bytes

## 03 · Solution notes

1. The CSV uses four types of records: control, grid, glyph and archive. The control record explains the puzzle format. Large archive fields require the parser to allow fields beyond its normal default size.

2. The grid represents a 9×9 Sudoku. Row, column and box constraints plus minimum-remaining-values backtracking yield the recorded unique grid. Each of 57 glyph rows uses a grid coordinate and a character table to select one dispatch character.

3. The archive rows contain fragments identified by sequence, part and total. Group fragments by record sequence and check the contiguous part range before joining them. This prevents an otherwise valid-looking record from being misordered.

4. The recovered archive contains 55 records. Records 1–54 each contain two cases; these total 108 sub-puzzles. The approach treats each as a mathematical problem and checks the canonical answer against the next record.

5. Examples include damaged nonograms solved using line candidates, exact-cover polyform placement, minimum-cost graph and network flow, stable matching, geometry with noisy observations, sequence alignment, modular arithmetic and weighted context-free parsing.

6. The recorded terminal result is entry 55.

## 04 · Scripts and commands

[check_file.py](check_file.py) · Checks the input fingerprint and file structure.

```bash
python3 check_file.py
```

## 05 · Output

[Captured output](output.txt)

```text
Cordyceps_Census.csv 1779901 bytes
SHA-256 64984107cb0b4ae98d133dc844319f0026e034f14c6fed5271675d171be6cb3f
Row count 253
Rows by column count {3: 253}
```

## 06 · Flag

```text
BYPASS_CTF{cordyceps_census_d2cb6be32e9057854b43abc5ade69799}
```

## 07 · Key takeaways

Parse large structured records defensively, validate fragment order and design separate solver functions for distinct mathematical problem classes.

## 08 · Conclusion

9×9 Sudoku; 57 glyph rows; 55 indexed records; 54 intermediate records containing 108 cases; terminal record 55.
