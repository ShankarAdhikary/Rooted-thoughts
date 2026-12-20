# AOC Day 20: Casing the Joint: TryHackMe Writeup

**Written By:** Shankar Adhikary (Hacker_anna)
**Target:** `MACHINE_IP`
**Tools:** nmap, curl, netcat
**Goal:** Map the open services, follow the clues, knock the firewall open, and collect the flags.

---

## Step 1: Default TCP Scan

Start with a basic scan. Nmap checks the 1000 most common TCP ports by default.

```bash
nmap MACHINE_IP
```

Four ports are open: 22 (SSH), 80 (HTTP), 3000 and 8080.

**Answer to Q1:** `4`

Next, scan all 65,535 TCP ports:

```bash
nmap -p- MACHINE_IP
```

Port 1225 shows as `filtered`. It's hidden behind a firewall, and it's the control channel this room is about. The full scan is slow, so you can stop it early once you know the target port.

---

## Step 2: Read the Dashboard on Port 80

```bash
curl http://MACHINE_IP
```

The page is the Power Grid Operations Dashboard, and it has been tampered with. An HTML comment at the bottom gives the hint: a relay is broadcasting on UDP port 40311.

**Lesson:** Web pages often leak information in their source. Always check it.

---

## Step 3: Version Detection on Port 8080

```bash
nmap -sV -p 8080 MACHINE_IP
```

The service identifies itself as GridManager 1.6.1. Outdated software like this is a common target, because attackers look up known vulnerabilities (CVEs) for specific versions.

**Answer to Q2:** `1.6.1`

---

## Step 4: Banner Grabbing on Port 3000

```bash
nc MACHINE_IP 3000
```

Netcat connects and prints the service's greeting. This is the Techo-Relay comms daemon, and its banner leaks a flag. Copy the flag from your output, then press Ctrl+C.

**Answer to Q3:** the flag in the banner (find it in your output)

**Lesson:** Some services send data as soon as you connect. A banner grab can reveal information that a version scan misses.

---

## Step 5: UDP Scan of the Beacon on Port 40311

```bash
sudo nmap -sUVC -p 40311 MACHINE_IP
```

UDP scans need root and are slower than TCP, because UDP has no handshake. The flags mean: `-sU` for UDP, `-V` for version detection, and `-C` for default scripts.

The beacon's response contains the port-knock sequence and the port it unlocks.

**Answer to Q4:** `24,12,2026`

---

## Step 6: Port Knocking

```bash
nmap -Pn -n -p 24 MACHINE_IP >/dev/null && nmap -Pn -n -p 12 MACHINE_IP >/dev/null && nmap -Pn -n -p 2026 MACHINE_IP >/dev/null && nmap -Pn -p 1225 MACHINE_IP
```

Port knocking is a firewall technique. The firewall watches for connection attempts to closed ports in a set order. When the sequence is correct, it opens a hidden port for your IP.

The knocks must arrive in order and within a short window, so keep them and the check in one command line. The `-Pn` flag skips host discovery, which is needed because the firewall drops the probes. Without it, nmap reports the host as down.

**Answer to Q5:** `1225`

---

## Step 7: Connect and Read the Final Flag

```bash
nc MACHINE_IP 1225
```

This is the control channel. The service confirms access and prints the final flag. Copy the flag from your output, then press Ctrl+C.

**Answer to Q6:** the final flag (find it in your output)

---

## Summary

- **Q1:** 4 open TCP ports
- **Q2:** 1.6.1
- **Q3:** flag from the port 3000 banner
- **Q4:** 24,12,2026
- **Q5:** 1225
- **Q6:** flag from port 1225

---

## Skills Practised

- Default and full TCP scanning
- Reading web page source for hints
- Service version detection with `-sV`
- Banner grabbing with netcat
- UDP scanning with elevated privileges
- Port knocking and verification

---

## Defensive Lessons

- **Patch software.** Outdated services like GridManager 1.6.1 are easy to attack.
- **Don't leave secrets in web source or banners.**
- **Restrict access by IP and close unused ports.** Port knocking is security through obscurity: once someone observes the sequence, they can reproduce it.
- **Monitor UDP as well as TCP.** Beacons like this are easy to overlook.
