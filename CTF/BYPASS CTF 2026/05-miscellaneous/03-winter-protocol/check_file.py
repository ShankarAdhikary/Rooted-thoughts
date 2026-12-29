from pathlib import Path
from hashlib import sha256

path = Path(__file__).resolve().parent / "challenge" / "Winter_Protocol.txt"
raw = path.read_bytes()
lines = raw.splitlines()
if len(lines) != 56 or not all(line.strip() for line in lines):
    raise ValueError("Expected an opening line and 55 nonempty records")
print("File size:", len(raw), "bytes")
print("Record count after opening line:", len(lines) - 1)
print("SHA-256:", sha256(raw).hexdigest())
