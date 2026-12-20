# AOC Day 3: Gone Phishing TryHackMe Writeup

**Written By:** Shankar Adhikary (Hacker_anna)
**Room:** Advent of Cyber 2026, Day 3: Gone Phishing
**Platform:** TryHackMe (Wareville inbox, accessed through the browser)
**Goal:** Learn how phishing works, identify the red flags in suspicious emails, and classify each email in the Wareville inbox as legitimate or phishing.

---

## Background

On 1 December, McSkidy finds Wareville empty and her SOC under attack. The day before, every resident received a personalised email offering a fully paid December off. Everyone who trusted it left town. The room's lesson is that a single convincing message can do more damage than a software flaw.

---

## Why Phishing Works

Phishing is a scam sent electronically that tricks someone into doing something the attacker wants: clicking a link, entering a password, or approving a payment. It is a form of **social engineering**, because it targets human judgment rather than software.

The Wareville email uses three psychological levers:

- **Authority:** it appears to come from the reader's employer.
- **A tempting offer:** a paid holiday lowers suspicion.
- **Urgency:** a deadline pushes people to act before they think.

AI has also removed a common warning sign. Older scams were often identical copies with bad grammar. Today, attackers can generate thousands of unique, polished messages.

**Answers:**

- General category of attack that tricks a person rather than breaking software: `social engineering`
- Persuasion lever that creates time pressure: `urgency`
- Phishing targets `people` rather than machines.

---

## Reading the Red Flags

The room describes five checks:

1. **Real sender versus display name.** The name shown at the top is only a label. Expand it to see the actual address.
2. **Lookalike domains.** Attackers register domains that look similar, such as swapping a lowercase `l` for a capital `I`, adding a word, or dropping a letter.
3. **Masked links.** The text on a button can differ from the real destination.
4. **Urgency and pressure.** Real organisations rarely require action within minutes.
5. **Generic greetings.** "Dear Customer" can mean a mass mailing.

The room also points out that good grammar no longer proves an email is safe.

**To check a link:**

- On desktop, hover over it and read the destination in the bottom corner of the browser.
- On mobile, press and hold to preview the address.

If the destination doesn't match the text, don't click. For an unexpected request, confirm it through a **second channel**, such as a phone number you already trust, not a contact detail in the email.

**Answers:**

- Action to preview a link on desktop without clicking: `hover`
- Deceptive domain using a capital `I` in place of a lowercase `l`: `lookalike domain`
- Separate, known-good route for confirming a request: `second channel`

---

## Walkthrough: Classifying the Inbox

The inbox has 11 emails. The room's rule is that real TBFC emails come from `wareville.thm`. Anything else is suspicious. You get two lives, and each wrong call costs one.

For each email, check the real sender address, hover over the links, and weigh the greeting, urgency and offer.

### Legitimate emails

| # | Sender | Subject | Why it's legitimate |
|---|--------|---------|---------------------|
| 1 | TBFC IT Helpdesk (`wareville.thm`) | Scheduled Maintenance This Weekend | Official domain, real site link, no request for credentials |
| 2 | TBFC Facilities (`wareville.thm`) | Office Supplies Delivery Confirmation | Official domain, routine notification |
| 7 | Sam Whitfield (`wareville.thm`) | Can we move our 2pm? | Official domain, routine scheduling request |

### Phishing emails

| # | Sender | Subject | Red flags |
|---|--------|---------|-----------|
| 3 | Cloud Drive Billing (`cloud-tbfc-renew.info`) | Unusual Activity on Your Account | Fake domain, urgency, fear of data loss, discount |
| 4 | Marcus Reyes (`gmail.thm`) | Business Development Opportunity | Gmail-style lookalike, unsolicited, asks for a resume |
| 5 | Diane Okafor, CFO (`outlook-mail.thm`) | Quick Favor, Need This Handled Today | Fake domain, gift card request, urgency, secrecy |
| 6 | Wareville Parcel Post (`warevile-post.thm`) | Missed Delivery | Lookalike domain missing an `l`, generic greeting, payment request |
| 8 | TBFC Employee Perks (`perks-giveaway-now.thm`) | Final Reminder: Free Dash Cam | Fake domain, link to a different site, urgency |
| 9 | TBFC Perks Membership (`tbfc-perks-reactivate.net`) | Membership Suspended | Fake domain, fear of losing benefits, small payment |
| 10 | TBFC Helpdesk (`tbfc-helpdesk-support.thm`) | Your Account Will Be Suspended | Fake support domain, link to a `.com` site, fear and urgency |
| 11 | Wareville Townhall (`warevile.thm`) | You've Earned It: A Fully Paid December Off! | Lookalike domain missing an `l`, fake holiday link, authority and urgency |

After classifying every email correctly, the room shows the pass flag.

**Flag:** shown on screen after passing (not included here)

---

## Summary

- **Phishing:** social engineering that tricks people into acting
- **Psychological levers:** authority, tempting offers and urgency
- **Red flags:** real sender, lookalike domains, masked links, urgency, generic greetings
- **Link check:** hover on desktop or press and hold on mobile
- **Verification:** confirm unexpected requests through a second channel
- **Inbox result:** 3 legitimate, 8 phishing
- **Pass flag:** shown on screen (not included here)

---

## Skills Practised

- Explaining social engineering and phishing
- Spotting lookalike domains and deceptive links
- Checking sender addresses against the official domain
- Recognising urgency and fear as manipulation tactics
- Verifying unexpected requests through a trusted channel

---

## Defensive Lessons

- **Check the real address, not the display name.** Anyone can set a friendly name.
- **Hover before you click.** The visible text can point somewhere else entirely.
- **Treat urgency as a warning sign.** Pressure is designed to stop you from thinking.
- **Don't trust good grammar.** AI can write flawless phishing emails.
- **Verify through a second channel.** Use a contact you already trust, not the one in the email.
