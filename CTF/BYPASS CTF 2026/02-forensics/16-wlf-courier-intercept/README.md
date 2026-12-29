[Team ARMOUR](../../README.md) / [Forensics](../README.md) / 02.16

# WLF Courier Intercept

**100 points** · Fragment reassembly and multi-stream verification

## 01 · Problem

A captured courier exchange contains both stale messages and packets received out of sequence.

## 02 · Given files

- [WLF_Courier_Intercept.pcap](challenge/WLF_Courier_Intercept.pcap) · 87,078 bytes

## 03 · Solution notes

1. The offline PCAP includes fragmented IPv4 traffic. Reassembly restores the original UDP datagrams before any application fields are interpreted.

2. The control information identifies nine active courier streams and a separate notebook stream. CRC checks and session identifiers distinguish corrupted, duplicate and stale records from current data.

3. The notebook was reconstructed from 58 protected chunks and reported as 43,999 bytes. Each of the nine courier data streams was checked against its expected SHA-256 digest.

4. Combining the validated streams yielded the starting information for a 17-page sealed notebook. Sixteen intermediate mathematical puzzles were completed before recovering the terminal page.

## 04 · Scripts and commands

[check_file.py](check_file.py) · Checks the input fingerprint and file structure.

```bash
python3 check_file.py
```

## 05 · Output

[Captured output](output.txt)

```text
WLF_Courier_Intercept.pcap 87078 bytes
SHA-256 2a9fc1713f941371d9f9050387855214c6701bb7664f327b8ff542c8e1cc5d39
Captured frames 712
IPv4 protocol 17 712
```

## 06 · Flag

```text
BYPASS_CTF{7h3_3mp7y_ch4nn3l_r3m41n5}
```

## 07 · Key takeaways

Packet reassembly, deduplication and independent validation are central to defensible network-forensic reconstruction.

## 08 · Conclusion

9 verified courier streams; 58 notebook chunks; 16 intermediate puzzles; final page 17.
