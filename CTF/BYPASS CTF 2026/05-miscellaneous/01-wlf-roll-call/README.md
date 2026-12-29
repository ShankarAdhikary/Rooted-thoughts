[Team ARMOUR](../../README.md) / [Miscellaneous](../README.md) / 05.01

# WLF Roll Call

**150 points** · Constraint satisfaction and sequential puzzle records

## 01 · Problem

A fragmented settlement census contains inconsistent district observations. Combine them to reconstruct the missing residents and assignments.

## 02 · Given files

- [WLF_Roll_Call.csv](challenge/WLF_Roll_Call.csv) · 373,089 bytes

## 03 · Solution notes

1. The input CSV contains typed district, sealed, archive and archive_data rows. Distinguish the visible logic problem from the later records; the first district is the starting point, while the subsequent pages depend on the preceding answer.

2. Layer 1 comprises 35 logic puzzles. Each can be represented as variables with explicit constraints. For example, Skyscrapers combines six-value row and column permutations with sightline visibility; Futoshiki adds ordered inequalities; and Binairo combines balanced binary lines, uniqueness and no triples.

3. Other districts require different formulations: Shikaku and polyform puzzles use exact covers; Minesweeper and witness counts use neighborhood sums; Hidato uses adjacent-cell path constraints; Kakuro imposes distinct digits and sums. A parity witness puzzle has just 128 possible seven-bit states, so direct enumeration suffices.

4. The recorded approach uses Z3 and targeted backtracking to obtain canonical answers. Each recovered district answer is checked against the next page digest. The recorded Page 36 leads to an inner CSV of 315,421 bytes with its expected SHA-256 digest.

5. The inner CSV contains a 9×9 Sudoku and 57 glyph rows. Solving the Sudoku using minimum-remaining-values backtracking determines the digit that selects each corresponding dispatch character.

6. The inner archive includes 19 records. The first 18 contain pairs of problems, such as constrained scheduling, exact cover, weighted parsing, geometry, matching and arithmetic reconstruction. The final record contains the reported flag.

## 04 · Scripts and commands

[check_file.py](check_file.py) · Checks the input fingerprint and file structure.

```bash
python3 check_file.py
```

## 05 · Output

[Captured output](output.txt)

```text
WLF_Roll_Call.csv 373089 bytes
SHA-256 0b0182577baf38b91c92fa116f716cdae2cb635f3a3d35cd42f7e639ed00682c
Row count 46
Rows by column count {3: 46}
```

## 06 · Flag

```text
BYPASS_CTF{3v3ry_m1551n9_f4c3_m4773r3d}
```

## 07 · Key takeaways

Model each clue explicitly and use canonical answer formats. In sequential puzzles, intermediate integrity checks are essential.

## 08 · Conclusion

35 district puzzles, 36 outer pages, 315,421-byte inner CSV, 57 dispatch characters, 18 inner batches (36 sub-puzzles); terminal record 19.
