[Team ARMOUR](../../README.md) / [Reverse Engineering](../README.md) / 03.02

# The Machine That Never Ran

**250 points** · Mechanical state simulation and static binary analysis

## 01 · Problem

A standalone mechanical simulation asks for the final arrangement of a 5×6 tray after seven winding turns.

## 02 · Given files

- [the-machine](challenge/the-machine) · 26,712 bytes

## 03 · Solution notes

1. The input is a stripped 64-bit ELF. The analysis described a model consisting of 30 cells with four possible orientations, a visited-state counter and a recursive propagation process.

2. The pieces have different connectivity rules, and transitions depend on the previous orientation and the order in which neighboring cells are processed. This makes the puzzle a deterministic state-machine problem rather than a conventional password search.

3. The solution compared a separate simulation of the mechanical model against observations of the challenge binary. The seven-turn final state was reported as consistent with the expected tray.

## 04 · Scripts and commands

[check_file.py](check_file.py) · Checks the input fingerprint and file structure.

```bash
python3 check_file.py
```

## 05 · Output

[Captured output](output.txt)

```text
the-machine 26712 bytes
SHA-256 ec58a090ffba20d5758fbd923eef4cc969179c30996368370a67a74b794107f7
First 16 bytes 7f454c46020101000000000000000000
ELF class 64 bits
```

## 06 · Flag

```text
BYPASS_CTF{the_machine_that_never_ran_remembers_who_moved_first}
```

## 07 · Key takeaways

When modeling a stateful process, document the event order, boundary conditions, state mutations and stopping criteria. Compare the model with independent test observations.

## 08 · Conclusion

5×6 tray; seven turns; simulation result matched the recorded expected state; local challenge acceptance reported.
