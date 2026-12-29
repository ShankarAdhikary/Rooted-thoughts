from pathlib import Path
from hashlib import sha256

base = Path(__file__).resolve().parent

for path in sorted((base / "challenge").iterdir()):
    data = path.read_bytes()
    print(path.name, len(data), "bytes")
    print("SHA-256", sha256(data).hexdigest())

    print("First 16 bytes", data[:16].hex())
    print("512-byte units and remaining bytes", divmod(len(data),512))
