# Security Writeups

A personal collection of technical writeups covering Capture The Flag (CTF) competitions, TryHackMe rooms, and Hack The Box machines and challenges. Each writeup documents the reconnaissance, enumeration, exploitation, and post-exploitation process, along with the key takeaways from each challenge.

## Purpose

This repository serves three goals:

- **Documentation:** Keep a structured record of techniques and tools used across challenges.
- **Learning:** Reinforce understanding by explaining each step in a clear, reproducible manner.
- **Reference:** Provide a searchable archive for revisiting methodologies and commands.

## Repository Structure

```
.
├── ctf/                  # Writeups from CTF competitions
│   └── <event-name>/
│       └── <challenge-name>.md
├── tryhackme/            # TryHackMe rooms
│   └── <room-name>.md
├── hackthebox/           # Hack The Box machines and challenges
│   ├── machines/
│   │   └── <machine-name>.md
│   └── challenges/
│       └── <challenge-name>.md
├── assets/               # Images and supporting files referenced in writeups
└── README.md
```

## Index

### CTF Competitions

| Event | Challenge | Category | Difficulty | Writeup |
|-------|-----------|----------|------------|---------|
| *Example CTF 2026* | *Example Challenge* | Web | Medium | [View](ctf/example-ctf-2026/example-challenge.md) |

### TryHackMe

| Room | Difficulty | Topics | Writeup |
|------|------------|--------|---------|
| *Example Room* | Easy | Enumeration, Privilege Escalation | [View](tryhackme/example-room.md) |

### Hack The Box

| Name | Type | Difficulty | OS | Writeup |
|------|------|------------|----|---------|
| *Example Machine* | Machine | Easy | Linux | [View](hackthebox/machines/example-machine.md) |

> **Note:** Replace the example rows above as you add real writeups.

## Writeup Template

Each writeup follows a consistent structure:

1. **Overview:** Platform, difficulty, category, and a brief summary.
2. **Reconnaissance:** Scanning and information gathering.
3. **Enumeration:** Service and application analysis.
4. **Exploitation:** Vulnerability identification and exploitation steps.
5. **Privilege Escalation:** Post-exploitation and elevation (where applicable).
6. **Flags:** User and root (or equivalent) flags, with proof where appropriate.
7. **Lessons Learned:** Key takeaways and related references.

## Disclaimer

The techniques and tools documented in this repository are intended **solely for educational purposes and authorized testing**. Do not use this information against systems you do not own or do not have explicit written permission to test. Writeups for active Hack The Box machines or TryHackMe rooms may be published only after retirement or completion, in accordance with each platform's policies.

## Contributing

This is primarily a personal repository. Suggestions, corrections, and clarifications are welcome through issues or pull requests.

## License

This repository is licensed under the [MIT License](LICENSE). Writeups are provided as-is for educational purposes.
