[Team ARMOUR](../../README.md) / [Cryptography](../README.md) / 01.02

# Forbidden Signal

**150 points** · Authenticated encryption and nonce uniqueness

## 01 · Problem

Two authenticated radio transmissions arrived with a separate test message. Each transmission carried 16 bytes of ciphertext and a tag. The exercise asks whether two individually well-formed records can still violate the sender’s security requirements.

## 02 · Given files

- [transmissions.json](challenge/transmissions.json) · 432 bytes

## 03 · Technical overview

1. **A property of the pair** A nonce is a value the sender must keep unique for each encryption under a given AES-GCM key. Either message can look ordinary in isolation. The repeated nonce becomes visible when the two records are considered together.

2. **Two different checks** The recorded test included a standard reference vector. A reference vector has known inputs and an expected output, so it can expose a representation error in a local implementation. Passing that test says nothing about whether a deployed sender remembers its previous nonce values after a restart.

## 04 · Scripts and commands

[check_file.py](check_file.py) · Checks the original file size and SHA-256 fingerprint.

```bash
python3 check_file.py
```

## 05 · Output

[Captured output](output.txt)

```text
transmissions.json 432 bytes
SHA-256 4bf8553d97272de5271848a8f319e22015bc268c94b1c38b42a3e6c43738e812
```

## 06 · Flag

```text
BYPASS_CTF{053407e2800721e405e47803e978b8a6}
```

## 07 · Key takeaways

Never reuse a nonce with the same AES-GCM key. Enforce uniqueness across restarts and concurrent senders, and rotate affected keys after reuse.

## 08 · Conclusion

The message supplied for testing was separate from the captured pair. The recorded outcome concerns that offline exercise. No live service acceptance was documented. For a real sender, restart and concurrent-worker tests should be part of the nonce-management review.
