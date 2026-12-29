from pathlib import Path
from hashlib import sha256

base = Path(__file__).resolve().parent

for path in sorted((base / "challenge").iterdir()):
    data = path.read_bytes()
    print(path.name, len(data), "bytes")
    print("SHA-256", sha256(data).hexdigest())

    import struct
    w,h = struct.unpack_from("<ii", data, 18)
    end = struct.unpack_from("<I", data, 2)[0]
    print("Dimensions", w, abs(h))
    print("Bytes beyond declared BMP", len(data)-end)
    print("Trailer signature", data[end:end+8].hex())
