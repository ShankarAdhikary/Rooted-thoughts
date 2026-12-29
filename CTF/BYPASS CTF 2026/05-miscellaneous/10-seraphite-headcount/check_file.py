from pathlib import Path
from hashlib import sha256

base = Path(__file__).resolve().parent

for path in sorted((base / "challenge").iterdir()):
    data = path.read_bytes()
    print(path.name, len(data), "bytes")
    print("SHA-256", sha256(data).hexdigest())

    import csv, sys
    from collections import Counter
    csv.field_size_limit(sys.maxsize)
    with path.open(encoding="utf-8-sig",newline="") as stream:
        sizes = Counter(len(row) for row in csv.reader(stream))
    print("Row count",sum(sizes.values()))
    print("Rows by column count",dict(sorted(sizes.items())))
