# 🎄 Advent of Cyber 2026 — Day 17 — Unwrap the Evidence

Solved by : Shankar Adhikary(Hacker_Anna)

**Topic** · Digital forensics

## 📖 Overview

A recovered file has lost its identifying header. McSkidy needs to determine its format, recover the image and explain why the visible photograph accounts for only part of the evidence.

## 🧰 Setup

A working copy of `grid_dump`, file, xxd, ExifTool and Binwalk

## Task 2 — Bringing the evidence back to life

1. Run `file grid_dump` on the original evidence and record the initial classification. Create a working copy with `cp grid_dump repaired.jpg`. The extension alone does not repair the file.
2. Inspect the copy with `xxd -l 32 repaired.jpg`. Use the surviving JFIF text to identify the expected file format.
3. In a hex editor overwrite the damaged first three bytes on the duplicate. Preserve the offsets of the remaining bytes. Save and run `file repaired.jpg` to verify the result.
4. Open the repaired image in an isolated viewer and record the operation name.

### ✅ Questions and answers

**Q1.** When you first run the `file` command on the evidence (before repairing it), what does the system report the file type as?

**Answer** — **data**

**Q2.** What type of file is the evidence?

**Answer** — **JPEG**

**Q3.** What is the full magic byte signature (in hex) you restored to revive the evidence file?

**Answer** — **FF D8 FF**

**Q4.** What did the bandits name this operation?

**Answer** — **OPERATION-BLACKOUT**

## Task 3 — What the file remembers

1. Run `exiftool repaired.jpg` and locate Date/Time Original. Distinguish it from the filesystem modification time created by the repair.
2. Read latitude and longitude together with their hemisphere markers. Compare the pair with an offline map and record the city.

### ✅ Questions and answers

**Q1.** What is the original date and time the `grid_dump` photo was taken? (Format: `YYYY:MM:DD HH:MM:SS`)

**Answer** — **2026:12:15 03:47:22**

**Q2.** Paste the GPS coordinates into a mapping service. Which city do they point to?

**Answer** — **London**

## Task 4 — The Bandits’ hidden stash

1. Review `binwalk repaired.jpg` for a separate archive signature. Record its offset and file type.
2. Compare the archived note’s reported server address with network evidence. Keep the instruction in the note as evidence of intent, without acting on it.

### ✅ Questions and answers

**Q1.** What password did you find hidden inside the file?

**Answer** — [Sensitive value omitted]

**Q2.** According to the `binwalk` output, what type of file is hidden inside the image?

**Answer** — **ZIP**

**Q3.** According to the recovered note, what is the IP address of the GET Bandits' control server?

**Answer** — **10.10.13.37**

**Q4.** According to note what must be powered off?

**Answer** — **grid lockout**

## 🧠 Understanding the result

### Identify and repair a copy

Hash and preserve the original. Inspect the first bytes of a duplicate with `xxd -l 32 grid_dump`. The surviving JFIF text points to JPEG. Restore the damaged leading bytes to `FF D8 FF` on the copy and confirm that `file` now recognises a JPEG.

### Interpret the metadata

ExifTool reports `OPERATION-BLACKOUT`, an original timestamp of `2026:12:15 03:47:22` and coordinates associated with London. Record the timestamp as stored. A missing time zone makes a direct comparison with UTC logs uncertain.

### Account for the extra data

Binwalk identifies a ZIP archive within the recovered material. The archived note associates `10.10.13.37` with a control server and refers to the grid lockout. Those are leads from the note. Confirm actual communication separately in network records.

## 💡 Key takeaway

Keep hashes of both versions and document each changed offset. Retain the archive and note separately so reviewers can reproduce the chain of evidence.
