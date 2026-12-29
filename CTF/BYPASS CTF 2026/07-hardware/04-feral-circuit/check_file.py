from pathlib import Path
from hashlib import sha256

base = Path(__file__).resolve().parent

for path in sorted((base / "challenge").iterdir()):
    data = path.read_bytes()
    print(path.name, len(data), "bytes")
    print("SHA-256", sha256(data).hexdigest())

    lines = data.splitlines()
    print("Signal declarations",sum(line.strip().startswith(b"$var ") for line in lines))
    print("Timestamps",sum(line.startswith(b"#") for line in lines))
