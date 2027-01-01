# 🎄 Advent of Cyber 2026 — Day 7 — Home (Page) Alone

Solved by : Shankar Adhikary(Hacker_Anna)

**Topic** · Web fundamentals

## 📖 Overview

McSkidy follows up on the holiday email that emptied Wareville. The question is what the browser actually received when it loaded the holiday site.

## 🧰 Setup

Browser network records and DNS results

## Task 2 — How a web page is made

1. Choose **View Site** and inspect the holiday gift form without entering personal information. Identify the heading, fields and confirmation button.
2. Compare the visible text with the HTML. A paragraph sits between opening and closing `<p>` tags. The tags describe the element and the browser displays its contents.
3. Read the CSS rule for `body`. Copy the complete background colour including the leading hash. The red heading has its own rule, so its colour answers a different question.
4. Look at the JavaScript section for the behaviour associated with a click. Distinguish what the user sees from what the form transmits.

### ✅ Questions and answers

**Q1.** Language that defines page structure and uses tags like `<p>`

**Answer** — `HTML`

**Q2.** Hex value of the demo page's background

**Answer** — `#f0f4f8`

**Q3.** Language used for animation and interactivity

**Answer** — `JavaScript`

## Task 3 — The GET Bandits and their site

1. Read the hostname in the address bar. Match it to the DNS result in the lab before interpreting the web exchange.
2. Compare the initial GET with the example POST triggered by **Claim My Gift**. The former retrieves the page and the latter submits form data.
3. Read User-Agent under request headers and the status code on the response line. Treat the form’s request for a system password as a warning sign.

### ✅ Questions and answers

**Q1.** IP address of `tbfc-holiday-2026.thm`

**Answer** — `10.10.87.42`

**Q2.** User-Agent header the browser provided

**Answer** — `Mozilla/5.0`

**Q3.** Status code returned by the web server

**Answer** — `200`

## 🧠 Understanding the result

### Separate the page into layers

HTML defines the form and its fields. CSS gives the page its familiar appearance. JavaScript handles interactions such as animation. A convincing logo tells us about presentation and says little about who owns the service.

### Read the network exchange

The lab maps `tbfc-holiday-2026.thm` to `10.10.87.42`. The browser identifies itself with `Mozilla/5.0` in the request. The server sends back status `200`. Keeping those directions straight helps distinguish what the visitor supplied from what the site returned.

### Assess the evidence

A successful response establishes that the server handled the request. To assess whether a visitor submitted information, review subsequent requests and their timestamps. A page view alone cannot establish disclosure.

## 💡 Key takeaway

Preserve the email and network timeline. Verify the holiday announcement through a known internal contact before trusting its destination.
