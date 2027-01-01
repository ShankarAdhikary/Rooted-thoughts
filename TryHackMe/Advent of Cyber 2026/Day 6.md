# 🎄 Advent of Cyber 2026: Day 6, The Machine Behind the Message

**Solved by:** Shankar Adhikary(Hacker_Anna)

> McSkidy is convinced a human did not write the phishing email that emptied Wareville. The personalisation was too precise and the volume too fast for any person.

**Topics:** Large language models · Next-token prediction · AI-assisted phishing analysis · AI-assisted security research

---

## 📖 Overview

The phishing campaign that emptied Wareville personalised every email by name, role and manager. This room explains the technology that makes that possible, then shows how defenders can use the same technology.

**Learning objectives**

- Explain how a large language model (LLM) generates text
- Define next-token prediction
- Use an LLM for security research and email analysis

## 🧰 Setup

Open the AI assistant panel with the **Open Agent** button at the top of the task. The room uses two agents:

| Agent | Full name | Used in |
|---|---|---|
| **ELF** | Everyday Language Friend | Task 2: exploring how LLMs work |
| **AIDE** | AI Investigation and Detection Engine | Task 3: phishing analysis and research |

---

## 🧠 Task 2: How LLMs generate text

### Next-token prediction

An LLM works like phone autocomplete at a much larger scale. It is trained on billions of sentences, so it learns which words tend to follow others and what a professional HR email sounds like.

When the attacker gave the model an employee's name and job title, it did not think or understand. It **predicted**:

1. It reads everything in the message so far.
2. It picks the single most probable next **token**. A token is roughly one word, though short common words can share a token and long words can split into several.
3. It adds that token to the message and repeats until the email is complete.

### The transformer

LLMs are built on the **transformer** architecture. Older systems read text word by word, left to right. A transformer reads the whole input at once and considers every word in relation to every other word. This kept each phishing email coherent from opening to sign-off, with the name, role and manager consistent throughout.

### Hallucination

Because the model predicts *probable* text and does not look up facts, it can produce something that sounds correct but is wrong, such as a phone number that doesn't exist or a policy that was never written. This is called **hallucination**. It comes from how the technology works, so it can't be simply patched away. **Fluent and confident does not mean accurate.**

### Hands-on with ELF

Prompt used:

```text
Write a short out-of-office message for the Christmas period.
```

ELF produced fluent, naturally structured sentences. This is next-token prediction producing text that matches the pattern of professional messages in its training data.

I also asked ELF how next-token prediction works, and its answer ended with a specific closing phrase (see the answers section).

---

## 🔎 Task 3: Using AIDE for security work

### Part 1: Phishing email analysis

I gave AIDE this prompt first:

```text
I will send you an email. Analyse whether it is phishing and explain why.
```

AIDE confirmed it was ready, and I pasted in the phishing email as text.

**Email sample (from the lab):**

```text
From: townhall@warevile.thm
To: sarah@wareville.thm
Subject: 🎄 You've Earned It: A Fully Paid December Off!
...
please click the link below before this Friday:
  [*] https://tbfc-holiday-2026.thm/confirm
```

**Red flags found**

| Red flag | Detail |
|---|---|
| **Sender mismatch** | `warevile.thm` is missing a letter compared with the real `wareville.thm`. This is **typosquatting**. |
| **Suspicious link** | The link points to `tbfc-holiday-2026.thm`, not the town's own domain. |
| **Urgency and reward** | A "fully paid December off" gift, with a deadline of "before this Friday". |

This email is easy to analyse, but LLMs are also good at spotting more sophisticated phishing, and they do it much faster than humans. Security teams use the same approach to triage large numbers of emails, scripts and events.

### Part 2: Security research with multi-stage prompting

McSkidy needs to secure Wareville Harbour but has never secured a harbour before. Instead of jumping to the last question, I built up the topic in stages:

1. `What is Wareville Harbour?` gives a rough idea of how the harbour operates.
2. `What services are most critical to protect there?` summarises what to secure first.
3. `How can attackers exploit each of these services?` gives actionable detail on what to prepare for.

Digging deeper on the lighthouse sensor revealed the flag.

**Why this order matters:** understanding the problem first helps you guide the model and spot its hallucinations. Rushing straight to question 3 makes it harder to judge whether the answer is right.

### How does AIDE know this?

- **Training data:** LLMs learn from millions of documents, including examples of malicious emails.
- **Web search:** some LLMs can search for up-to-date information.
- **Connectors and plugins:** LLMs can be integrated with Google Drive, Gmail, Teams and other apps to find answers in internal documentation.

---

## ✅ Answers

<details>
<summary>⚠️ Spoilers: click to reveal</summary>

| Question | Answer |
|---|---|
| What does an LLM predict at each step to generate its output? | `next token` |
| What do we call it when an LLM produces something that sounds correct but is wrong? | `hallucination` |
| ELF's closing phrase when asked how next-token prediction works | `one token at a time` |
| What suspicious URL did AIDE highlight? | `https://tbfc-holiday-2026.thm/confirm` |
| What attack made the sender look trusted? | `Typosquatting` |
| Flag for securing the lighthouse sensor | `THM{REDACTED}` |

</details>

---

## 🧠 Key Takeaways

- **LLMs predict; they don't understand.** Each token is chosen as the most probable continuation of what came before.
- **Attackers scale with the same tools.** Personalised phishing at volume is cheap with an LLM, so "it looks well written" no longer says anything about whether it is safe.
- **Fluent is not the same as accurate.** Hallucinations sound confident, so verify important claims.
- **Defenders can use LLMs too:** for phishing triage, research and summarisation.
- **Learn the topic yourself.** Multi-stage prompting works best when you understand enough to catch the model's mistakes. Over-trusting AI without knowing the subject is risky.
- **Check sender domains carefully.** One missing letter (`warevile` vs `wareville`) is enough to fool a quick read.
- **Be careful what you paste.** Treat prompts to external AI tools like any other data sharing, and don't paste sensitive or confidential material into them.

---

*Writeup for learning purposes, based on a TryHackMe Advent of Cyber 2026 lab. The flag is redacted on purpose.*
