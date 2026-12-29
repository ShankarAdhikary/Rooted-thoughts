[Team ARMOUR](../../README.md) / [Hardware](../README.md) / 07.02

# firefly pager

**150 points** · Static firmware inspection and control-flow reasoning

## 01 · Problem

A 417-byte synthetic ARM Cortex-M0 firmware contains a genuine output routine and a convincing decoy. The objective is to determine which result belongs to the fictional device’s reset-reachable output path.

## 02 · Given files

- [handout.zip](challenge/handout.zip) · 767 bytes

## 03 · Solution notes

1. The nested archive contains a raw ARM firmware image rather than an ELF program. It has no symbol table or operating-system loader metadata. The challenge describes Thumb execution at a zero-based load address.

2. The vector table is a useful format-level starting point. In Cortex-M firmware, its first two words represent the initial stack pointer and reset vector, rather than ordinary instructions. The reset vector convention also indicates the instruction-set state.

3. A static control-flow analysis distinguishes routines that are reachable after reset from code that is present but irrelevant. Reachability alone is not sufficient: the analyst must also establish how the result flows through the modeled program.

4. The trace identifies a decoy string stored in a temporary buffer; that buffer is not the one used by the final synthetic transmission. A separate routine produces the output consumed by the simulated device interface.

## 04 · Scripts and commands

[check_file.py](check_file.py) · Checks the input fingerprint and file structure.

```bash
python3 check_file.py
```

## 05 · Output

[Captured output](output.txt)

```text
handout.zip 767 bytes
SHA-256 d5313b4e0c416060683370692f68f49dbe6da3c0bed0b5ca8e3ad5f85585c93e
Members 1
Uncompressed bytes 417
handout/firefly_pager.bin 417
```

## 06 · Flag

```text
BYPASS_CTF{F0LLOW_THE_C4LL_GR4PH}
```

## 07 · Key takeaways

A plausible string or function name does not establish program behavior. Follow reachability and the movement of data; distinguish static findings from observed execution.

## 08 · Conclusion

417-byte toy firmware; initial vector-table fields present; distinct decoy and actual data-flow paths; recorded output length 33 bytes.
