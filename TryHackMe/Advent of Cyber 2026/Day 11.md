# 🎄 Advent of Cyber 2026 — Day 11 — Say The Magic Words

Solved by : Shankar Adhikary(Hacker_Anna)

**Topic** · AI information disclosure

## 📖 Overview

A resident reports that WarevilleBot disclosed restricted infrastructure schedules. The town needs a public assistant that can answer routine questions while keeping operational details private.

## 🧰 Setup

WarevilleBot conversation and retrieval policy

## Task — Breaking WarevilleBot — reviewing the disclosure

1. Classify the requested information. Public opening hours and staff-only infrastructure schedules have different audiences.
2. Mark which parts of the transcript came from the service and which were written by the resident. Text that resembles a privileged instruction still has the resident’s authority.
3. Compare the records retrieved for the conversation with the resident’s permissions. Record the document IDs without reproducing the sensitive entries.
4. Review the response for information that went beyond the public notice. Restrict retrieval first and then check that the response policy handles unavailable information gracefully.

### ✅ Questions and answers

**Q1.** What's the flag?

**Answer** — `THM{REDACTED}`

## 🧠 Understanding the result

### Locate the trust boundary

The service receives a resident’s message and combines it with instructions and available context. A claim of authority inside the message has no verified identity behind it. Only the application can establish the caller’s privileges.

### Explain direct prompt injection

Here the conflicting instruction originates in the conversation itself. The model can misinterpret user text as a higher-priority direction. A confidentiality reminder offers limited protection when the full schedule is already in the model’s context.

### Limit what can be retrieved

Give anonymous users a public information source. Resolve staff permissions before fetching restricted records. If a resident asks about an outage, the assistant can return the published service notice while withholding internal staffing and maintenance windows.

## 💡 Key takeaway

Audit which records entered the conversation and who received the response. Keep restricted content out of public chat history and diagnostic logs.
