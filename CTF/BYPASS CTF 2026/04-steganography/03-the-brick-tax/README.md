[Team ARMOUR](../../README.md) / [Steganography](../README.md) / 04.03

# The Brick Tax

**150 points** · Image registration, edge matching and integer optimization

## 01 · Problem

A damaged image retains two faulty print passes and a wall survey. Recover the intended arrangement and the concealed message.

## 02 · Given files

- [The_Brick_Tax.png](challenge/The_Brick_Tax.png) · 2,659,166 bytes

## 03 · Solution notes

1. The 2118×2118 RGB image consists of a 353×353 array of six-pixel blocks. The green channel represents the grayscale base, while differences against red and blue describe two separate print passes.

2. Two distinctive registration marks constrain the relative alignment. The recorded solution identifies a consistent affine transformation over arithmetic modulo 353. Comparing the registered passes reveals a header and the encoded stone data.

3. The next layer contains 100 stones, each 24×24 cells. Corner marks determine consistent tile orientation and ink labeling. Hamming(15,11) edge information helps identify the intended edge symbols despite defects; the wall is reconstructed as a 10×10 edge-matching puzzle.

4. The reconstructed wall passes its expected digest and contains a 3,435-byte JSON receipt. The receipt describes a minimum-cost domino cover with 100 bricks, exactly 24 vertical dominoes and additional modular constraints.

5. An integer-programming model selects an optimal domino tiling with reported cost 340,037. The next 50-variable binary optimization puzzle imposes balance and agreement constraints across 136 observations. Its recorded optimum is 125, below the allowed threshold of 131.

6. The challenge uses integrity-checked records to connect these stages. The verified mathematical solution is associated with the final recorded flag.

## 04 · Scripts and commands

[check_file.py](check_file.py) · Checks the input fingerprint and file structure.

```bash
python3 -m pip install Pillow
python3 check_file.py
```

## 05 · Output

[Captured output](output.txt)

```text
The_Brick_Tax.png 2659166 bytes
SHA-256 8afe539b02f0b92af008a0d9676f5d2b7946d0364477a01d22d2cf73efb6c99c
PNG (2118, 2118) RGB frames 1
Logical grid (353, 353)
```

## 06 · Flag

```text
BYPASS_CTF{0n3_p3bbl3_07h3r_w4y_70_v1c70ry}
```

## 07 · Key takeaways

Correct alignment and canonical orientation prevent downstream decoding errors; exact optimization provides stronger evidence than an approximate fit.

## 08 · Conclusion

353×353 logical blocks; 100 stones; 3,435-byte wall receipt; optimal domino cost 340,037; support disagreement cost 125 (threshold 131).
