# Cache Me Outside - TryHackMe OSINT Writeup

**Author:** Shankar Adhikary (hacker_anna)  
**Platform:** TryHackMe  
**Room:** Cache Me Outside  
**Date:** October 2026  

## Overview

How a reformed hacker-turned-outdoorsman was unmasked through his Komoot trail, his GitHub history, and one revealing auto-reply.

The room’s premise was simple: track down a former hacker who’s now living the outdoorsy life. That framing alone got a laugh out of me. A hacker hanging up the hoodie to become a trail-hiking nature guy? That’s some real character growth, apparently.

### Challenge Background
Long after stepping away from hacking, a retired hacker had unknowingly left fragments of his identity scattered across the public internet.

The challenge kicked off with a leaked screenshot of a conversation, and tucked inside it was the first clue. From there, the task was to trace his digital footprint, piece together the exposed information, and follow it to its final destination.

### The Questions to Answer
1. What is the retired hacker’s full name?
2. Which email address did he unintentionally leak?
3. What is his phone number?
4. What city does he live in?
5. Name the tram station where he got off on May 7th, 2026.

The room provided the conversation screenshot as the starting clue.

---

## 1. First Clue: The Big Blue Link

The first thing that caught my attention was the link sitting plainly in the Discord conversation:

`https://www.komoot.com/user/5667624959835`

It was highlighted in blue, practically begging for a click. So I clicked it.

It led to a **Komoot** profile. For context, Komoot is a route-planning and navigation app built for hikers, cyclists, runners, and outdoor enthusiasts. It’s normally used to discover new trails. In this case, it helped me discover a retired hacker instead. A fairly unconventional use of a fitness app.

The profile showed the hacker’s name and bio. The name was **Jim Lee**.

> **🚩 Flag 1:** `Jim Lee`

No advanced tooling, no clever tricks. The former hacker had simply put his own name right on his profile.

---

## 2. Tracking Down the GitHub Account

The Komoot bio held another useful piece of information. He described himself as a reformed hacker rebuilding his life: staying active, spending more time outdoors, getting into running, and recently launching his own company as part of that fresh start. Then came a GitHub link.

That gave me his GitHub handle: **`jiml33t`**

I pulled up the account. It had only a single README file, which at first seemed like a dead end.

But the room was called *Cache Me Outside*, so it made sense to think about what Git caches and stores in the background. That pointed me toward **commit metadata**. He’d left the hacking world behind, but Git history doesn’t forget that easily.

### Extracting the Leaked Email from a Git Patch

Git commits automatically store author details. Even if an email isn’t visible on a profile, it can still be embedded in the commit metadata. One of the simplest ways to expose it is to append `.patch` to a commit's URL.

A very “hacker” move, by which I mean it took typing six extra characters into a browser bar.

The patch URL I used was:

`https://github.com/jiml33t/jiml33t/commit/7b2c8e0a540c36f2e09da5945066020621d6a059.patch`

Opening it revealed the commit metadata, and with it the email address:

> **🚩 Flag 2:** `jimleepro1@gmail.com`

A satisfying find. The profile page looked clean and empty, but Git had kept a paper trail underneath. Git doesn’t let things go, kind of like a certain imaginary girlfriend of mine.

---

## 3. Tracking Down the Phone Number

This one took me forever to crack. And once I finally got there, I felt a mix of pride and embarrassment, because the method was almost laughably basic.

**I just… emailed him.**

That’s the whole trick. I sent a message to the address I’d already uncovered and got back an automated reply that happened to contain his personal contact details.

After all that effort trying to feel like a seasoned investigator, the answer had been sitting in an auto-responder the whole time.

> **🚩 Flag 3:** `+40 743 321 239`

This is one of those moments where you can’t decide whether you outsmarted the puzzle or the puzzle outsmarted you. The former hacker wasn’t exposed through malware, exploits, or anything dramatic. He got exposed because his email client politely replied with his phone number attached. Ouch.

---

## 4. Tracking Down the City

Next, I googled his GitHub username, `jiml33t`, directly.

That search turned up what looked like a matching **Instagram** account. The profile was pretty much bare, about as empty as a fridge at 3 a.m. But it did contain one useful lead: a link to a **Threads** account. (Meta really does insist on cross-linking all its platforms everywhere.)

On Threads, I found a post celebrating some kind of milestone day, complete with a photo. One detail in that image stood out: the text **`irigatii.ro`**.

That looked like a Romanian web domain, so I looked it up. It pointed to an actual physical location, which I cross-referenced on Google Maps. The surroundings in the photo lined up with what I found, confirming the city: **Timișoara**.

> **🚩 Flag 4:** `Timișoara`

Nothing complicated here. The signage in the photo led straight to the location, and the location led straight to the city. Sometimes the smartest move in OSINT is just reading whatever text is visible in an image instead of overanalyzing everything.

Also, it’s ironic that a guy trying to escape his past by getting outdoors ended up posting one of the clearest location clues in the whole challenge. Nature may have healed him. His OSINT hygiene, not so much.

---

## 5. Tracking Down the Tram Station

**Last question:** Name the tram station he got off at on May 7th, 2026.

This turned out to be the toughest part. The clue traced back to his Threads post, where he mentioned hopping on a tram to get coffee at his favourite French supermarket. Since I already had the general area pinned down from the previous image, I searched Google Maps for:

`French supermarket near Calea Buziașului, Timișoara, Romania`

That turned up a matching supermarket nearby: **Auchan**. (I’m still not entirely convinced how “French” the shopping experience is, but it fit the clue well enough.)

From there, I looked for tram stops close to that supermarket. Only one nearby station had a name with a matching three-word pattern, which pointed to the final answer:

> **🚩 Flag 5:** `Piața Gheorghe Domășneanu`

This step felt a little loosely connected, but once I linked the city, the supermarket clue, and the closest tram stop together, it clicked. Google Maps carried most of the weight here. I mostly just zoomed in and suffered through it.

---

## 🏁 Final Answers

| Question | Answer |
| :--- | :--- |
| **Full Name** | Jim Lee |
| **Email Address** | jimleepro1@gmail.com |
| **Phone Number** | +40 743 321 239 |
| **City** | Timișoara |
| **Tram Station** | Piața Gheorghe Domășneanu |

---

## 📝 Closing Thoughts

*Cache Me Outside* was a refreshing break from the usual OSINT graveyard-diving. There were no dead links, no vanished accounts, and no APIs that quietly gave up sometime in 2023. It was just a clean, solvable trail from start to finish.

What made this one fun wasn’t any single clue. It was watching how naturally each piece handed off to the next:

1.  A Discord screenshot pointed to **Komoot**.
2.  Komoot’s bio pointed to **GitHub**.
3.  GitHub’s “empty” profile had a full paper trail hiding in its **commit history**.
4.  That email led to a **real inbox**.
5.  That inbox handed over a **phone number**, completely unprompted.

No exploit was required, just an auto-reply doing what auto-replies do.

Honestly, that’s the moment that stuck with me most. I was ready to dig through breach dumps or cross-reference usernames across ten platforms, and instead the target’s own inbox volunteered the answer. It’s hard to overstate how funny it is that the most “advanced” step in the whole chain was hitting send on an email.

The rest of the trail wasn’t technically hard either: Instagram, Threads, a photo with a domain name baked into it, a supermarket clue, a tram stop. It just required patience and a willingness to actually read what was in front of me instead of assuming the answer had to be complicated.

**Identity online rarely lives in one place. It leaks sideways.**

If there’s a takeaway here, it’s that. A bio links to a platform, a platform links to a username, a username links to another platform. A photo leaks a location, a commit leaks an email, and an email leaks a phone number nobody meant to share. None of it requires elite tooling, just the patience to follow the thread one link at a time.

Jim tried to leave his old life behind and build something quieter outdoors. It turns out the internet doesn’t really let you do that cleanly. The trail doesn’t end just because you stop logging into forums. It just changes shape.

As for me, after all that scrolling, I think it’s genuinely time to step outside myself. Preferably somewhere with fewer auto-replies.

---
*Thanks for reading! If you enjoyed this writeup, follow me for more TryHackMe walkthroughs.*
