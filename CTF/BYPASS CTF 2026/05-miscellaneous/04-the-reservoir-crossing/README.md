[Team ARMOUR](../../README.md) / [Miscellaneous](../README.md) / 05.04

# The Reservoir Crossing

**100 points** · Graph algorithms, scheduling and constrained optimization

## 01 · Problem

A fictional group tries to cross a flooded reservoir with limited food and fuel. The register contains inconsistent plans and measurements.

## 02 · Given files

- [The_Reservoir_Crossing.txt](challenge/The_Reservoir_Crossing.txt) · 81,265 bytes

## 03 · Solution notes

1. The register starts with three independent combinatorial problems. The fuel route is a constrained shortest-path task with one optional portal; the dispatch problem selects profitable jobs subject to deadlines; and the relief assignment matches eight missions under quotas.

2. The recorded canonical results are [17, 5, 0], [250, 30, 3821], and [72, [3, 0, 4, 6, 7, 2, 5, 1]]. These combine to identify the initial notebook record.

3. Pages 1–4 deal with a 49-node resource-constrained graph, reversible fixed-point mechanics, a damaged 24×24 nonogram and a seven-crew scheduling problem. The reported scheduling objective is 10,572. For graph routing, a Pareto frontier retains states whose time, cost and remaining resources are not dominated.

4. Pages 5–10 cover a Killer Latin Square, an ultrametric hierarchy, integer min-cost flow, multi-class subset selection, coordinate registration and an 11-site quadratic assignment. The flow demand is 21, with recorded cost 164,427,914; the assignment cost is 8,021.

5. Pages 11–16 use exact bitmask bin packing, graph partitioning, polygon triangulation, weighted grammar parsing, knapsack and mixed-radix arithmetic. Reported values include seven packing bins, cut cost 1,797, triangulation cost 45,051 and grammar cost 111.

6. Pages 17–20 involve a synthetic register machine, circular signal measurements, trajectory fitting and job-shop scheduling. The final schedule has reported makespan 32. All intermediate pages are reported to satisfy their expected SHA-256 values.

7. The terminal Page 21 contains the recorded flag.

## 04 · Scripts and commands

[check_file.py](check_file.py) · Checks the input fingerprint and file structure.

```bash
python3 check_file.py
```

## 05 · Output

[Captured output](output.txt)

```text
The_Reservoir_Crossing.txt 81265 bytes
SHA-256 5c7c0f6c966a3bbc1dc5822c3bfb0793db25fdee6ce5f772b59a6396e7a4f80b
title str 
register list 3
token str 
notebook dict 4
```

## 06 · Flag

```text
BYPASS_CTF{c4rry_7h3_w319h7_70937h3r}
```

## 07 · Key takeaways

Choose a mathematical model based on the problem structure, and check feasibility, optimality and tie-breaking separately.

## 08 · Conclusion

Three initial tasks; 20 intermediate notebook pages; 49-node route model; flow cost 164,427,914; final job-shop objective 32; terminal page 21.
