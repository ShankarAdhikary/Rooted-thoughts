[Team ARMOUR](../../README.md) / [Miscellaneous](../README.md) / 05.03

# Winter Protocol

**200 points** · Sequential puzzle records

## 01 · Problem

A winter dispatch consists of 55 records. The opening route determines the first dispatch. Records 1–54 each contain a pair of puzzles. Record 55 carries the closing message.

## 02 · Given files

[Winter_Protocol.txt](challenge/Winter_Protocol.txt) · 1,552,463 bytes

The first line contains the route description. The remaining 55 lines hold the numbered records.

## 03 · Solution notes

1. Represent the opening route as a layered graph. Keep the best reward at each combination of layer, location and budget spent. Store a predecessor alongside each winning value so the route can be read in order.

2. Maintain a checkpoint for every completed pair. This keeps the input to a stage separate from the two answers it produces. A failed transition can then be traced to the preceding decision.

3. In Road Time Audit, 22 of the 140 totals are inconsistent. The correct travel times must agree with the other 118. For Projection Calc, seven of the 60 signed sums are damaged, while the row and column totals remain reliable.

4. The failure at record 21 came from the direction of the seating constraint in record 20. Correcting the ordering resolved the discrepancy. The last seven pairs reused puzzle families from earlier stages.

## 04 · Scripts and commands

[check_file.py](check_file.py) checks the record count and fingerprint. It does not solve the puzzle chain.

```bash
python3 check_file.py
```

## 05 · Output

[File inspection output](output.txt)

```text
File size: 1552463 bytes
Record count after opening line: 55
SHA-256: effeacd7bc9415ed191e31515aae0caf5bf5d461a08fe118b09e3175921072cb
```

## 06 · Flag

```text
BYPASS_CTF{winter_protocol_ab5a310c75cfd31b3c68c296e79018fb}
```

## 07 · Key takeaways

Record both the wording and the direction of each ordering constraint.

## 08 · Conclusion

54 pairs account for 108 puzzles. Record 55 holds the message.
