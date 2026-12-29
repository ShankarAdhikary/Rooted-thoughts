[Team ARMOUR](../../README.md) / [Miscellaneous](../README.md) / 05.10

# Seraphite Headcount

**100 points** · Logic constraints, combinatorial search and mathematical reconstruction

## 01 · Problem

A fragmented settlement register describes its residents using partial witness observations. Combine the records to identify the intended arrangement.

## 02 · Given files

- [Seraphite_Headcount.csv](challenge/Seraphite_Headcount.csv) · 76,067 bytes

## 03 · Solution notes

1. The CSV begins with three census tasks: a 5×5 Latin Square constrained by 40 adjacent sums; an eight-resident ordering specified by relative offsets; and a 13-witness binary subset-count problem.

2. For the Latin Square, select a candidate for the first cell and propagate adjacent sums through the constraint graph. Check the resulting rows and columns for uniqueness. The procession ordering follows from relative distances, while the witness problem has only 8,192 possible states.

3. The canonical combination of the three answers identifies the first note. The archive is composed of 21 notes, reassembled from chunked body rows. The recorded solution checks the note digests as it progresses.

4. Notes 1–5 involve star-plate matching, a damaged nonogram, a Killer Latin Square, exact-cover polyforms and geometric measurement reconstruction. Their algorithms exploit invariant distances, line constraints and sparse candidate sets.

5. Notes 6–11 include meet-in-the-middle subset selection, constrained graph routing, binary-image reconstruction, graph projection, Boolean function fitting and balanced graph cuts. The reported cut cost is 1,214.

6. Notes 12–20 include point-cloud registration, stable matching, precedence-constrained routing, four-coloring, subset sums, geometric calibration, tree reconstruction, min-cost flow and noisy ordering. Recorded example results are stable matching cost 2,087, itinerary fee 555, coloring cost 867 and flow cost 154,073,059.

7. Note 21 is the terminal record associated with the reported flag.

## 04 · Scripts and commands

[check_file.py](check_file.py) · Checks the input fingerprint and file structure.

```bash
python3 check_file.py
```

## 05 · Output

[Captured output](output.txt)

```text
Seraphite_Headcount.csv 76067 bytes
SHA-256 8e55077003c4a2e3367a55c4ae12885297a836783a3d5817330711255ceb816e
Row count 48
Rows by column count {3: 48}
```

## 06 · Flag

```text
BYPASS_CTF{n0_0n3_15_ju57_4_num83r}
```

## 07 · Key takeaways

Propagate exact constraints early, choose specialized optimization methods for complex cases and verify canonical answers against independent record checks.

## 08 · Conclusion

Three initial census tasks; 20 intermediate notes; balanced cut 1,214; matching cost 2,087; itinerary fee 555; coloring cost 867; flow cost 154,073,059; terminal note 21.
