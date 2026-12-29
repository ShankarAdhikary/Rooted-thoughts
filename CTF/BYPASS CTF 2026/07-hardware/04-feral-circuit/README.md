[Team ARMOUR](../../README.md) / [Hardware](../README.md) / 07.04

# Feral Circuit

**200 points** · Digital waveform calibration and chained mathematical puzzles

## 01 · Problem

A synthetic electronic recorder captures the final activity of a fictional lab. The waveform contains calibration, dispatch and archive modes.

## 02 · Given files

- [Feral_Circuit.vcd](challenge/Feral_Circuit.vcd) · 14,611,314 bytes

## 03 · Solution notes

1. The 14.6 MB VCD describes a clock, a two-bit mode selector, an eight-bit reference, an eight-bit measured bus and a 256-bit archive signal. Its header describes a synthetic recorder and identifies the transport format.

2. The solution samples the simulated bus at rising clock edges. Mode 0 contains 80 calibration cycles with 11 injected probe bit faults. Majority agreement across repeated observations establishes the consistent assignment and polarity of the eight abstract wires.

3. Mode 1 contains 57 dispatch cycles. After applying the calibrated interpretation, the recovered dispatch is reported to match the specified CRC32 value 1085955926. This is a separate check on the calibration model.

4. Mode 2 contains 49,245 recorded 256-bit words. Reassembling the recorded sequence and observing its declared length produces a 1,575,824-byte puzzle archive containing 55 FWR3 records.

5. Records 1–54 contain two mathematical puzzles each. They include finite-field algebra, error correction, weighted grammars, graph optimization, geometry, sequence reconstruction and abstract reversible machines. Exact optimization and dynamic programming are used where brute-force enumeration would be inefficient.

6. For example, the recorded Coupled Placement problem uses quadratic assignment and branch-and-bound, while the Clockwork Labyrinth is a shortest-path problem over a finite puzzle state space. Other cases use constraint propagation, meet-in-the-middle search and minimum-cost flow.

7. The solution reports validating all 108 intermediate answers before recovering the terminal result from Record 55. The complete solver was not executed anew.

## 04 · Scripts and commands

[check_file.py](check_file.py) · Checks the input fingerprint and file structure.

```bash
python3 check_file.py
```

## 05 · Output

[Captured output](output.txt)

```text
Feral_Circuit.vcd 14611314 bytes
SHA-256 b6f25133e90179097172544950b3cea0d0c00aac919b9201b7c2175ec4a9e27b
Signal declarations 5
Timestamps 98764
```

## 06 · Flag

```text
BYPASS_CTF{feral_circuit_73fbfc602356d5cc79253748c5511ec1}
```

## 07 · Key takeaways

Separate clock sampling, wire calibration and higher-level record interpretation. Independent error checks establish confidence as a complex reconstruction progresses.

## 08 · Conclusion

80 calibration cycles; 11 injected bit faults; 57 dispatch bytes; recorded CRC32 1085955926; 49,245 archive words; 1,575,824-byte archive; 55 records; 108 intermediate puzzles; terminal record 55.
