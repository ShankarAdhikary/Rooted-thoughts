[Team ARMOUR](../../README.md) / [Hardware](../README.md) / 07.01

# dead air

**150 points** · UART waveform timing and packet validation

## 01 · Problem

A fictional radio log contains two digital channels. One carries a serial transmission and the other contains unrelated transitions. The baud rate and packet format are not stated.

## 02 · Given files

- [handout.zip](challenge/handout.zip) · 29,709 bytes

## 03 · Solution notes

1. The nested handout contains a VCD digital waveform with a picosecond timescale and two named signals: DATA and NOISE. VCD stores value changes and timestamps rather than a continuous audio recording.

2. Compare intervals between successive DATA transitions. In the capture, they share a fundamental interval of 42,633,015 ps. Converting this interval into seconds and taking its reciprocal yields approximately 23,456 baud, an unconventional rate that explains why standard presets would not work.

3. The analysis identifies asynchronous 8N1 framing: one start bit, eight data bits and a stop bit. Long idle gaps separate short packet bursts. A total of 144 bytes and 48 three-byte packet candidates were reported.

4. The packet fields represent sequence, payload and a lightweight consistency check. The prior solution filtered out 14 corrupted or decoy packets and retained 34 valid sequence values from 0 through 33.

5. The final stage models the deliberately scrambled bytes as a reversible toy transformation using nibble rearrangement and a sequence-dependent XOR. The known event flag format helps validate the interpretation; the recovered result is recorded below.

## 04 · Scripts and commands

[check_file.py](check_file.py) · Measures the common interval of DATA transitions and estimates the baud rate.

```bash
python3 check_file.py
```

## 05 · Output

[Captured output](output.txt)

```text
handout.zip 29709 bytes
SHA-256 fd283c9cb168c5c0964925eb3ae62b104a351576e076b268e0ea8b975c07436f
Members 1
Uncompressed bytes 73556
handout/capture.vcd 73556
Transition GCD (ps) 42633015
Estimated baud 23456
```

## 06 · Flag

```text
BYPASS_CTF{B4UD_R4T3_1S_NOT_G1V3N}
```

## 07 · Key takeaways

UART timing may need to be inferred from the signal itself. Validate framing and packet consistency before interpreting payload bytes.

## 08 · Conclusion

DATA transition interval: 42,633,015 ps; inferred baud: about 23,456; 144 decoded bytes; 48 candidate packets; 14 rejected; 34 valid packets.
