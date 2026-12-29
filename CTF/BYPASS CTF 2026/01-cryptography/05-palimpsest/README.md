[Team ARMOUR](../../README.md) / [Cryptography](../README.md) / 01.05

# PALIMPSEST

**150 points** · Rotor-machine state reconstruction

## 01 · Problem

The machine’s wiring survived, but the page describing how its ten wheels moved was missing. The archive preserves a specification, short calibration runs and longer messages. Each kind of evidence answers a different question about the machine.

## 02 · Given files

- [palimpsest.zip](challenge/palimpsest.zip) · 6,424 bytes

## 03 · Technical overview

1. **A letter and a state change** A trace can record both the character that appeared and the wheel positions surrounding that event. A matching letter gives only one observation. Matching the positions also tells us whether the machine was in the expected state when it continued.

2. **Why word boundaries count** A short example may end before punctuation or spacing changes the machine’s state. The longer messages provided 38 word checkpoints. Each checkpoint tested whether the machine carried the expected state from one word into the next.

## 04 · Scripts and commands

[check_file.py](check_file.py) · Checks the original file size and SHA-256 fingerprint.

```bash
python3 check_file.py
```

## 05 · Output

[Captured output](output.txt)

```text
palimpsest.zip 6424 bytes
SHA-256 b8860397fddfc9a0d54d3c0e8a0738483cecfd5751ea50d6215b1ff19547107c
```

## 06 · Flag

```text
BYPASS_CTF{the_quill_remembers_which_way_it_last_turned}
```

## 07 · Key takeaways

For stateful algorithms, matching intermediate transitions is stronger evidence than matching only a final output.

## 08 · Conclusion

The recorded model matched 14 of 14 short traces, seven of seven sample messages and all 338 letters. It also matched every word checkpoint. Those counts describe the examples, leaving behavior on unseen inputs outside the test.
