from pathlib import Path
from hashlib import sha256

base = Path(__file__).resolve().parent

for path in sorted((base / "challenge").iterdir()):
    data = path.read_bytes()
    print(path.name, len(data), "bytes")
    print("SHA-256", sha256(data).hexdigest())

    import json
    doc = json.loads(data)
    for name, value in doc.items():
        print(name, type(value).__name__, len(value) if isinstance(value,(dict,list)) else "")
