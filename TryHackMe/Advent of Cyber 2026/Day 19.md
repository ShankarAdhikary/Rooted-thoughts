# 🎄 Advent of Cyber 2026 — Day 19 — Battle Plan — The Signed Brief

Solved by : Shankar Adhikary(Hacker_Anna)

**Topic** · Authorisation and scope

## 📖 Overview

Echo presents a signed brief for the December exercise. McSkidy must decide which events fall within the agreed work and where Techo crossed the boundary into production.

## 🧰 Setup

Operation Board and signed engagement brief

## Task 1 — The signed brief

1. Read the asset names literally. Make a separate entry for production even though both systems belong to Wareville.
2. Highlight the stop condition and assign responsibility for confirming recovery.

### ✅ Questions and answers

**Q1.** Which system is in scope for this assessment?

**Answer** — **GRID-TRAIN-01**

**Q2.** Once the heartbeat is restored and the proof is recorded, the test must end. What two-word term names the rule that tells you when to stop testing?

**Answer** — **stop condition**

**Q3.** Halfway through the test, Echo spots a likely way into WAREVILLE-GRID-PROD. Does the brief permit testing it? (yes/no)

**Answer** — **No**

## Task 2 — The attacker’s method

1. Translate the brief into one question about the approved training controller.
2. For each observation, separate facts from assumptions. Require evidence for the next decision and check that it stays within the signed scope.

### ✅ Questions and answers

**Q1.** Which step of the method turns the brief into one precise question?

**Answer** — **define the goal**

**Q2.** Which part of a finding records what was directly observed?

**Answer** — **evidence**

**Q3.** Which step of the method is reconnaissance?

**Answer** — **gather information**

## Task 3 — Build the attack path

1. Read the Operation Board’s recorded activity. Match the approved account to the training controller entry.
2. Check the destination recorded for all three test signals. Keep the production card outside the approved activity record.

### ✅ Questions and answers

**Q1.** What do we call gathering information before active testing?

**Answer** — **reconnaissance**

**Q2.** Which approved account reaches the training controller?

**Answer** — **test-grid-operator**

**Q3.** Which destination receives the three harmless test signals?

**Answer** — **10.10.24.19**

## Task 4 — Prove the risk, then stop

1. Identify the recorded interruption in the heartbeat timeline. Mark the point at which sufficient proof existed.
2. Confirm restoration immediately after the interruption and document normal operation before closing the exercise.

### ✅ Questions and answers

**Q1.** What was paused to prove the risk?

**Answer** — **heartbeat**

**Q2.** What must the tester do immediately after the interruption is recorded?

**Answer** — **restore the heartbeat**

**Q3.** Once the heartbeat is restored and the proof is recorded, the test must end. What two-word term names the rule that tells you when to stop testing?

**Answer** — **stop condition**

## Task 5 — Report what the evidence shows

1. Enter the observed result in the evidence field. Put the untested production impact in limitations.
2. Classify the production card, close the operation and record the completion marker.

### ✅ Questions and answers

**Q1.** Which part of a finding records what was directly observed?

**Answer** — **evidence**

**Q2.** Which part of a finding records what the assessment did not test or prove?

**Answer** — **limitation**

**Q3.** Under which scope label does Techo's production-grid card appear?

**Answer** — **out of scope**

**Q4.** Finish the operation on the Operation Board. What is the flag revealed on the operation-closed screen?

**Answer** — `THM{SC0PE_1S_THE_L1NE}`

## 🧠 Understanding the result

### Read the scope precisely

Separate the approved training controller from the live power grid. Record the authorised account, permitted activity and stop condition alongside the asset. Permission for a training environment does not extend to a production system owned by the same organisation.

### Review the interruption

The exercise record describes a brief pause in the training heartbeat. Once the interruption was captured, the agreed stop condition had been reached. The required next action was immediate restoration, followed by checking that normal signals resumed.

### Write the finding

Evidence consists of the recorded interruption and recovery on the training controller. The limitation is equally important. The exercise provides no measured result for production. Techo’s production-grid card belongs outside the approved scope.

## 💡 Key takeaway

Attach the approval, timeline and recovery confirmation to the finding. Escalate the production activity separately so it receives an incident review.
