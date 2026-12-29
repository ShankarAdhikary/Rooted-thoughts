[Team ARMOUR](../../README.md) / [Reverse Engineering](../README.md) / 03.03

# Clockwork Requiem

**250 points** · Reversible VM and chained mathematical records

## 01 · Problem

A salvaged terminal contains a binary virtual-machine container and the remaining records of a fictional evacuation.

## 02 · Given files

- [Clockwork_Requiem.cvm](challenge/Clockwork_Requiem.cvm) · 702,333 bytes

## 03 · Solution notes

1. The CVM3 file contains a documented section layout for assembler calibration, execution traces, program records, terminal state and an indexed archive.

2. The analysis identified 43 consistent calibration observations out of 48, excluding five corrupted rows. The 100 state traces supported an 80-cell state representation and seven instruction families.

3. The synthetic program comprises 6,500 instructions. The prior record reports reconstructing the initial 57-byte dispatch and validating its CRC32. This provides an independent check on the recovered state.

4. The subsequent 61-entry archive contains 60 pairs of puzzles involving finite-field algebra, coding theory, state transitions, scheduling, graph analysis, geometry and image reconstruction. The terminal entry contains the flag.

## 04 · Scripts and commands

[check_file.py](check_file.py) · Checks the input fingerprint and file structure.

```bash
python3 check_file.py
```

## 05 · Output

[Captured output](output.txt)

```text
Clockwork_Requiem.cvm 702333 bytes
SHA-256 a48dbf7198c211dc2ac7e5e0dde423b2548cd27104aecd218f4bb33dcd0923ff
First 16 bytes 43564d33484541440000017f4356333b
```

## 06 · Flag

```text
BYPASS_CTF{clockwork_requiem_f38c7f1ac5e4b2e2c79f95b27d2120c6}
```

## 07 · Key takeaways

Trace-based validation and consistent data representations are particularly useful in long sequential reverse-engineering puzzles.

## 08 · Conclusion

43/48 calibration observations; 100/100 state traces; 6,500 instructions; 60 levels and 120 sub-puzzles; terminal entry 61.
