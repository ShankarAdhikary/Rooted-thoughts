[Team ARMOUR](../../README.md) / [Reverse Engineering](../README.md) / 03.04

# tweaked

**200 points** · Static assessment of misleading cryptographic validation

## 01 · Problem

A synthetic local licensing-style challenge contains a deliberately misleading verifier and a separate custom transformation.

## 02 · Given files

- [tweaked](challenge/tweaked) · 16,736 bytes

## 03 · Solution notes

1. Static ELF inspection establishes the program format and the available symbol and section information. A plausible function name alone does not establish that a routine is reachable.

2. The recorded investigation found that an apparent verification branch was unreachable due to an arithmetic condition. It also identified initialization logic whose behavior depended on the execution environment, explaining discrepancies between some observations.

3. The actual local validation routine used a custom byte-oriented substitution and arithmetic transformation rather than the standard algorithm suggested by the symbols. That distinction is important for understanding why a cryptographic-looking implementation may not provide the security it claims.

## 04 · Scripts and commands

[check_file.py](check_file.py) · Checks the input fingerprint and file structure.

```bash
python3 check_file.py
```

## 05 · Output

[Captured output](output.txt)

```text
tweaked 16736 bytes
SHA-256 033bc2bbfb6ca372ba044d62d2bb06840328770ce910158f4270db5608216707
First 16 bytes 7f454c46020101000000000000000000
ELF class 64 bits
```

## 06 · Flag

```text
BYPASS_CTF{tw34k3d_sb0x_n0t_4es_tr4c3_m3_1f_u_c4n}
```

## 07 · Key takeaways

Use control-flow evidence rather than relying on symbol names. Evaluate custom security implementations using established cryptographic design principles and explicit authorization.

## 08 · Conclusion

misleading verifier distinguished from actual validation; recorded local challenge acceptance reported.
