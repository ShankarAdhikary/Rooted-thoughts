# 🎄 Advent of Cyber 2026 — Day 9 — Next Door Neighbour

Solved by : Shankar Adhikary(Hacker_Anna)

**Topic** · Object-level access control

## 📖 Overview

The Gazette stores private account notes. Its subscriber page uses a record identifier to choose whose information appears. McSkidy needs to explain how a signed-in reader could see information belonging to another subscriber.

## 🧰 Setup

Gazette subscriber records

## Task — The coat check

1. Read the example URL as a page name followed by a query string. The question mark separates the two parts.
2. Label the identifier as a record selector. In the access decision, list the authenticated reader, requested account and requested action separately.
3. Compare the Gazette’s handling of identity and ownership. A login establishes identity once, while each private record requires its own permission decision.
4. Document the expected outcomes for the owner, a different subscriber and an authorised employee. The last case needs an explicit permission rule.

### ✅ Questions and answers

**Q1.** Name of the parameter that decides which account is displayed

**Answer** — `user_id`

**Q2.** Flag stored in the head of security's account notes

**Answer** — `THM{REDACTED}`

## 🧠 Understanding the result

### Identify the two identities

The authenticated session identifies the reader. The `user_id` field identifies the requested account. These values answer different questions. The application must establish whether the reader has permission to view that particular account.

### Apply the coat-check analogy

A coat number tells the attendant where a coat hangs. The attendant still needs to verify the claim ticket. In the Gazette, the equivalent check is ownership or a documented staff permission covering the requested record.

### Define the expected result

A subscriber may read their own notes. Another subscriber should receive no private fields. A support worker may see only records within their assigned scope. Enforce this rule before serialising the response, including exports.

## 💡 Key takeaway

Scope database reads to the authenticated principal and record access decisions without copying private notes into logs.
