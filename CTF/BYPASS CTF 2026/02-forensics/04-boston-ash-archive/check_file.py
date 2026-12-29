from pathlib import Path
from hashlib import sha256

base = Path(__file__).resolve().parent

for path in sorted((base / "challenge").iterdir()):
    data = path.read_bytes()
    print(path.name, len(data), "bytes")
    print("SHA-256", sha256(data).hexdigest())

    import sqlite3
    with sqlite3.connect(path.as_uri()+"?mode=ro&immutable=1", uri=True) as db:
        print("Integrity", db.execute("PRAGMA quick_check").fetchone()[0])
        for name, in db.execute("SELECT name FROM sqlite_master WHERE type='table' ORDER BY name"):
            print("Table", name)
