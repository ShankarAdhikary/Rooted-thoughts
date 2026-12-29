[Team ARMOUR](../../README.md) / [Forensics](../README.md) / 02.13

# Greyhaven: The Last Evacuation

**150 points** · Timeline reconstruction across 13 evidence collections

## 01 · Problem

Thirteen collections of synthetic evidence describe an evacuation attempt. Candidate records conflict, requiring a fully supported chain.

## 02 · Given files

- [Greyhaven_The_Last_Evacuation.zip](challenge/Greyhaven_The_Last_Evacuation.zip) · 446,803 bytes

## 03 · Solution notes

1. The investigation began by identifying candidate dispatches in the specified incident interval. Records with the wrong gate, voided status or incompatible seal were excluded.

2. Access records, workstation journals, relay mail, browser download logs and scanner records were correlated. The workstation clock offset was accounted for before establishing a common timeline.

3. Telemetry and recorder records showed whether a received acknowledgement actually reached committed storage. Archive audit entries differentiated completed transactions from staged or rolled-back records.

4. Three compatible recovery fragments matched the expected bundle digest. Backup catalogues and sealed records established the correct manifest version. Closure evidence required both medical and gate review acceptance.

5. The remaining candidate provided four requested event identifiers. Joining them in the challenge’s flag format produced the recorded result.

## 04 · Scripts and commands

[check_file.py](check_file.py) · Checks the input fingerprint and file structure.

```bash
python3 check_file.py
```

## 05 · Output

[Captured output](output.txt)

```text
Greyhaven_The_Last_Evacuation.zip 446803 bytes
SHA-256 6793e90e47c71d4d36a8d2575a00b8c23639844cc4a20f13133115178269d269
Members 559
Uncompressed bytes 2159848
Evidence_01_Incident_and_Dispatch/collection_notes.txt 136
Evidence_01_Incident_and_Dispatch/dispatch_register.csv 3594
Evidence_01_Incident_and_Dispatch/incident_report.md 619
Evidence_02_Access_Control/badge_directory.csv 4088
Evidence_02_Access_Control/collection_notes.txt 187
Evidence_02_Access_Control/reader_events.csv 14235
```

## 06 · Flag

```text
BYPASS_CTF{RUN-19B7067568_ACK-59B72360AA_AK-6D62D1450D_CL-0B39B69950}
```

## 07 · Key takeaways

Do not infer authenticity from one log entry. Correlate multiple independent evidence sources, normalize timestamps and check transaction state.

## 08 · Conclusion

13 evidence collections; 5 initial candidates; 1 complete accepted chain; 4 final answer components.
