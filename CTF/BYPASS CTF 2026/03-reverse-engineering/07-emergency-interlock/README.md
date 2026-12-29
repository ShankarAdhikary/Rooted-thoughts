[Team ARMOUR](../../README.md) / [Reverse Engineering](../README.md) / 03.07

# Emergency Interlock

**100 points** · Digital waveform interpretation and calibration

## 01 · Problem

A damaged fictional safety-circuit recorder preserves digital traces and a sealed notebook.

## 02 · Given files

- [Emergency_Interlock.vcd](challenge/Emergency_Interlock.vcd) · 472,529 bytes

## 03 · Solution notes

1. The VCD is an IEEE-1364 waveform representation. Embedded metadata describes ten independent simulated modules, their clock and data signals, and known training words.

2. The recorded interpretation compared the four possible combinations of data ordering and differential transition conventions using calibration and parity information. This identified the consistent interpretation for each simulated module.

3. Combining the validated module outputs yielded a 90-byte starting record for a 21-note notebook. Each reconstructed note was checked against its expected SHA-256 digest.

4. The twenty intermediate notes used reversible mathematical models, path optimization, finite-state inference, signal calibration, error correction, sparse polynomial reconstruction and exact arithmetic. The terminal note held the recorded flag.

## 04 · Scripts and commands

[check_file.py](check_file.py) · Checks the input fingerprint and file structure.

```bash
python3 check_file.py
```

## 05 · Output

[Captured output](output.txt)

```text
Emergency_Interlock.vcd 472529 bytes
SHA-256 b4d8f66ca5dce260420b599033300b2e0180fe80e8202f25d34bd844adfc5050
Signal declarations 6
Timestamps 2401
```

## 06 · Flag

```text
BYPASS_CTF{0n3_m0r3_h34r78347}
```

## 07 · Key takeaways

Sampling digital waveforms requires attention to active clock edges, signal conventions and calibration. The techniques here apply to offline simulation data, not the modification of a real safety system.

## 08 · Conclusion

10 simulated modules; 90-byte recovered record; 20 intermediate notes; terminal note 21.
