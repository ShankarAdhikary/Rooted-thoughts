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
