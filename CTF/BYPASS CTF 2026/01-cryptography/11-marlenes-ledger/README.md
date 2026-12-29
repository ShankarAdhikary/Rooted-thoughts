[Team ARMOUR](../../README.md) / [Cryptography](../README.md) / 01.11

# Marlene's Ledger

**100 points** · A calibration stage and sequential notebook

## 01 · Problem

Marlene’s notebook opens with damaged laboratory observations. Four calibration tasks precede the numbered pages, and the last page contains a protected note. The main bookkeeping challenge is keeping the calibration tasks separate from the notebook itself.

## 02 · Given files

- [Marlenes_Ledger.json](challenge/Marlenes_Ledger.json) · 69,141 bytes

## 03 · Technical overview

1. **What the pages contain** The field notes cover topics as varied as recurrence relations, timing, parity and polynomial arithmetic. A page can contain a substantial task even though its final answer occupies only a short line in the notebook.

2. **Why each page has its own check** The notebook provides a SHA-256 digest for each page. A digest describes a particular sequence of bytes. A missing newline or a change of character encoding can therefore change the result even if the visible text appears identical. Page-level checks make discrepancies easier to locate.

## 04 · Scripts and commands

[check_file.py](check_file.py) · Checks the original file size and SHA-256 fingerprint.

```bash
python3 check_file.py
```

## 05 · Output

[Captured output](output.txt)

```text
Marlenes_Ledger.json 69141 bytes
SHA-256 da894fd710edc3eda346aae8bf676afb3d7df63cc0f4d359be446260173199c5
```

## 06 · Flag

```text
BYPASS_CTF{m3rcy_w45_n3v3r_4_num83r}
```

## 07 · Key takeaways

Canonical serialization and reliable stage validation are crucial in a chained notebook.

## 08 · Conclusion

Pages 1 through 23 are intermediate field notes. Page 24 contains the final plaintext. The four opening tasks belong to the calibration stage and do not increase the notebook’s page count.
