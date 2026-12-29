[Team ARMOUR](../../README.md) / [Forensics](../README.md) / 02.01

# Last Light Dispatch

**200 points** · Packet reconstruction and chained evidence

## 01 · Problem

A damaged field recorder contains the final exchange between two fictional relay stations. The packet capture contains incomplete and duplicated data.

## 02 · Given files

- [Last_Light_Dispatch.pcap](challenge/Last_Light_Dispatch.pcap) · 1,619,500 bytes

## 03 · Solution notes

1. The initial PCAP analysis established that the capture contained 4,104 frames. Reassembling IPv4 fragments produced 2,053 UDP datagrams; the recovered control information described 55 data records.

2. CRC32 checks identified 108 corrupted transport records. Duplicate pieces with valid CRC values were resolved by comparing candidate assemblies with the expected SHA-256 digest. A matching assembly was decompressed to recover the initial dispatch.

3. The 55 ciphertext records were reconstructed in logical order. The intermediate forensic and mathematical puzzles involved coordinate calibration, dynamic programming, matching, archive fragmentation, erasure reconstruction and registration.

4. The final record was recovered after the preceding records had been validated. Maintaining canonical answers prevented propagation of errors through the chain.

## 04 · Scripts and commands

[check_file.py](check_file.py) · Checks the input fingerprint and file structure.

```bash
python3 check_file.py
```

## 05 · Output

[Captured output](output.txt)

```text
Last_Light_Dispatch.pcap 1619500 bytes
SHA-256 e4885fa6486adee783b0f04558a2e29ce30a90f42c6a3810ade74b4d15dcaadf
Captured frames 4104
IPv4 protocol 17 4104
```

## 06 · Flag

```text
BYPASS_CTF{last_light_dispatch_bc8fe783552f2afacf5b184c5fdb749d}
```

## 07 · Key takeaways

Reassemble fragmented traffic before interpreting application data. A valid local checksum is insufficient when multiple versions of a packet exist; independently validate the complete record.

## 08 · Conclusion

4,104 frames; 2,053 UDP datagrams; 108 corrupted records rejected; 55 records reconstructed.
