[Team ARMOUR](../../README.md) / [OSINT](../README.md) / 06.07

# Quarantine Zone Perimeter

**100 points** · Location codes

## 01 · Problem

The challenge photo shows a roadside wall with its identifying sign outside the frame. Find the location code for the institution beside it.

## 02 · Given files

[perimeter.png](challenge/perimeter.png) · 1,746,415 bytes

Reference image. The original attachment was unavailable.

![Scene reference](challenge/perimeter.png)

## 03 · Solution notes

1. Match the wall, road and vehicle positions to the March 2026 street view on Alandi Road in Pune.

2. Compare the scene with the main entrance of the Army Institute of Technology. The airport and railway codes identify different places.

3. Distinguish the camera position and entrance from the institution’s map pin. The gate yields JV4F+R9. The place card points to the building and shows a different short Plus Code.

## 04 · Scripts and commands

Manual image comparison. No executable script was needed for the final map check.

## 05 · Output

Map readings · gate `JV4F+R9`, institution `JV4G+Q2`.

## 06 · Flag

```text
BYPASS_CTF{JV4G+Q2}
```

## 07 · Key takeaways

A camera, an entrance and a building can occupy three different map cells.

## 08 · Conclusion

The institution’s place card resolves the ambiguity between the two positions.
