[Team ARMOUR](../../README.md) / [Reverse Engineering](../README.md) / 03.06

# Hollow Automaton

**200 points** · Instruction representation and reversible mathematical state

## 01 · Problem

An abandoned controller retains an indexed archive and diagnostic samples describing its last operation.

## 02 · Given files

- [Hollow_Automaton.cvm](challenge/Hollow_Automaton.cvm) · 1,652,222 bytes

## 03 · Solution notes

1. The CVM3 container includes assembler calibration, compound execution traces, a 19,500-byte program, an 80-byte terminal state and 55 archive records.

2. Forty-three of forty-eight assembler observations agreed on a consistent representation. Comparison of compound state transitions distinguished representation differences from the modeled operations.

3. The recorded model was tested against all 100 execution traces. The 6,500-instruction toy program was analyzed with the reconstructed reversible semantics; the initial 57-byte dispatch passed the reported CRC32 check.

4. The first 54 archive stages contained 108 sub-puzzles, which included finite-state inference, signal processing, constrained optimization, mathematical reconstruction and error-correcting codes. The final stage provided the recorded result.

## 04 · Scripts and commands

[check_file.py](check_file.py) · Checks the input fingerprint and file structure.

```bash
python3 check_file.py
```

## 05 · Output

[Captured output](output.txt)

```text
Hollow_Automaton.cvm 1652222 bytes
SHA-256 e5a325ed1089b3e9e2927204c48e75c6ab91757819d1a756479a1d3731184ecd
First 16 bytes 43564d33484541440000017f4356333b
```

## 06 · Flag

```text
BYPASS_CTF{hollow_automaton_02be89f94ee7acaa85671ca7c3b50e9f}
```

## 07 · Key takeaways

Calibrated traces and independent integrity checks can support a reliable behavioral model without assuming that the physical representation is the logical one.

## 08 · Conclusion

43/48 calibration rows; 100/100 trace matches; 6,500 instructions; 54 levels / 108 sub-puzzles; terminal stage 55.
