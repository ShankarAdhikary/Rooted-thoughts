from pathlib import Path
from hashlib import sha256

base = Path(__file__).resolve().parent

for path in sorted((base / "challenge").iterdir()):
    data = path.read_bytes()
    print(path.name, len(data), "bytes")
    print("SHA-256", sha256(data).hexdigest())

    from zipfile import ZipFile
    with ZipFile(path) as archive:
        files = [x for x in archive.infolist() if not x.is_dir()]
        print("Members", len(files))
        print("Uncompressed bytes", sum(x.file_size for x in files))
        for item in files[:6]:
            print(item.filename, item.file_size)

    from math import gcd
    with ZipFile(path) as z:
        lines = z.read("handout/capture.vcd").splitlines()
    ident = next(row.split()[3] for row in lines if row.strip().startswith(b"$var") and b"DATA" in row)
    last = None
    tick = step = 0
    for row in lines:
        if row.startswith(b"#"):
            tick = int(row[1:])
        elif row[:1] in (b"0",b"1") and row[1:] == ident:
            if last is not None:
                step = gcd(step, tick-last)
            last = tick
    print("Transition GCD (ps)",step)
    if step:
        print("Estimated baud",round(1e12/step))
