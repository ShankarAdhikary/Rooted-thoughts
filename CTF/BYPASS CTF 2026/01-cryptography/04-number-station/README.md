[Team ARMOUR](../../README.md) / [Cryptography](../README.md) / 01.04

# number station

**200 points** · Diffie–Hellman parameter quality

## 01 · Problem

A radio beacon broadcast a public Diffie–Hellman exchange together with a protected message. Its data included a 525-bit prime modulus, a generator and a public value.

## 02 · Given files

- [beacon.json](challenge/beacon.json) · 467 bytes

## 03 · Technical overview

1. **What the beacon identifies** The modulus describes the arithmetic setting. The generator identifies the starting element used by participants, and the public value belongs to the individual exchange. These roles are distinct, even when the file stores all three as ordinary integers.

2. **Parameter review** The exercise highlights the choice of group parameters. A bit count describes how much space an integer occupies. It does not certify that the parameter set has been reviewed or that an implementation validates incoming public values. A deployment review should identify the approved group and the checks the library performs.

## 04 · Scripts and commands

[check_file.py](check_file.py) · Checks the original file size and SHA-256 fingerprint.

```bash
python3 check_file.py
```

## 05 · Output

[Captured output](output.txt)

```text
beacon.json 467 bytes
SHA-256 b9dadfda50cb38d1a50ae85308a1443aff1dcbbcfd930c6867e50c42f1726eef
```

## 06 · Flag

```text
BYPASS_CTF{sm00th_ord3rs_sp1ll_th3_wh0le_s3cr3t}
```

## 07 · Key takeaways

Use reviewed Diffie–Hellman groups with appropriate large prime-order subgroups. Validate public parameters and avoid inventing custom groups.

## 08 · Conclusion

The recorded result includes a consistency check against the broadcast public value and a readable local message. The companion fingerprint identifies the specific beacon file associated with that result.
