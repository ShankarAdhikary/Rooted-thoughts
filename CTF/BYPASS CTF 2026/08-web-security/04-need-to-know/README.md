[Team ARMOUR](../../README.md) / [Web Security](../README.md) / 08.04

# Need To Know

**250 points** · Broken access control / missing server-side authorization

## 01 · Problem

A fleet operations dashboard displays routine statistics to an operator. The challenge examines whether administrative capabilities are protected by backend authorization or merely absent from the interface.

## 02 · Given files

Interactive browser challenge. No offline application bundle is included.

## 03 · Technical overview

1. The scenario involves a dashboard built with a framework that allows frontend components to reference server-side functions. Browser-delivered application resources are not a trusted security boundary.

2. The displayed interface distinguishes operator and administrator roles. An operator receives a limited dashboard, while administrative controls are not shown.

3. The vulnerability is that role-based presentation logic is not equivalent to role-based authorization. The analysis concluded that certain privileged server operations did not independently validate the requesting user’s permission.

## 04 · Scripts and commands

No standalone script is included for this entry.

## 05 · Output

The result was recorded in the browser. No terminal transcript is available.

## 06 · Flag

```text
bypass{f1c7d2bb1aa2a930fc7bf031}
```

## 07 · Key takeaways

Enforce trust at the server boundary, constrain privileged operations, protect secrets and verify security policy independently of the visible interface.

## 08 · Conclusion

The operator view hid the administrative controls, but the backend also needed to enforce the role boundary.
