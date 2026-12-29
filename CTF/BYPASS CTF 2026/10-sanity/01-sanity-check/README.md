[Team ARMOUR](../../README.md) / [Sanity](../README.md) / 10.01

# Sanity Check

**101 points** · Incremental rules

## 01 · Problem

An interactive welcome puzzle adds a new rule each time the current entry satisfies the visible conditions. The final stages include sound and timing cues.

## 02 · Given files

Interactive browser challenge. No offline application bundle is included.

## 03 · Solution notes

1. Group rules by the feature they constrain. Track digits, Roman numerals, mandatory words and formatting separately.

2. After adding a new word, recheck totals. A capital letter inside an ordinary word can contribute a Roman numeral, and a digit added for one rule changes the digit sum.

3. For the audio round, mark short and long pulses and group them using the longer pauses. Retain a copy of the last valid entry before the timed rounds.

4. The completion record covers 29 rules and three finale rounds. The early helpers covered only the initial group of rules.

## 04 · Scripts and commands

Manual review of the challenge interface. No terminal command was required.

## 05 · Output

Browser result · 29 rules and three finale rounds completed.

## 06 · Flag

```text
BYPASS_CTF{sanity_7566973f1457ffff2732aa6f940f24e6c4063282308c7d0d}
```

## 07 · Key takeaways

Retest interacting constraints after each edit.

## 08 · Conclusion

The final browser screen supplied the complete flag after all three rounds.
