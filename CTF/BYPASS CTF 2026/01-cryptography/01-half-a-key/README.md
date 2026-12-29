[Team ARMOUR](../../README.md) / [Cryptography](../README.md) / 01.01

# Half a key

**150 points** · RSA and incomplete-key exposure

## 01 · Problem

A courier’s keybox held the key for a radio link. After a raid, the surviving export contained public RSA data, a damaged private component and a 45-byte encrypted message. The question was whether the damage had kept the message confidential.

## 02 · Given files

- [leak.json](challenge/leak.json) · 650 bytes

## 03 · Technical overview

1. **What belonged in the export?** The public modulus and exponent belonged in a public record. A fragment of a private prime did not. The export crossed that boundary when it preserved private information alongside fields intended for distribution.

2. **Reading the measurements** The description calls the key RSA-1024, while the recorded modulus occupies 1,023 significant bits. Those figures describe the nominal key size and the actual integer respectively. The 650-byte file size measures something else again. It includes every field name, delimiter and encoded value in the JSON document.

## 04 · Scripts and commands

[check_file.py](check_file.py) · Checks the original file size and SHA-256 fingerprint.

```bash
python3 check_file.py
```

## 05 · Output

[Captured output](output.txt)

```text
leak.json 650 bytes
SHA-256 ecd3c06f2f2ead9b78394e8f8161a94b4975f3423da534909e6d6c0a19278188
```

## 06 · Flag

```text
BYPASS_CTF{c0ppersm1th_sees_th3_h4lf_y0u_h1d}
```

## 07 · Key takeaways

A private key must be protected in its entirety. Partial exposure can be critical even if the modulus is large; use established cryptographic libraries and protect key material.

## 08 · Conclusion

The recorded plaintext is a radio message in the contest’s flag format. The result concerns this particular keybox export. A practical review would examine the export routine and its diagnostic logs, then replace the affected key material.
