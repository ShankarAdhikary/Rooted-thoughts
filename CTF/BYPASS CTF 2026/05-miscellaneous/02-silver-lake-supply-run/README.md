[Team ARMOUR](../../README.md) / [Miscellaneous](../README.md) / 05.02

# Silver Lake Supply Run

**150 points** · Logistics optimization and dynamic programming

## 01 · Problem

A supply convoy vanished in a winter storm. Its route register contains crossings, resource restrictions, changing conditions and a concealed destination.

## 02 · Given files

- [Silver_Lake_Supply_Run.txt](challenge/Silver_Lake_Supply_Run.txt) · 204,080 bytes

## 03 · Solution notes

1. The text file is a structured register of supply dockets rather than a simple narrative. Recover the record boundaries and identify the objective and constraints of each docket.

2. The first stage consists of 43 linked dockets W01 through W43. They combine logistics decisions with combinatorial optimization. A key issue is deterministic tie-breaking: an optimum objective can correspond to multiple routes, so the record prescribes lexicographic ordering.

3. The solution applies exact algorithms suitable for the individual cases and validates each canonical result in sequence. Docket 44 provides the recorded archive transition, whose recovered contents pass the expected SHA-256 check.

4. The second stage begins with a budget-constrained dispatch formulated using dynamic programming. Its record chain contains 19 entries, with two puzzle cases in each of the first 18.

5. In Record 16, interval dynamic programming chooses a minimum-weight triangulation of a 56-sided polygon; a separate timed labyrinth is modeled using shortest paths over a state containing time and puzzle resources.

6. Record 17 uses reversible arithmetic state transitions. Record 18 combines mixed-radix position recovery and a 34-item subset problem; splitting into two 17-item halves makes the latter computationally tractable. The terminal record 19 contains the recorded result.

## 04 · Scripts and commands

[check_file.py](check_file.py) · Checks the input fingerprint and file structure.

```bash
python3 check_file.py
```

## 05 · Output

[Captured output](output.txt)

```text
Silver_Lake_Supply_Run.txt 204080 bytes
SHA-256 c5d76660a2cb54c273fd9658636b261fc29daf1aa9f6badf6df1cb0f00f8f15f
title str 
register dict 7
first_docket dict 4
remaining_dockets list 43
sealed_archive dict 2
```

## 06 · Flag

```text
BYPASS_CTF{0n3_m0r3_m1l3_83f0r3_d4wn}
```

## 07 · Key takeaways

A complete optimization state must include every resource and timing constraint; deterministic tie-breaking is vital when exact answers are consumed by later records.

## 08 · Conclusion

43 outer dockets; docket 44 archive transition; 18 intermediate records / 36 sub-puzzles; terminal record 19.
