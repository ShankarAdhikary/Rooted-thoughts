from pathlib import Path
from hashlib import sha256

base = Path(__file__).resolve().parent

for path in sorted((base / "challenge").iterdir()):
    data = path.read_bytes()
    print(path.name, len(data), "bytes")
    print("SHA-256", sha256(data).hexdigest())

    import struct
    from collections import Counter
    chunks = Counter()
    pos = 12
    while pos + 8 <= len(data):
        tag, length = struct.unpack_from("<4sI", data, pos)
        chunks[tag.decode("ascii", "replace")] += 1
        if tag == b"fmt ":
            fmt, channels, rate = struct.unpack_from("<HHI", data, pos + 8)
            print("Channels", channels, "sample rate", rate)
        pos += 8 + length + length % 2
    print("RIFF chunks", dict(chunks))
