[Team ARMOUR](../../README.md) / [Cryptography](../README.md) / 01.07

# When the Network Went Dark

**200 points** · Joint lattice reconstruction from fragmented observations

## 01 · Problem

A relay network left twelve incomplete captures. Each describes part of a shared 144-row record, and each preserves 132 rows. The records overlap, which makes a simple total of the captured rows potentially misleading.

## 02 · Given files

- [when_the_network_went_dark.zip](challenge/when_the_network_went_dark.zip) · 164,703 bytes

## 03 · Technical overview

1. **Counting missing observations** Each capture lacks 12 rows. Across the twelve captures, that gives 144 missing row positions. The same row can be absent from several captures, so the count cannot tell us how many distinct rows were missing across the network.

2. **What the counts represent** The common record has 13 columns. The analysis separately identifies six primary strains. Columns describe the structure of a dataset, while strains describe the entities reported in the final interpretation. The two counts need not agree.

## 04 · Scripts and commands

[check_file.py](check_file.py) · Checks the original file size and SHA-256 fingerprint.

```bash
python3 check_file.py
```

## 05 · Output

[Captured output](output.txt)

```text
when_the_network_went_dark.zip 164703 bytes
SHA-256 a96fdb9bcfda829e57e0f3f5d4777d86e77ef6f9fa3d9a30a9b69478dbbe768a
```

## 06 · Flag

```text
BYPASS{the_infection_outlived_the_network_bb44fd920c4bb893a5893dbd70065310}
```

## 07 · Key takeaways

Combining independent noisy observations and using exact residual checks can reveal structure hidden in a single measurement.

## 08 · Conclusion

The recorded result was consistent across all twelve captures and passed an HMAC-SHA256 check. That check concerned the final message. The flag preserves the shorter BYPASS prefix used in this challenge.
