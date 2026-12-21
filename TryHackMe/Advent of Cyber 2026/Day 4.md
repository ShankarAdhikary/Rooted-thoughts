# AOC Day 4: /home Alone TryHackMe Writeup

**Written By:** Shankar Adhikary (Hacker_anna)
**Room:** Advent of Cyber 2026, Day 4: /home Alone
**Platform:** TryHackMe (Linux machine, accessed through SSH or the split-screen view)
**Goal:** Use basic Linux commands to find out where you are, what the machine is running, and find the hidden secret in the web server scripts.

---

## Background

With Wareville deserted, McSkidy is taking inventory of the Data Centre. In the back corner she finds an old test machine, ECTO1-WEB, which she still has the login for. The task is to explore it and find out what is running.

---

## Connecting to the Machine

Start the target machine with the provided button. This opens a split-screen view and logs you in automatically. To connect over SSH through VPN instead, use the credentials given in the room.

---

## Step 1: Print the Working Directory

```bash
pwd
```

`pwd` (print working directory) shows where you are in the file system. The output is `/home/mcskidy`, the home directory for the user `mcskidy`.

---

## Step 2: List the Contents

```bash
ls
```

`ls` lists files in the current directory. There is one file: `notes.txt`.

---

## Step 3: Check the User and Host

```bash
whoami
hostname
```

- `whoami` shows the logged-in user: `mcskidy`
- `hostname` shows the machine name: `ECTO1-WEB`

---

## Step 4: Check Uptime

```bash
uptime
uptime -p
```

`uptime -p` prints the uptime in plain English. The result is "up 397 days", so the machine has been running unattended for over a year.

---

## Step 5: Read the Note

```bash
cat notes.txt
```

`cat` prints the file's contents. The notes are McSkidy's own project log. Key points:

- The project started in November 2025 and was named ECTO1.
- The last entry says she left "everything running before the holidays" and noted "TODO: add guardrails".

This is the project she forgot about after last year's incident.

---

## Step 6: Check the System Version, Memory and Disk

```bash
lsb_release -a
free -h
df -h
```

- `lsb_release -a` shows the OS: Ubuntu 24.04.4 LTS (noble)
- `free -h` shows memory: 435 MiB total, about 150 MiB available. Swap is 0.
- `df -h` shows the root disk at **88% used**, with 2.5 GB free. The disk is filling up, probably because log rotation was never set up.

The `-a` flag in `lsb_release` means "all", and `-h` in `free` and `df` means "human-readable" units.

---

## Step 7: Check Running Services

```bash
systemctl status
systemctl status apache2
```

- `systemctl status` shows the overall state. The system is running with 0 failed units.
- `systemctl status apache2` confirms the Apache web server is active and running.

If the output opens in a scrolling view, press `q` to return to the prompt.

---

## Step 8: Find the Web Content

```bash
cd /var/www/
ls
cd ecto1
ls
```

Apache's web content lives under `/var/www/`. Inside `ecto1` there are three files:

- `call-ecto1.sh`
- `index.html`
- `quotes.txt`

The `.sh` file is a bash script, which is a list of commands the system runs.

---

## Step 9: Read the Script

```bash
cat call-ecto1.sh | less
```

`cat` prints the script, and the `|` pipe sends that output to `less`, which lets you scroll through it. Press `q` to exit.

Scrolling through the script reveals the hidden secret. Copy it from your output.

**Flag:** shown in the script output (not included here)

---

## Summary

| Command | Purpose |
|---------|---------|
| `pwd` | Show current directory |
| `ls` | List files |
| `whoami` / `hostname` | Identify user and machine |
| `uptime -p` | Show how long the machine has been running |
| `cat` | Read a file |
| `lsb_release -a` | Show the OS version |
| `free -h` / `df -h` | Check memory and disk usage |
| `systemctl status` | Check running services |
| `cd` | Change directory |
| `cat ... \| less` | Read a long file page by page |

---

## Skills Practised

- Navigating the Linux file system
- Reading files with `cat` and `less`
- Piping commands with `|`
- Identifying the user, host and OS
- Checking uptime, memory, disk and services

---

## Defensive Lessons

- **Don't forget old systems.** An unattended machine running for over a year is a risk.
- **Remove secrets from scripts.** Hidden flags and credentials in scripts can be read by anyone with file access.
- **Automate log rotation.** A full disk can stop services and hide attacks.
- **Keep an inventory.** You can't defend what you don't know is running.
- **Watch running services.** Check `systemctl status` regularly for services that shouldn't be there.
