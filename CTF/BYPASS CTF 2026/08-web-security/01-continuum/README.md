[Team ARMOUR](../../README.md) / [Web Security](../README.md) / 08.01

# Continuum

**250 points** · Role separation

## 01 · Problem

An incident console separates the operators monitoring upstream services from the staff managing the platform. A misleading flag appears before the actual result.

## 02 · Given files

Interactive browser challenge. No offline application bundle is included.

## 03 · Technical overview

1. Map the two roles to their responsibilities. An operator dashboard describes service health, while the management view controls the platform.

2. Distinguish an old diagnostic value from the terminal result. The legacy entry explicitly identifies itself as a decoy.

3. A defensive regression test should exercise the same management decision under both roles and confirm that the operator receives no privileged data.

## 04 · Scripts and commands

No standalone script is included for this entry.

## 05 · Output

The result was recorded in the browser. No terminal transcript is available.

## 06 · Flag

```text
BYPASS_CTF{c0nt1nuum_14dd87f530c04a9c5110}
```

## 07 · Key takeaways

Validate permissions at the service that owns the decision.

## 08 · Conclusion

The recorded answer belongs to the final console state. The legacy value was discarded.
