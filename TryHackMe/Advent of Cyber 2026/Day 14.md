# TryHackMe Writeup: The Pickpocket (Advent of Cyber 2026, Day 14)

**Author:** Shankar Adhikary (Hacker_anna)

**Room Name:** The Pickpocket
**Difficulty:** Beginner / Intermediate
**Time to Complete:** ~30 minutes
**Link to Room:** [The Pickpocket on TryHackMe](https://tryhackme.com/room/the-pickpocket)
**Date Completed:** [Insert Date]

---

## Overview

This room explores the mechanics of info stealers, a common type of malware that silently harvests sensitive data, specifically browser-saved credentials, from a victim's machine. It shows how easily browser-stored passwords can be exposed and highlights practical habits, such as using a password manager and MFA, that reduce this risk.

### Learning Goals

- Understand the difference between various malware families.
- Explain why browser-stored passwords are vulnerable to local malware.
- Identify the three most effective user-level defenses against credential theft.
- Observe an info stealer in action and verify how a password manager blocks it.

---

## Task 1: Introduction

**Objective:** Connect to the practice machine.

I launched the VM through the TryHackMe interface. No manual credential setup was required. The environment included a terminal on the desktop and a quarantined directory (`~/recovered-tool`) containing the simulated tool.

---

## Task 2: What Is Malware?

**Objective:** Define malware and categorize its types.

**Definition in my own words:** Malware is software built to work against the user's intent. Regular software helps a user reach a goal, while malware subverts the system to steal data, disrupt operations, or gain unauthorized access, often without being noticed.

**Main types of malware:**

- **Virus:** Attaches to legitimate files and spreads when those files are run.
- **Worm:** Self-replicates and spreads across networks without needing a host file.
- **Trojan:** Disguised as legitimate software; the user has to run it for it to activate.
- **Ransomware:** Encrypts or locks data and demands payment for the decryption key.
- **Spyware / Info Stealer:** Silently monitors activity and steals sensitive data such as passwords and cookies.
- **Adware:** Displays intrusive ads and tracks browsing habits.

**Myths corrected:**

- *"I'd know if I was infected."* Most successful malware is built to stay silent and keep normal system performance.
- *"It only comes from dodgy sites."* Malware also spreads through official-looking download pages, email attachments, and ads on reputable sites.
- *"Antivirus makes me safe."* Antivirus is a safety net, not a complete shield. New variants can slip past signature databases, so user behavior is a major line of defense.
- *"It only affects big companies."* Individuals hold valuable personal and financial data that is often less protected.

---

## Task 3: There's No Such Thing as Free Software

**Objective:** Understand infection vectors and why browser credentials are vulnerable.

**How info stealers spread:**

- **Cracked software:** Pirated versions of paid tools may have a stealer bundled into the installer.
- **Fake downloads:** Sites impersonating popular software serve malicious installers.
- **Misleading ads and SEO:** Attackers pay to place fake download links at the top of search results.
- **Email phishing:** Attachments or links that appear to come from trusted sources.

**Why browser passwords are exposed:** Browsers encrypt saved passwords, but the key needed to decrypt them is stored on the same machine so the browser can autofill forms. A program running as the user can request that key through the same system interfaces the browser uses, so it doesn't need to crack anything.

**The three defenses:**

1. **Password manager:** Stores credentials in an encrypted vault unlocked by a master password that isn't stored on disk.
2. **MFA (multi-factor authentication):** Requires a second factor, such as a code or push approval, so a stolen password alone isn't enough.
3. **Official sources only:** Download software from vendor websites or official app stores.

---

## Task 4: Catch It in the Act

**Objective:** Run the simulated info stealer and observe the results.

**Commands executed:**

```bash
# 1. Navigate to the quarantined tool directory
cd ~/recovered-tool

# 2. List contents to confirm the tool is present
ls

# 3. Run the stealer against the browser password store
./peek-passwords.sh

# 4. Run the stealer against the password manager vault
./peek-passwords.sh --target vault
```

**Browser test (`./peek-passwords.sh`):** [Describe what you observed in your terminal, in your own words.]

**Vault test (`./peek-passwords.sh --target vault`):** [Describe what you observed in your terminal, in your own words.]

**The flag:** `tryhackme{[insert_flag_from_your_terminal]}`

---

## Answers

**Task 2**
- Malware definition: malicious software
- Disguised malware type: Trojan
- Data-stealing type: Spyware

**Task 3**
- Alternative to browser storage: Password manager
- Second-step verification: MFA
- Location of the decryption key: Computer
- Is cracked software safe? Nay

**Task 4**
- Flag: `tryhackme{[insert_flag_from_your_terminal]}`
- Vault result: [Your observation]

---

## Takeaways

- **Browser autofill is a liability.** Storing passwords in the browser is like leaving house keys in the lock. A dedicated password manager is one of the highest-impact changes you can make.
- **MFA is essential.** Passwords get stolen. MFA keeps a stolen password from being enough on its own, so enable it on email, banking, and cloud accounts first.
- **Verify the source.** Check that a download comes from the official vendor site. A "free" version of paid software that looks too good to be true may contain a stealer.
- **Silent threats matter.** Malware doesn't need to crash your system to cause harm. Regularly review saved credentials and account activity.
- **Defenses have limits.** A password manager doesn't protect you if malware captures your master password as you type it. Keep your system patched, run up-to-date antivirus, and watch for signs of infection.

---

**Author:** Shankar Adhikary (Hacker_anna)
