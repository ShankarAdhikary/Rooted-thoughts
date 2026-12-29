[Team ARMOUR](../../README.md) / [OSINT](../README.md) / 06.06

# Greedy Admins?

**150 points** · Visual clue

## 01 · Problem

A payment poster lists prices for hints and a flag. The instructions point to a username printed above the QR code.

## 02 · Given files

- [send_money_get_flag.jpeg](challenge/send_money_get_flag.jpeg) · 68,589 bytes

The matching image is stored under its Part 1 name. MD5 · `ff696045bf9bc7d68247f922df60e5ba`.

## 03 · Solution notes

1. Read the printed handle in the image header. The surname appears before the first dot.

2. Remove the surname together with its separator. Removing the letters alone would leave a leading dot.

3. Keep both trailing h characters and the complete domain. The script uses a manual transcription of the header and checks the image fingerprint.

## 04 · Scripts and commands

[check_file.py](check_file.py) · Checks the image digest and formats the manually transcribed handle.

```bash
python3 -m pip install Pillow
python3 check_file.py
```

## 05 · Output

[Captured output](output.txt)

```text
send_money_get_flag.jpeg 68589 bytes
SHA-256 8cba129d228399cf1715b4871c822bc58d369ca59817f593fed711eb4b522867
JPEG (884, 998) RGB frames 1
Image MD5 ff696045bf9bc7d68247f922df60e5ba
BYPASS_CTF{make.me.richh@fam}
```

## 06 · Flag

```text
BYPASS_CTF{make.me.richh@fam}
```

## 07 · Key takeaways

Treat spelling and punctuation as part of the data. No payment is needed.

## 08 · Conclusion

The printed identifier supplies the complete Part 1 answer.
