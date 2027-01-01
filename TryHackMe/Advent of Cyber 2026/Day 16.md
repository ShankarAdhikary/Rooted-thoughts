# 🎄 Advent of Cyber 2026 — Day 16 — Footprints in the Snow

Solved by : Shankar Adhikary(Hacker_Anna)

**Topic** · SSH incident detection

## 📖 Overview

Repeated SSH failures appear on a forgotten Wareville server. The investigation needs to distinguish unsuccessful guesses from an accepted sign-in and establish the earliest confirmed time of access.

## 🧰 Setup

Linux log archive `/var/log/auth.log.1`

## Task 2 — SSH authentication basics

1. Identify the host, timestamp and sshd process in a log entry. Separate the remote address from the account name.
2. Compare an invalid-user event with a recognised account that failed authentication. The server records different reasons for rejection.

## Task 3 — Brute-force attacks — detection

1. Group failed events by remote address and time window. Look for many failures spanning several names.
2. Distinguish the tool named in the room from the evidence in the logs. Repeated failures alone cannot identify the exact software used.

### ✅ Questions and answers

**Q1.** Which tool do attackers regularly use for brute-force attacks?

**Answer** — `hydra`

## Task 4 — Reading authentication logs

1. Work on a copy of the rotated authentication log. Keep timestamps and process IDs intact.
2. Read failures and successes together so an accepted login is visible in context. Check the time zone before correlating with another machine.

~~~bash
grep -E "Failed password|Accepted password" /var/log/auth.log.1
~~~

## Task 5 — Investigating the compromised server

1. Restrict the timeline to the recurring address. List the distinct targeted accounts alphabetically.
2. Compare the invalid-user messages with the accepted entry. Use the earliest matching acceptance as the room’s timestamp.
3. Preserve the surrounding session events for incident review.

### ✅ Questions and answers

**Q1.** Was the server actually under a brute-force attack? (Yea/Nay)

**Answer** — `Yea`

**Q2.** Which IP address was used for the brute-force attack?

**Answer** — `192.168.130.54`

**Q3.** Which users were targeted by the brute-force attack? List them in alphabetical order.

**Answer** — `it-admin`, `it-backup`, `it-support`

**Q4.** Which of the user accounts actually exists on the system?

**Answer** — `it-support`

**Q5.** When was the active user's password first cracked during the brute-force attack?

**Answer** — `2026-07-28 10:27:29`

## 🧠 Understanding the result

### Build a timeline

Review the rotated log for `Failed password` and `Accepted password` entries. Retain full timestamps, source address, account and outcome. Keep the original log order when several entries fall within the same second.

### Compare the account names

The failures cluster around `192.168.130.54` and three names, `it-admin`, `it-backup` and `it-support`. The invalid-user wording separates names the server did not recognise from a failed password for a recognised account.

### Locate the first success

The first reported acceptance for `it-support` was at `2026-07-28 10:27:29`. Confirm that the source matches the failure sequence. This is the earliest observed successful login in the evidence. The log cannot establish precisely when someone learned the password.

## 💡 Key takeaway

Preserve surrounding session logs, revoke suspect access and review activity after the accepted event. Protect remote access with MFA and alert on failures followed by success.
