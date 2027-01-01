# 🎄 Advent of Cyber 2026 — Day 15 — Who Turned Out the Lights?

Solved by : Shankar Adhikary(Hacker_Anna)

**Topic** · Network traffic analysis

## 📖 Overview

Wareville loses power. McSkidy has a practice capture and a recording from the blackout. Keeping those files separate prevents an ordinary training login from being mistaken for incident evidence.

## 🧰 Setup

Wireshark, `training.pcapng` and `blackout.pcapng`

## Task 2 — Network traffic fundamentals

1. Open the packet list. Select one row and expand Internet Protocol in the details pane.
2. Match the sender and recipient to the two IP addresses. Select a reply and observe how the endpoints exchange roles.
3. Distinguish an individual packet from the capture file that holds many packets and their timestamps.

### ✅ Questions and answers

**Q1.** What do we call a single "envelope" of data sent across a network?

**Answer** — **packet**

**Q2.** What piece of information acts like the "from" and "to" address on that envelope?

**Answer** — **IP address**

**Q3.** What is the name for a saved recording of network traffic? (Four-letter term)

**Answer** — **PCAP**

## Task 3 — Practice with training.pcapng

1. Open **File → Open** and select the training capture. Enter `http` in the display filter bar and press Enter.
2. Select a request. Read the Destination column before choosing **Follow → HTTP Stream** from the context menu.
3. Locate the HTML title in the response. Copy the single word inside the title tags. Compare the response to the accepted request with the earlier responses without copying login material.

### ✅ Questions and answers

**Q1.** Which display filter shows only web (website) traffic?

**Answer** — **http**

**Q2.** Which column tells us which computer a packet was sent to?

**Answer** — **Destination**

**Q3.** Using Follow HTTP Stream on the training file, what single word appears in the page title?

**Answer** — **welcome**

**Q4.** What credentials does the accepted request use to log in?

**Answer** — [Sensitive value omitted]

## Task 4 — The real incident — blackout.pcapng

1. Open the blackout capture separately. Filter on `http.request` and expand Hypertext Transfer Protocol.
2. Read the User-Agent and request URI together. Use the packet timestamp to place the administrative request in the incident timeline.
3. Follow the corresponding HTTP stream and read the server’s reply. Locate the completion marker in the response body and preserve its exact spelling.

### ✅ Questions and answers

**Q1.** What User-Agent is the attacker using on their requests?

**Answer** — **GET-Bandits/1.0**

**Q2.** What page did the attacker request to cut the power?

**Answer** — **/admin/blackout**

**Q3.** What credentials did the attacker use to log into the Wareville Power Grid admin page?

**Answer** — [Sensitive value omitted]

**Q4.** Following the streams, what flag did you find?

**Answer** — `THM{gr1d_g03s_d4rk_1n_w4r3v1ll3}`

## 🧠 Understanding the result

### Establish a baseline

Open the training file in Wireshark and apply the display filter `http`. Select a request and compare the Source and Destination columns. Follow its TCP stream to pair it with the server response. The training page title is `welcome`.

### Reconstruct the blackout request

Switch to the incident capture and display `http.request`. Inspect the request headers for `GET-Bandits/1.0`. The relevant request points to `/admin/blackout`. Record its frame number, time and endpoints so another analyst can locate the same exchange.

### Assess what the packets prove

The request documents an attempted operation. Read the matching response and correlate its time with the grid controller’s audit trail before attributing the outage. A User-Agent is supplied by a client and cannot identify a person by itself.

## 💡 Key takeaway

The capture also exposed authentication material in readable form. Rotate affected credentials, require HTTPS and restrict access to the original capture.
