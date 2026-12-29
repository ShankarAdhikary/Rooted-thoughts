[Team ARMOUR](../../README.md) / [Forensics](../README.md) / 02.12

# Mercy's Last Resonance

**150 points** · Complex I/Q signal recovery and exact optimization

## 01 · Problem

The recording preserves damaged diagnostic sweeps captured across a set of receivers and signal sources.

## 02 · Given files

- [Mercys_Last_Resonance.wav](challenge/Mercys_Last_Resonance.wav) · 21,206,522 bytes

## 03 · Solution notes

1. The custom MRCY metadata describes 980 shuffled chirp-modulated pages. Template-based demodulation and Reed–Solomon error correction were recorded as recovering 23,514 compressed bytes of archive data.

2. The second capture contains 240 passes across 24 banks and ten receivers. Synchronization patterns, axis orientations and replicated calibration measurements establish the alignment and channel model.

3. Causal deconvolution recovered 192 source waveforms with a reported residual error of zero. Subsequent polynomial fitting measured phase relationships and yielded a small fitting residual of approximately 0.00049 radians.

4. Pairwise source relationships and two modular checksums constrained the route. A cross-bank phase audit was solved with dynamic programming, minimizing weighted disagreement to 48.

5. The terminal envelope presented an offline 56-item subset-sum puzzle. The final plaintext matched its expected SHA-256 digest.

## 04 · Scripts and commands

[check_file.py](check_file.py) · Checks the input fingerprint and file structure.

```bash
python3 check_file.py
```

## 05 · Output

[Captured output](output.txt)

```text
Mercys_Last_Resonance.wav 21206522 bytes
SHA-256 9609ea79082ce8c4e75443c161e1cf96f70bc3f41da116a0116cedd16ce7f621
Channels 2 sample rate 24000
RIFF chunks {'fmt ': 1, 'MRCY': 1, 'data': 1}
```

## 06 · Flag

```text
BYPASS_CTF{7h3_r3pl4y_4w4k35_wh47_7h3_w0rld_f0r907}
```

## 07 · Key takeaways

Multi-stage signal recovery benefits from calibration replicas, exact residual checks and independent validation of optimization results.

## 08 · Conclusion

980 pages; 240 passes; 192 recovered waveforms; residual 0.0; 56-item final puzzle; final digest matched.
