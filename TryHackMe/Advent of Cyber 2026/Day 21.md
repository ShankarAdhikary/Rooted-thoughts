# 🎄 Advent of Cyber 2026 — Day 21 — Top To The Stairs

Solved by : Shankar Adhikary(Hacker_Anna)

**Topic** · Linux privilege management

## 📖 Overview

Techo’s relay host brings a local privilege boundary into focus. A standard account has limited rights, while a process running as root can change system-wide settings. The trusted utility at the centre of this room is sudo.

## 🧰 Setup

Relay host package inventory and vendor notices

## Task 2 — From foothold to root

1. Compare an ordinary account with UID 0. Describe the change in authority as vertical escalation.
2. Distinguish file ownership from the identity of the person starting a program. SUID can change the effective identity of an executable process.

### ✅ Questions and answers

**Q1.** What is the name of the all-powerful Linux account, the one with user ID 0?

**Answer** — **root**

**Q2.** The Baron Samedit flaw abused the very command people trust to safely run things as an administrator. What is that command?

**Answer** — **sudo**

**Q3.** When the SUID bit is set on a program, it runs with the privileges of the file's ___, not the person who launched it.

**Answer** — **owner**

**Q4.** Moving straight up from an ordinary account to the admin account is called ___ privilege escalation.

**Answer** — **vertical**

## Task 3 — Finding the weakness — advisory review

1. Read the recorded sudo version and the distribution package revision separately.
2. Compare the historical Baron Samedit example with the advisory covering the relay host. Record the upstream fix and check vendor backports.

### ✅ Questions and answers

**Q1.** What sudo version is installed on Techo's box?

**Answer** — **1.9.15p5**

**Q2.** Which sudo command-line option does CVE-2025-32463 abuse to escalate to root?

**Answer** — [Operational detail omitted]

**Q3.** Configuration filename involved in the incident

**Answer** — [Operational detail omitted]

**Q4.** Which sudo release fixed CVE-2025-32463?

**Answer** — **1.9.17p1**

## Task 4 — The climb — incident review

1. Document the host’s potential exposure and preserve the available administrative logs.
2. Confirm the package upgrade and review changes to privileged accounts before returning the host to service.

### ✅ Questions and answers

**Q1.** Final flag from `/root/flag.txt`

**Answer** — `THM{Priv_escing_to_the_grid}`

## 🧠 Understanding the result

### Separate the two cases

The introduction uses Baron Samedit, CVE-2021-3156, as historical context. The relay host scenario concerns CVE-2025-32463. Keeping the identifiers separate matters because a patch record for the older issue cannot demonstrate coverage of the newer one.

### Understand the impact

The newer issue concerns how sudo handles an alternative filesystem root during privileged processing. A failure to keep untrusted configuration separate from privileged decisions can compromise the host. Local access is relevant to the risk assessment.

### Document remediation

Match the installed package build and operating system release against the distribution’s advisory. Vendors may backport fixes while retaining the upstream version number. Record the vendor’s fixed build and the package transaction showing the update.

## 💡 Key takeaway

Apply the vendor update and confirm the installed build against the advisory. Review privileged activity during the exposure window. Patching alone cannot determine whether prior misuse occurred.
