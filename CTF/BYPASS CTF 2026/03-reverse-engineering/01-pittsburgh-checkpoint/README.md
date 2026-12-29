[Team ARMOUR](../../README.md) / [Reverse Engineering](../README.md) / 03.01

# Pittsburgh Checkpoint

**150 points** · Nested virtual-machine reconstruction

## 01 · Problem

A fictional checkpoint controller retains diagnostic traces, recorded program states and a concealed final output.

## 02 · Given files

- [Pittsburgh_Checkpoint.cvm](challenge/Pittsburgh_Checkpoint.cvm) · 522,128 bytes

## 03 · Solution notes

1. The outer CVM9 container describes nine modules with eight 16-bit registers, sixteen memory cells and a separate sixteen-opcode instruction vocabulary per module. Calibration records provide before-and-after observations of the modeled state.

2. The recorded investigation compared these observations to identify the logical register layouts and distinguish instruction behavior. All 27 supplied programs were evaluated in the synthetic model, and the resulting inner CVM3 container was validated against its expected SHA-256 digest.

3. The inner container describes an 80-cell reversible machine with seven instruction families. Its validation traces are designed to distinguish representational changes from actual state changes. The recorded reconstruction reported a CRC-verified initial dispatch.

4. The archive contains sixteen pairs of mathematical and algorithmic puzzles, spanning weighted parsing, signal calibration, error correction, finite-state modeling, projection constraints and optimization. The seventeenth record is the terminal result.

## 04 · Scripts and commands

[check_file.py](check_file.py) · Checks the input fingerprint and file structure.

```bash
python3 check_file.py
```

## 05 · Output

[Captured output](output.txt)

```text
Pittsburgh_Checkpoint.cvm 522128 bytes
SHA-256 40ffb20a3fca94ed3f33dc6b2bebf78f9cf85cc46cd375e7749ba2cb9cb88534
First 16 bytes 43564d393e2303007b22666f726d6174
```

## 06 · Flag

```text
BYPASS_CTF{7h3_8r0k3n_9473_r3m3m83r5}
```

## 07 · Key takeaways

A virtual-machine puzzle is easier to analyze when the container layout, logical state and instruction semantics are treated as distinct layers. Validate each layer against supplied test observations.

## 08 · Conclusion

9 modules; 27 model programs; 304,122-byte verified inner container; 32 sub-puzzles; terminal record 17.
