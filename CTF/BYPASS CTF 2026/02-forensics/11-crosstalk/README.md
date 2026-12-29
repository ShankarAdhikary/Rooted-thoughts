[Team ARMOUR](../../README.md) / [Forensics](../README.md) / 02.11

# crosstalk

**200 points** · Cross-artifact DNS traffic analysis

## 01 · Problem

A small captured traffic file and an encrypted 512-byte disk artifact form one offline investigation.

## 02 · Given files

- [capture.pcap](challenge/capture.pcap) · 2,072 bytes
- [dump.bin](challenge/dump.bin) · 512 bytes

## 03 · Solution notes

1. The packet capture consists of 16 DNS queries with nearly identical structure. A suspicious-looking hexadecimal subdomain was identified as a decoy rather than the genuine information channel.

2. The recorded forensic analysis compared transaction metadata between the queries. Systematic variation in DNS transaction identifiers provided evidence that the covert channel was not in the domain names.

3. The 512-byte companion file belongs to the same recording. Its size and the 16 observed queries provide independent checks on the pairing.

## 04 · Scripts and commands

[check_file.py](check_file.py) · Checks the input fingerprint and file structure.

```bash
python3 check_file.py
```

## 05 · Output

[Captured output](output.txt)

```text
capture.pcap 2072 bytes
SHA-256 91eb7e6213f49b5924d3314d1ff4a9cd2d0d1949cd236c4faa7a6d4f712d5109
Captured frames 16
IPv4 protocol 17 16
dump.bin 512 bytes
SHA-256 482bd78e4a478a5757a15e79638f993f34a62fc51a5897289f4d6fa137435f0e
```

## 06 · Flag

```text
BYPASS_CTF{dns_txid_br34dcrumb_n0_s1gn4tur3_cr0ss_4rt1f4ct}
```

## 07 · Key takeaways

A protocol can carry unexpected data in metadata fields. In defensive investigations, compare both payloads and header variation, and validate correlations with other evidence.

## 08 · Conclusion

16 DNS packets; associated 512-byte binary; local cross-artifact result recovered.
