[Team ARMOUR](../../README.md) / [Web Security](../README.md) / 08.02

# Paper Trail

**250 points** · Settings permissions

## 01 · Problem

A paper-trading application offers ordinary account and trading functions alongside restricted settings.

## 02 · Given files

Interactive browser challenge. No offline application bundle is included.

## 03 · Technical overview

1. Separate the ordinary trading permissions from the permission to read administrative settings. The existence of a logged-in account establishes identity alone.

2. List the intended outcomes for anonymous visitors, traders and administrators. Only the last role should receive the restricted settings.

3. For regression testing, check the response content as well as the visible page. A hidden menu item cannot enforce the policy.

## 04 · Scripts and commands

No standalone script is included for this entry.

## 05 · Output

The result was recorded in the browser. No terminal transcript is available.

## 06 · Flag

```text
bypass{f5b39799929fb13f268d5c13}
```

## 07 · Key takeaways

All representations of a protected resource need the same role check.

## 08 · Conclusion

The recorded result preserves the lower-case event prefix used by the application.
