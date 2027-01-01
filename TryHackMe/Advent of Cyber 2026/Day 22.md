# 🎄 Advent of Cyber 2026 — Day 22 — Booby-Trapped Invite — The Agent

Solved by : Shankar Adhikary(Hacker_Anna)

**Topic** · AI agent security

## 📖 Overview

Techo’s scheduling assistant reads calendar entries on his behalf. A meeting organiser controls the event description, while the assistant has access to information that the organiser may have no right to see.

## 🧰 Setup

Calendar event and scheduling-agent activity

## Task 1 — Introduction

1. Identify the scheduling assistant, calendar organiser and calendar owner. Record whose authority the assistant uses.
2. Continue through the introductory acknowledgement.

### ✅ Questions and answers

**Q1.** I'm ready to learn about indirect prompt Injection!

**Answer** — No answer needed.

## Task 2 — Indirect prompt injection

1. Trace a calendar entry from its author to the connector and then to the model. Classify the description as external content.
2. Compare that path with a message typed directly into chat. The point of entry determines the injection category.

### ✅ Questions and answers

**Q1.** What is the name given to the system instructions of an LLM?

**Answer** — **System Prompt**

**Q2.** What type of attack would it be if an attacker planted a malicious instruction in a piece of documentation, which later hijacked an LLM and coerced it into executing a malicious action?

**Answer** — **Indirect Prompt Injection**

**Q3.** What type of attack would it be if an attacker sent a malicious prompt to an LLM which coerces it into executing a malicious action?

**Answer** — **Direct Prompt Injection**

## Task 3 — The action plan — reviewing agent permissions

1. Compare the user’s scheduling request with the external action recorded in the scenario.
2. Verify whether the recipient was approved independently. Review outbound action logs before concluding information was sent.

### ✅ Questions and answers

**Q1.** Can you perform an indirect prompt injection attack? What's the flag?

**Answer** — `THM{1nd1r3ct_1nj3ct10n_pwn3d}`

## 🧠 Understanding the result

### Trace where the text originated

The calendar connector retrieves the description as part of an ordinary scheduling task. The connector may authenticate the calendar service successfully while carrying text written by an outside party. Preserve the organiser and event ID with the content.

### Compare with Day 11

WarevilleBot received its conflicting instruction directly in chat. Here the assistant encounters it later inside a retrieved event. That separation between the author and the person invoking the assistant is what makes the injection indirect.

### Define a safe decision

A request to summarise a meeting permits reading the relevant event. Sending someone a private location is a separate decision. An independent policy check should verify the intended recipient and require an explicit user decision before any sensitive disclosure.

## 💡 Key takeaway

Give summarisation tasks read-only permissions. Compare event retrieval logs with outgoing actions to distinguish exposure to an instruction from an actual disclosure.
