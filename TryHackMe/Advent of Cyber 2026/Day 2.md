# AOC Day 2: Key Under the Mat TryHackMe Writeup

**Written By:** Shankar Adhikary (Hacker_anna)
**Room:** Advent of Cyber 2026, Day 2: Key Under the Mat
**Platform:** TryHackMe (PassSec mini-game, accessed through the browser)
**Goal:** Understand why the compromised passwords failed, learn how attackers get them, and practise building and managing strong passwords.

---

## Background

Someone has broken into SleighTrack, Wareville's gift-tracking system, and changed shipment routes in three regions. McSkidy finds that the compromised elves used weak passwords:

- Elf Frosty: `snowflake123`
- Elf Jingle: `santa`
- Elf Tinsel: `wareville1`

The task is to understand why these passwords failed and how to make them stronger.

---

## Task 2: What Makes a Password Weak

Weak passwords are easy to remember, and easy to guess. Examples from the room:

- `123456`: a predictable number sequence
- `password`: a common dictionary word
- `sarah1990`: a name and birth year
- `qwerty`: a keyboard pattern
- `Fluffy99`: a pet name with a number

The room describes three common attacks:

- **Brute force:** trying every possible combination until one works.
- **Dictionary attack:** testing common words, leaked passwords and predictable variations.
- **Credential stuffing:** reusing leaked credentials from one service on other services.

**Answers:**

- Attack that uses leaked credentials on other services: `Credential stuffing`
- Type of weak password that follows a keyboard pattern: `Keyboard walk`

---

## Task 3: A Password Nobody Can Guess

A strong password depends on three things: length, randomness and uniqueness. The room shows a password improving step by step:

- `snowflake`: short and easy to guess
- `snowflake winter christmas santa`: longer, but the words are related
- `otter maple river cloud`: longer and unrelated words
- `otter!maple7river#cloud`: adds numbers and symbols

Length and randomness do most of the work. Substitutions like `P@ssw0rd!` don't help much, because password-cracking tools already try them.

**Answer:** `Length`

---

## Task 4: Managing and Protecting Passwords

### Password managers

A password manager generates and stores unique passwords in an encrypted vault. You only need to remember one **master password**. The room mentions two examples:

- **1Password:** a cloud-based password manager.
- **KeePass:** a locally stored password manager.

### Multi-factor authentication (MFA)

MFA requires proof from more than one category:

- **Something you know:** a password or PIN.
- **Something you have:** a phone or hardware security key.
- **Something you are:** a fingerprint or face scan.

Even if a password is stolen through phishing, MFA can stop the login.

**Answer:** `master password`

---

## Task 5: Save Wareville Passwords

The room includes PassSec, a mini-game with three challenges.

### Challenge 1: The Break-In

You're given 20 passwords and must decide which ones survive the game's security checklist.

Weak examples in the list include `qwerty123`, `123456`, `dolphin`, `P@ssword` and `iloveyou`. Strong examples include `jL8wQznFtkPa3xR` and `zprmvqxutbnhskcw`.

The lesson here is that complexity alone isn't enough. `kX9!q` contains upper and lower case letters, a number and a symbol, but it's only five characters long.

Completing the challenge gives the first flag. Find it on your screen.

**Flag:** shown after completion (not included here)

### Challenge 2: The Stalker's Notebook

This challenge is about OSINT. You look at fictional social media profiles and guess each person's password from public details. The game allows five attempts per profile.

- **Demo, Elf Maya:** her dog is Coco and she was born in 1994. Her password was `C0co1994`.
- **Elf Jake:** he graduated in 2015 and his Mustang is named Bessie. Password: `Bessie2015`.
- **Elf Priya:** she was married in 2019 and has a cat named Milo. Password: `Milo2019`.
- **Elf Tom:** he won a state championship in 2011. The first two guesses failed, but `Tom2011` worked.

Final score: 3/3.

Completing the challenge gives the second flag. Find it on your screen.

**Flag:** shown after completion (not included here)

### Challenge 3: The Spare Key

Elf Sam reused his password across several sites. After a simulated breach at PizzaGo, his email and password appear in the leaked data. You then test the credentials on four services:

- MailBox: login successful
- NorthBank: incorrect password
- Snapgram: login successful
- ShopMart: incorrect password

Two of four accounts are compromised. The email account is the most serious, because an attacker with email access can reset other accounts.

CloudDrive uses the same password, but MFA blocks the login because a code is sent to Sam's phone. The game then shows how a password manager can replace the reused passwords.

Completing the challenge gives the final flag. Find it on your screen.

**Flag:** shown after completion (not included here)

---

## Summary

- **Credential stuffing:** the attack that reuses leaked credentials
- **Keyboard walk:** the weak pattern type that follows a keyboard row
- **Length:** the main factor in a strong password
- **Master password:** the one password you need to remember with a password manager
- **Challenge 1:** completed, flag on screen
- **Challenge 2:** `Bessie2015`, `Milo2019`, `Tom2011`, flag on screen
- **Challenge 3:** MFA stops the reused-password login, flag on screen

---

## Skills Practised

- Recognising weak password patterns
- Explaining brute force, dictionary and credential stuffing attacks
- Using OSINT to guess passwords from public information
- Understanding why MFA and password managers improve security

---

## Defensive Lessons

- **Use long, random, unique passwords.** Length matters more than complexity.
- **Don't reuse passwords.** One breach can unlock every account that shares the password.
- **Protect your email first.** It's often the key to resetting other accounts.
- **Enable MFA everywhere it's offered.** It stops logins even when the password is known.
- **Don't post personal details publicly.** Pet names, anniversaries and birth years are common password guesses.
- **Use a password manager.** It generates strong passwords and stores them securely.
