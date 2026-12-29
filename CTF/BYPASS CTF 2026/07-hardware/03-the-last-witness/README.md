[Team ARMOUR](../../README.md) / [Hardware](../README.md) / 07.03

# The Last Witness

**250 points** · Offline digital forensics, measurement reconstruction and consistency checking

## 01 · Problem

An archived fictional recorder uses an 8051 controller and a set of saved hardware captures. The goal is the SHA-256 digest of complete measurement groups from the latest recording generation, in chronological order.

## 02 · Given files

- [The_Last_Witness.zip](challenge/The_Last_Witness.zip) · 95,905 bytes

## 03 · Solution notes

1. The nested archive contains eight files: a board description, raw reader dump, continuity and known-code observations, two digital waveform captures, submission instructions and a SHA-256 manifest. Verify the manifest before interpreting any derived measurements.

2. The board description identifies an 8051-style synthetic controller, external 32 KiB program storage, 1 KiB battery-backed memory, analog measurements and a scanned matrix. The earlier analysis found discrepancies between the logical and recorded address/data ordering; calibration observations and expected instruction structure were used to reconstruct a consistent model.

3. The recorded firmware analysis distinguishes measurement recording from telemetry reporting. The simulated recorder stores eight-sample groups with per-record consistency information, sequence values and generation counters. This structure is important because incomplete or older groups must not be included in the final digest.

4. The two VCD captures use different channel assignments and show smooth timing drift. The solution uses channel calibration and local timing estimates, then checks the recovered serial frame integrity instead of assuming constant timing across the full capture.

5. The previous reconstruction reports seven duplicate frame identifiers in each capture. Some duplicate records satisfy a local CRC yet conflict with other observations. A consistent linear model over GF(2) initially had rank 8,144 out of 8,192; its reported 14 contradictory duplicates were excluded, and additional independent checksum constraints resolved the remaining ambiguity.

6. The recorded recovered state contains 62 committed slots. The generation counter wraps from 254 to 255 to 0, so the latest generation is 0, not 255. There are 35 latest-generation samples, forming four complete eight-sample groups and three trailing samples.

7. The required canonical output consists of 32 complete samples in chronological order. Each sample contains six unsigned 16-bit little-endian words: serial, four ADC measurements and accumulated timer value. With no padding, the resulting buffer is 384 bytes. The prior solution reports that re-encoding all 35 latest-generation slots reproduced all 560 bytes and that the complete-group digest matched the recorded flag.

## 04 · Scripts and commands

[check_file.py](check_file.py) · Checks the input fingerprint and file structure.

```bash
python3 check_file.py
```

## 05 · Output

[Captured output](output.txt)

```text
The_Last_Witness.zip 95905 bytes
SHA-256 862bdecdc56e14b10a70cf31b5e1c640a6050f00b0113f041ace73d645d79086
Members 8
Uncompressed bytes 350921
board.net 544
reader.bin 32768
continuity.csv 190
code-probe.csv 112
scope-1.vcd 159154
scope-2.vcd 157270
```

## 06 · Flag

```text
BYPASS_CTF{9a549df95f703b1ba88fcc1f1137edc48697ca629dc99dc12a2ce4c726b2729f}
```

## 07 · Key takeaways

Separate data transport, logical record representation and canonical output. Local CRC agreement is not sufficient to establish authenticity, and counter wraparound affects chronological sorting.

## 08 · Conclusion

Seven manifest checks; recorded reconstruction: 62 committed slots; 14 inconsistent duplicate frames; rank 8,144 / 8,192; 35 latest-generation samples; 32 complete samples; 384-byte canonical stream; 560/560 bytes re-encoding match.
