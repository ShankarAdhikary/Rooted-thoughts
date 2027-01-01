# 🎄 Advent of Cyber 2026 — Day 23 — IAM Home Alone

Solved by : Shankar Adhikary(Hacker_Anna)

**Topic** · AWS identity and access management

## 📖 Overview

The Power Plant’s AWS environment separates auditing from operations. McSkidy must explain why a person reviewing records should have a different set of permissions from someone authorised to change plant state.

## 🧰 Setup

Power Plant IAM policies, CloudTrail and service records

## Task 2 — Enumeration — reading the IAM inventory

1. Read the account inventory and count only IAM user rows. Roles and groups are separate principal or permission categories.
2. Record the inventory date so future changes do not invalidate the comparison.

### ✅ Questions and answers

**Q1.** How many IAM users are there in total in this account?

**Answer** — **6**

## Task 3 — Finding a way — audit permissions

1. Identify the role intended for review work. Compare its business purpose with the permissions documented for the role.
2. Separate who may use the role from what the role allows after authorisation.

### ✅ Questions and answers

**Q1.** What is the name of the first role you found?

**Answer** — **PowerPlantAuditRole**

## Task 4 — Escalation — separation of duties

1. Identify the operations role in the incident record. Record the presence of sensitive material without copying its value.
2. Document why access to a stored document should never confer operational authority. Assign remediation to the role and storage owners.

### ✅ Questions and answers

**Q1.** What is the access code you found inside the vault?

**Answer** — [Sensitive value omitted]

**Q2.** What is the name of the second role, the one found in the vault file?

**Answer** — **PowerPlantOpsRole**

## Task 5 — Unlock — confirming the result

1. Compare the recorded application response with the plant’s operational status. Preserve the completion marker separately from any access material.
2. Check the audit record for the time, principal and approved action.

### ✅ Questions and answers

**Q1.** What is the flag returned once the Power Plant is unlocked?

**Answer** — `THM{th3_f1n4l_sh0wd0wn}`

## 🧠 Understanding the result

### Map responsibilities

The reference names `PowerPlantAuditRole` and `PowerPlantOpsRole`. An auditor needs to read approved evidence. An operator may need to perform a narrowly defined action. Role names document intent, while the attached policies determine the permissions available.

### Read the policy layers

A role trust policy identifies which principals may assume it under specified conditions. Permissions policies describe actions and resources. Review resource policies and applicable explicit denies as well. Storing sensitive material in S3 makes access to the object itself an important decision.

### Reconstruct the audit trail

Correlate role-session records with the relevant S3 and Lambda activity using time, principal and request identifiers. Object reads and function invocations require appropriate CloudTrail data-event coverage. Missing coverage limits the conclusions that can be drawn from an empty search.

## 💡 Key takeaway

Separate audit and operational approvals, rotate exposed access material and retain data events for sensitive resources. Verify that audit permissions remain read-only.
