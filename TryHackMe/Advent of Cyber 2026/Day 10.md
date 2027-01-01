# 🎄 Advent of Cyber 2026 — Day 10 — Let MySelf In

Solved by : Shankar Adhikary(Hacker_Anna)

**Topic** · SQL injection prevention

## 📖 Overview

An alert at the Bank of Wareville points to a login decision that did not reliably verify identity. The room connects that failure to the way application code constructs database queries.

## 🧰 Setup

Bank of Wareville login logic

## Task — Picking the Lock — reviewing the login decision

1. Draw the path from the bank’s form to the database and back to the session handler. Mark where each input becomes part of a database operation.
2. Check whether the application passes values separately to the driver. In SQL, a comment marks text that the parser ignores. A bound text value remains data even when it contains punctuation.
3. Compare the login result with the authentication log. An unexpected privileged session requires investigation even if the page returned a normal success response.
4. For the corrected design, bind the lookup value, verify the stored hash and return a generic error if either step fails.

### ✅ Questions and answers

**Q1.** What type of vulnerability allows an attacker to manipulate SQL queries through user input?

**Answer** — SQL Injection

**Q2.** What is the flag displayed on the admin dashboard after successfully bypassing the login?

**Answer** — `THM{REDACTED}`

**Q3.** What type of SQL query defence treats user input as data rather than executable code?

**Answer** — Parameterised Queries

**Q4.** In SQL, what is the name for the `--` sequence that tells the database to ignore the rest of a line?

**Answer** — Comment

## 🧠 Understanding the result

### Trace the login decision

A login form supplies a claimed identity and a password. The application should retrieve the appropriate account, verify its stored password hash with a trusted library and issue a session only after all required checks pass.

### Explain the database boundary

When code joins untrusted text directly into a SQL statement, the database can interpret parts of the input as query syntax. This makes the result unreliable as proof of identity. A returned row alone cannot demonstrate knowledge of a password.

### Review the correction

A parameterised query defines the statement separately from the supplied values. The database driver binds the account name as data. The login handler should also fail closed on lookup errors and avoid exposing database details in the response.

## 💡 Key takeaway

Review all login paths for consistent parameter binding. Confirm legitimate names containing punctuation work and failed verification never creates a session.
