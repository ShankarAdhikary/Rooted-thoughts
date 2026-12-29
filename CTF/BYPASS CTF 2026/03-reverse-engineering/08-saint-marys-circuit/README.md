[Team ARMOUR](../../README.md) / [Reverse Engineering](../README.md) / 03.08

# Saint Mary's Circuit

**150 points** · Nested waveform transport and error correction

## 01 · Problem

A laboratory signal recorder contains corrupted digital traces, redundant calibration samples and an inner archive.

## 02 · Given files

- [Saint_Marys_Circuit.vcd](challenge/Saint_Marys_Circuit.vcd) · 677,231 bytes

## 03 · Solution notes

1. The first VCD metadata describes sixteen simulated modules with 12-bit buses. The analysis used known calibration signals to distinguish reordered or inverted observations and Gray-coded sequence numbering.

2. Hamming(12,8) error correction repaired the simulated single-bit faults. The combined output led to a 2,621,185-byte inner waveform file whose expected SHA-256 digest matched.

3. The second waveform contains calibration, dispatch and archive modes. The recovered 57-byte dispatch passed CRC32 validation; the archive comprised 21 length-prefixed records totaling 283,735 bytes.

4. The first twenty records each held two puzzles involving arithmetic state machines, inverse mathematical operations, algebraic calibration, error-correction codes and timing constraints. The twenty-first was the recorded terminal result.

## 04 · Scripts and commands

[check_file.py](check_file.py) · Checks the input fingerprint and file structure.

```bash
python3 check_file.py
```

## 05 · Output

[Captured output](output.txt)

```text
Saint_Marys_Circuit.vcd 677231 bytes
SHA-256 28a1f9f5049d3ddc447f09cef8c21560785cd31b7352c32cb8fe84bd4748a928
Signal declarations 6
Timestamps 2049
```

## 06 · Flag

```text
BYPASS_CTF{7h3_pul53_r3fu53d_70_d13}
```

## 07 · Key takeaways

Separate signal acquisition, calibration, error correction and higher-level record interpretation. Use test vectors and independent checksums to validate each stage.

## 08 · Conclusion

16 modules; verified inner VCD; 21 records; 40 intermediate sub-puzzles; terminal record 21.
