# 🎄 Advent of Cyber 2026 — Day 12 — Last Cookie Standing

Solved by : Shankar Adhikary(Hacker_Anna)

**Topic** · Concurrency and data integrity

## 📖 Overview

Wareville awards one investigation token for each eligible report. The portal recorded multiple awards for a single report. The central question is where the one-award rule should be enforced.

## 🧰 Setup

Incident Review Portal token ledger

## Task — Racing the Backend — reconstructing the ledger

1. Start with one report ID. Record its eligibility result, award count and starting balance as separate fields.
2. Order the recorded events by read, decision and commit. A worker can act on an outdated decision when another transaction commits between the read and the write.
3. Compare the number of committed awards with the number of distinct eligible reports. Any excess needs reconciliation even when all classifier results are correct.
4. For a corrected ledger, verify that a repeated delivery returns the original award ID. The balance should increase only on the first successful commit.

### ✅ Questions and answers

**Q1.** What type of vulnerability can happen when multiple requests interact with the same resource at nearly the same time?

**Answer** — `Race Condition`

**Q2.** What makes a race condition possible when several requests reach the same resource before the backend updates its state?

**Answer** — `Concurrency`

**Q3.** How many investigation tokens should one report generate?

**Answer** — `1`

**Q4.** What HTTP method is used to issue the token?

**Answer** — `POST`

**Q5.** Is the AI classifier the root cause of this vulnerability (yea/nay)?

**Answer** — `nay`

**Q6.** What flag is revealed after you generate multiple investigation tokens for the same report?

**Answer** — `THM{REDACTED}`

## 🧠 Understanding the result

### State the invariant

For a given report, the ledger may contain zero or one successful award. The classifier decides eligibility. The award service owns the separate responsibility of recording that decision exactly once.

### Read the timeline

Two workers can each read an earlier state in which a report has no award. If the check and the write occur separately, both decisions can appear valid in isolation. The duplicate becomes visible when the ledger is grouped by report identifier.

### Make the write atomic

Use a unique constraint on the report identifier in the award ledger. Commit the ledger entry and associated balance change together. If a retry finds an existing entry, return the recorded result without incrementing the balance again.

## 💡 Key takeaway

Reconcile balances against unique awards. A retry after a lost response should leave both the ledger count and the balance unchanged.
