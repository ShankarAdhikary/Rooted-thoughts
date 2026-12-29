[Team ARMOUR](../../README.md) / [Reverse Engineering](../README.md) / 03.05

# Jackson Gatekeeper

**100 points** · Stack-machine state reconstruction

## 01 · Problem

An abandoned fictional gate controller includes diagnostic records describing unfamiliar instructions.

## 02 · Given files

- [Jackson_Gatekeeper.bin](challenge/Jackson_Gatekeeper.bin) · 223,083 bytes

## 03 · Solution notes

1. The JGATE4 container includes a JSON specification followed by 7,200 bytes of bytecode. Five modules use different instruction encodings over 16-bit words.

2. The analysis compared before-and-after stack, register and program-counter states. The calibration examples established the behavior of sixteen instruction families in each model.

3. Twenty synthetic programs, four per module, were evaluated and their documented terminal states were compared with the expected archive integrity information.

4. The notebook contained twenty intermediate pages addressing reversible operations, finite-state machines, tomography, Boolean functions, modular arithmetic, parsing and optimization. Page 21 is the recorded terminal message.

## 04 · Scripts and commands

[check_file.py](check_file.py) · Checks the input fingerprint and file structure.

```bash
python3 check_file.py
```

## 05 · Output

[Captured output](output.txt)

```text
Jackson_Gatekeeper.bin 223083 bytes
SHA-256 3fb12de83dc32dc2c4e8b365288de2172f8d942a3291f33219722003d68baeaa
First 16 bytes 4a474154453400404b03007b226d6167
```

## 06 · Flag

```text
BYPASS_CTF{7h3_l47ch_k3p7_175_pr0m153}
```

## 07 · Key takeaways

Define the state of a stack-based model precisely and use calibration test cases to verify instruction semantics.

## 08 · Conclusion

5 modules; 20 programs; 20 intermediate notebook pages; terminal page 21; per-page digest validation reported.
