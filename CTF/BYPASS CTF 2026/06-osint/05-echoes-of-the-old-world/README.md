[Team ARMOUR](../../README.md) / [OSINT](../README.md) / 06.05

# Echoes of the Old World

**250 points** · Street imagery

## 01 · Problem

A faded street photograph shows a jeweller and a curved poster. Identify the current occupant of a shop that shared a neighbour with the original landmark.

## 02 · Given files

[somewhere.webp](challenge/somewhere.webp) · 27,428 bytes · 482 × 640 pixels

The WebP includes the full scene. The [cropped reference](challenge/storefront.jpg) below shows the storefront and the poster.

![Storefront and curved poster](challenge/storefront.jpg)

## 03 · Solution notes

1. The jeweller’s sign indicates a Polish storefront. The poster bends around a pole, distorting the QR grid. Its corner squares provide reference points for flattening the image.

2. The street evidence narrows the search to Oleandrów 5 in Warsaw. Compare the order of entrances and windows across dated views so the same retail unit stays in focus.

3. The wording places one shop between the jeweller and the target. The entrance on one side rules it out. On the other side, a hearing service separates the jeweller from the last unit.

4. Older views show COASTAL. The later mustard-yellow frame surrounds a new name. Replace spaces with underscores, retain the ampersand and use title case.

## 04 · Scripts and commands

Manual image comparison. No executable script was needed for the final map check.

## 05 · Output

Visual result · **JOHN & MARY**. The accepted capitalization was title case.

## 06 · Flag

```text
BYPASS_CTF{John_&_Mary}
```

## 07 · Key takeaways

Track physical units across time. Tenants and window signs can change.

## 08 · Conclusion

The shop two doors down matched both the recorded position and the current sign.
