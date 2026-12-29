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

    from PIL import Image
    import numpy as np
    import re
    with ZipFile(path) as z:
        tiles = [np.asarray(Image.open(z.open("handout/"+n+".png")).convert("RGB"))
                 for n in ("i","am","a","good","boy")]
    for left,right in zip(tiles, tiles[1:]):
        print("Seam %.2f" % np.abs(left[:,-1].astype(int)-right[:,0]).mean())
    image = np.concatenate(tiles,axis=1)
    stream = np.packbits(image.ravel() & 1).tobytes()
    match = re.search(rb"BYPASS_CTF\{[ -~]{1,80}?\}",stream)
    print("Byte offset",match.start())
    print(match.group().decode())
