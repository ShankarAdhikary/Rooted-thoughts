# 🎄 Advent of Cyber 2026 — Day 18 — Homemade

Solved by : Shankar Adhikary(Hacker_Anna)

**Topic** · Windows incident response

## 📖 Overview

An outbound connection alert starts the investigation. Several programs in the timeline are ordinary Windows utilities. Their parent processes, destinations and file activity explain why the sequence deserves attention.

## 🧰 Setup

Sysmon EVTX records in Event Viewer

## Task 2 — Living off the land

1. List each executable in the alert with its publisher and usual purpose. Compare the observed role of each utility with its normal administrative use.
2. Use the LOLBAS catalogue to classify the activity. A signed executable can appear in suspicious activity.

### ✅ Questions and answers

**Q1.** What is the name of the project that catalogs known Windows LOLBins and their documented abuse techniques?

**Answer** — **LOLBAS**

## Task 3 — From phishing to execution

1. In Event Viewer open the saved Sysmon log. Filter for Event ID 1 and select the PowerShell event.
2. Read ParentImage and ProcessGuid. Inspect the decoded script as plain text offline and record the remote destination without opening it.
3. Compare the process time with the related network event.

### ✅ Questions and answers

**Q1.** Which process is the parent of `powershell.exe` in the Sysmon log?

**Answer** — **explorer.exe**

**Q2.** After decoding the Base64 command, what URL does the script attempt to download from?

**Answer** — `hxxp://179[.]197[.]236[.]7/update.ps1` (defanged)

**Q3.** Which PowerShell command did the attacker use to run the downloaded script directly in memory?

**Answer** — **IEX**

## Task 4 — Downloading the malicious executable

1. Review the certutil process record alongside Event ID 11. Match the creating process to the file event using its GUID.
2. Read TargetFilename and preserve the complete path. Check separately for process-creation evidence before concluding the file ran.

### ✅ Questions and answers

**Q1.** What certutil flag combination is being abused here to download a file instead of caching a certificate?

**Answer** — [Operational detail omitted]

**Q2.** Where is the file written to disk as a result of the command?

**Answer** — **C:\Windows\stage2.exe**

## Task 5 — Keeping access

1. Locate the scheduling utility in process creation records. Compare its time with the task registration log.
2. Read the task principal and distinguish the registering user from the identity under which the task runs.

### ✅ Questions and answers

**Q1.** What native Windows utility is used to establish persistence in this stage?

**Answer** — **schtasks.exe**

**Q2.** What user context does the scheduled task run as?

**Answer** — **SYSTEM**

## 🧠 Understanding the result

### Start with process creation

Filter for Sysmon Event ID 1. The reported parent of `powershell.exe` is `explorer.exe`. Record the user, image, ProcessGuid and timestamp. An interactive launch is common, so the parent alone is weak evidence.

### Correlate network and file activity

Compare Event ID 3 network connections with the process timeline. The reference identifies `179.197.236.7` as the remote host. Event ID 11 records file creation. Look for the reported `C:\Windows\stage2.exe` and record its creating process. A created file alone does not establish execution.

### Evaluate persistence

The later appearance of `schtasks.exe` warrants a review of Task Scheduler records. Check the registered action, trigger and account. The reported task runs as SYSTEM, which raises the impact of any unauthorised action it launches.

## 💡 Key takeaway

Preserve task definitions and logs before containment. Review other endpoints for the same sequence and verify that the unwanted task no longer runs after remediation.
