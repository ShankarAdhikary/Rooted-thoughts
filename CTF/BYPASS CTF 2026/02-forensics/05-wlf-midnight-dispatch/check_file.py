from pathlib import Path
from hashlib import sha256

base = Path(__file__).resolve().parent

for path in sorted((base / "challenge").iterdir()):
    data = path.read_bytes()
    print(path.name, len(data), "bytes")
    print("SHA-256", sha256(data).hexdigest())

    if path.suffix == ".pcap":
        from collections import Counter
        import struct
        order = "<" if data[:2] in (b"\xd4\xc3", b"\x4d\x3c") else ">"
        pos, counts = 24, Counter()
        while pos < len(data):
            size = struct.unpack_from(order + "I", data, pos + 8)[0]
            pos += 16
            packet = data[pos:pos+size]
            if len(packet) != size:
                raise ValueError("Truncated capture")
            pos += size
            if packet[12:14] == b"\x08\x00" and size >= 34:
                counts["IPv4 protocol " + str(packet[23])] += 1
            else:
                counts["Other"] += 1
        print("Captured frames", sum(counts.values()))
        for label, count in sorted(counts.items()):
            print(label, count)
