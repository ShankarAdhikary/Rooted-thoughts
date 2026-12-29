[Team ARMOUR](../../README.md) / [Miscellaneous](../README.md) / 05.09

# Firefly Infected Trials

**150 points** · Boolean logic, finite-state models and algebraic calibration

## 01 · Problem

A fictional research notebook describes incomplete observations of an unusual device. The result of one experiment is needed to interpret the next.

## 02 · Given files

- [Firefly_Infected_Trials.json](challenge/Firefly_Infected_Trials.json) · 310,588 bytes

## 03 · Solution notes

1. The JSON contains a visible first experiment and 33 sealed entries numbered 2 through 34. The analysis checks each page against its expected digest after recovering the previous trial answer.

2. Layer 1 comprises 33 synthetic logic and automaton trials. The early experiments identify unknown gate operations or inputs from noisy probes, with direct mismatch minimization and bit-parallel evaluation over the available test vectors.

3. Later trials involve reduced ordered binary decision diagrams (ROBDDs), exact rational probability, truth-table minimization, SAT, ternary logic, reversible comparators and finite-state machines. The key distinction is between satisfying observed constraints and finding the complete canonical answer requested by the puzzle.

4. Page 34 yields the archive transition. The inner JSON is reported as 245,156 bytes and matches its expected SHA-256 digest.

5. The second layer contains calibrated binary observations. Gaussian elimination over GF(2) reconstructs the 57-byte dispatch from a 64×64 observation matrix, checked using CRC32.

6. The first 19 inner batches contain 38 mathematical cases. These include a sparse quadratic calibration problem, exact combinatorial placement, weighted CYK parsing and reversible toy state models. A compiled C routine accelerates modular elimination for the 29-coefficient calibration puzzle.

7. Terminal record 20 contains the message.

## 04 · Scripts and commands

[check_file.py](check_file.py) · Checks the input fingerprint and file structure.

```bash
python3 check_file.py
```

## 05 · Output

[Captured output](output.txt)

```text
Firefly_Infected_Trials.json 310588 bytes
SHA-256 9e28aead594649b53c15b2068a3a499be12a65c5a0d64f4f00cda2de629e3ffa
title str 
register dict 7
first_experiment dict 4
sealed_experiments list 33
sealed_archive dict 2
```

## 06 · Flag

```text
BYPASS_CTF{7h3_1mp05518l3_m4ch1n3_dr34m3d}
```

## 07 · Key takeaways

Use precise Boolean and algebraic models for offline observations, and separate simulation, noisy calibration and integrity verification.

## 08 · Conclusion

33 outer trials; page 34 transition; 245,156-byte inner JSON; 64×64 binary matrix; 57-byte dispatch; 19 intermediate batches / 38 cases; terminal record 20.
