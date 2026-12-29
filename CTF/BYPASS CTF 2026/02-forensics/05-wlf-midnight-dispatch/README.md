[Team ARMOUR](../../README.md) / [Forensics](../README.md) / 02.05

# WLF Midnight Dispatch

**150 points** · Multi-layer PCAP analysis

## 01 · Problem

A field recording mixes genuine UDP exchanges with earlier sessions and fragmented copies.

## 02 · Given files

- [WLF_Midnight_Dispatch.pcap](challenge/WLF_Midnight_Dispatch.pcap) · 875,632 bytes

## 03 · Solution notes

1. The outer PCAP contained control messages and seven data streams. IPv4 reassembly restored the control manifest and made it possible to distinguish the active session from older transmissions.

2. CRC and epoch checks discarded inconsistent frames; the stream ordering was reconstructed with 16-bit sequence wraparound taken into account. Seven individually verified streams were combined into a second PCAP, which matched its archive digest.

3. The inner PCAP used another fragmented transport record format. Candidate combinations of initial dispatch fragments were assessed against a known SHA-256 value.

4. The remaining 17 puzzle stages each contained two records, covering DSP, convolutional decoding, parity, finite-field algebra, compression and ordering constraints. Entry 18 yielded the final message.

## 04 · Scripts and commands

[check_file.py](check_file.py) · Checks the input fingerprint and file structure.

```bash
python3 check_file.py
```

## 05 · Output

[Captured output](output.txt)

```text
WLF_Midnight_Dispatch.pcap 875632 bytes
SHA-256 02f1b7762f649413e78705d008303b8a4972cf0850ed0833cc4b176d6f21e45b
Captured frames 4066
IPv4 protocol 17 4066
```

## 06 · Flag

```text
BYPASS_CTF{4_fr3qu3ncy_c4rr13d_h0p3}
```

## 07 · Key takeaways

Distinguish transmission sessions and preserve sequence numbers when reconstructing captures; do not trust packet order alone.

## 08 · Conclusion

7 outer streams verified; inner archive digest matched; 17 stages / 34 sub-puzzles; final entry 18.
