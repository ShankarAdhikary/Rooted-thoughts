# AOC Day 1: Who's Home? TryHackMe Writeup

**Written By:** Shankar Adhikary (Hacker_anna)
**Room:** Advent of Cyber 2026, Day 1: Who's Home?
**Platform:** TryHackMe (ElfOS Wareville Workstation, accessed through the browser)
**Goal:** Find the account that shouldn't be there, confirm it with logs and group membership, and disable it.

---

## Background

McSkidy is back in her SOC, but Wareville is supposed to be empty for the holidays. Unusual network activity suggests someone else is using a workstation. The job is to investigate user accounts and find the intruder.

Key timeline from the room:

- Wareville emptied at **18:00 on 30 November 2026**.
- McSkidy logged back in at **08:00 on 1 December 2026**.

Any account activity in that window deserves a closer look.

---

## Task 3: Operating Systems

An operating system sits between the user, applications and hardware. It also manages user accounts, authenticates users and controls access to resources. In this room, the workstation runs ElfOS, which behaves similarly to Windows.

**Answer:** `Operating System`

---

## Task 4: Keys to the Workshop

Windows separates accounts by privilege:

- **Standard users** can run applications and manage their own files, but they can't make system-wide changes. They usually belong to the Users group.
- **Administrators** can install software, change settings and manage other accounts. They belong to the Administrators group.

Windows also has built-in accounts such as **Administrator** and **Guest**. Unexpected activity on these deserves attention, especially if they should be disabled.

Two tools matter for this investigation:

- **Local Users and Groups** shows accounts, their status and group membership. The **General** tab can disable an account without deleting it. The **Member Of** tab shows whether an account has admin rights.
- **Event Viewer** records system and security events. Two Event IDs are relevant:
  - **4720:** a user account was created.
  - **4624:** an account logged on successfully.

**Answers:**

- Group with administrative control: `Administrators`
- Tool used to view system events: `Event Viewer`
- Successful login Event ID: `4624`

---

## Task 6: The Uninvited Guest

The room gives a checklist:

1. Inspect the user accounts in Local Users and Groups.
2. Check which accounts belong to Administrators.
3. Filter Event Viewer by Event ID 4720 to find newly created accounts.
4. Filter Event Viewer by Event ID 4624 to find successful logins.
5. Check the Notice Board and Mail for possible explanations.
6. Disable the malicious account.

### Step 1: Check the context first

Before touching the logs, read the Mail and Notice Board. They explain several normal activities:

- **Mail:** an "Employee of the Month" email names Vihari, the IT Lead. It says she'll be logging in remotely over the holidays, so remote activity on her account has an innocent explanation.
- **Notice Board:**
  - Backups run every night at 2 AM, which explains scheduled activity from the backup account.
  - The built-in Administrator account is for emergencies only.
  - Staff have been asked to lock their screens when they step away.

Explaining activity this way is important. Not every login at an odd hour is an attack.

### Step 2: Filter successful logins

In Event Viewer, open the Security log and choose **Filter Current Log**. Enter Event ID **4624** to show successful logins only.

Look for entries between **30/11/2026 18:00** and **01/12/2026 08:00**. Two accounts stand out:

- `svc_backup`: a service account for scheduled backups. Its activity matches the 2 AM backup notice.
- `betti_user`: no obvious reason to be active.

The `betti_user` entry shows:

- Date: 01/12/2026
- Time: 03:12:47
- Logon Type: **10 (RemoteInteractive)**

Logon Type 10 means a remote desktop (RDP) login. A remote login in the middle of the night, with no matching explanation in the emails or notices, is suspicious.

### Step 3: Check group membership

Open **Local Users and Groups**, then go to **Groups**, then **Administrators**. The members are:

- Administrator
- betti_user
- McSkidy_Admin
- vihari

`betti_user` is in the Administrators group, so the account can make system-wide changes.

Administrative rights alone don't prove an account is malicious. Combined with an unexplained remote login during the empty window, `betti_user` is the strongest suspect.

### Step 4: Disable the account

In Local Users and Groups, open **Users** and double-click `betti_user`. On the **General** tab, tick **Account is disabled**, then click **Apply**.

Disabling the account blocks future logins without deleting it. This keeps the account available for further investigation.

After this step, the room confirms the account is disabled and shows the final flag. Copy the flag from the message on your screen.

**Answer to the final question:** the flag shown after disabling the account (find it on your screen)

---

## Summary

- **Operating system:** Operating System
- **Admin group:** Administrators
- **System event tool:** Event Viewer
- **Successful login Event ID:** 4624
- **Suspicious account:** `betti_user`
- **Action taken:** Disabled the account
- **Final flag:** shown after disabling (not included here)

---

## Skills Practised

- Reading Local Users and Groups for account status and group membership
- Filtering Windows Security logs by Event ID
- Using logon types to distinguish local and remote logins
- Correlating logs with context from emails and notices
- Disabling an account without deleting it

---

## Defensive Lessons

- **Investigate with context.** Odd hours can be normal. Check the documented explanations before drawing conclusions.
- **Limit administrative rights.** Only accounts that need admin rights should have them.
- **Monitor remote logons.** Logon Type 10 events outside expected hours deserve attention.
- **Disable, don't delete, while investigating.** This keeps evidence intact.
- **Lock screens when unattended.** The Notice Board hints at the real risk here.
