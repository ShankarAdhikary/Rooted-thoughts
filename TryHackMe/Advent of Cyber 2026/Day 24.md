# 🎄 Advent of Cyber 2026 — Day 24 — Merry Christmas, Ya Filthy Animal — The Final Showdown

Solved by : Shankar Adhikary(Hacker_Anna)

**Topic** · Final revision game

## 📖 Overview

Techo has four escape routes. Each board revisits a week of Wareville’s investigation. Clearing the board locks that route, so the objective combines accurate shots with remembering what each piece of evidence means.

## 🧰 Setup

Four route boards and randomised quiz shots

> Questions and answer positions vary by run. Every second shot offers A, B and C. A correct hit clears nearby pegs. If you run out of balls, answer the bonus question for another shot.

## Route 1 — The Phishing Pier

1. Read the board before aiming. Use normal shots to reach groups of pegs and bank off a wall when the direct route is blocked.
2. On a question shot, compare the displayed identity with the sender address and link destination. Pick the answer that matches the evidence.

## Route 2 — The Web Portal Tunnel

1. Separate browser questions from server questions. HTML describes structure, CSS controls presentation and JavaScript handles interaction.
2. For a web exchange, identify who sent each field. User-Agent belongs to the request and the status code belongs to the response.

## Route 3 — The SOC Blind Spot

1. Choose the evidence that directly answers the question. Packet captures document traffic and SSH acceptance records document successful authentication.
2. For Sysmon questions, map IDs 1, 3 and 11 to process creation, network connections and file creation respectively.

## Route 4 — The Cloud Uplink

1. For IAM questions, distinguish trusted principals from permitted actions. For agent questions, distinguish external content from the owner’s instructions.
2. Clear the remaining pegs and confirm all four routes are locked. Record the final completion flag.

### ✅ Questions and answers

**Q1.** Completion flag

**Answer** — `THM{A0C_2026_C0mpl3t3}`

## 💡 Key takeaway

Review missed questions by topic. For each one, name the evidence or control that supports the answer. This remains useful when the next run changes the order.
