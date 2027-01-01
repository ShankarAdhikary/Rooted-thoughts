# 🎄 Advent of Cyber 2026 — Day 8 — Behind Every Door

Solved by : Shankar Adhikary(Hacker_Anna)

**Topic** · Web configuration

## 📖 Overview

The GET Bandits encounter a Gazette website with an administration area missing from its public navigation. The more serious finding is that configuration material was published alongside public content.

## 🧰 Setup

Gazette deployment and access records

## Task 2 — What is a hidden folder?

1. Compare the Gazette’s public menu with the deployment inventory. An unlinked directory can still be served by the web application.
2. Classify each item as public content, management functionality or private configuration. Assign an owner to each category.
3. Check which category requires a signed-in administrator and which should never be sent to a browser.

### ✅ Questions and answers

**Q1.** What do we call it when a tool tries thousands of folder or file names to find unlinked ones?

**Answer** — `Directory brute-forcing`

## Task 3 — Using Gobuster — interpreting the recorded findings

1. Read the lab result as a list of observations. Separate a reported path from evidence that someone was allowed to view protected records.
2. Record the management page and the configuration exposure as two separate findings. A login page may be intentionally visible while its functions remain restricted.
3. Review the web server’s publication rules and remove private settings from the release package. Verify that cached versions have also expired.

### ✅ Questions and answers

**Q1.** Path of the hidden admin panel Gobuster discovered

**Answer** — `/admin`

**Q2.** Admin password disclosed in `config.env`

**Answer** — [Sensitive value omitted]

**Q3.** Flag after logging in to the admin dashboard

**Answer** — `THM{REDACTED}`

## 🧠 Understanding the result

### Review the deployment boundary

Compare the release manifest with the list of files intended for visitors. Templates and static images may belong in a release. A runtime configuration file such as `config.env` can contain private settings and needs a separate storage location.

### Separate the findings

The management interface needs server-side access checks even if nobody links to it. The exposed configuration is a second issue. Removing the file leaves any previously disclosed values usable until the owner rotates them.

### Establish impact

Look at retained web logs for responses that served the configuration. Compare dates with administrative sign-ins and changes. A successful file response supports possible disclosure. It cannot establish who subsequently used the information.

## 💡 Key takeaway

Rotate affected credentials, remove cached copies and restrict published files to an explicit allowlist. Check the next release manifest for private configuration.
