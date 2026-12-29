[Team ARMOUR](../../README.md) / [Cryptography](../README.md) / 01.06

# Obsidian Lattice

**200 points** · Finite-field calibration and a dependent archive

## 01 · Problem

An expedition left a damaged measuring instrument and an archive of 55 entries. The opening instrument log and the numbered folios preserve different kinds of evidence about the expedition.

## 02 · Given files

- [Obsidian_Lattice.json](challenge/Obsidian_Lattice.json) · 1,704,484 bytes

## 03 · Technical overview

1. **Instrument observations** The log contains two observation streams. Fifteen of eighteen bench measurements agreed on the calibration setting, while each stream contained seven corrupted observations. The bench disagreements and the stream errors refer to different sets of measurements.

2. **Following the archive record** A CRC32 check was recorded for the opening dispatch. The 54 folios cover several kinds of tasks, including tilings, compression formats and mathematical puzzles. Their answers also had a written representation. Two people can agree on a numerical result while writing its spacing or ordering differently.

## 04 · Scripts and commands

[check_file.py](check_file.py) · Checks the original file size and SHA-256 fingerprint.

```bash
python3 check_file.py
```

## 05 · Output

[Captured output](output.txt)

```text
Obsidian_Lattice.json 1704484 bytes
SHA-256 97d7b22cb11d69231cd8966a990bca9e0dce7096f7e56183b6fedb6895bc0907
```

## 06 · Flag

```text
BYPASS_CTF{obsidian_lattice_585116ffe1087faf5185db9c00b2f23a}
```

## 07 · Key takeaways

Track validated intermediate answers and distinguish cryptographic integrity checks from assumptions about puzzle data.

## 08 · Conclusion

The record lists all 54 folios as completed. The 55th entry is the expedition’s closing message. It is useful to keep that message separate from the folio count when comparing progress logs.
