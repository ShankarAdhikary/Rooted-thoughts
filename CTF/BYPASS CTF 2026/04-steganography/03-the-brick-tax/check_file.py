from pathlib import Path
from hashlib import sha256

base = Path(__file__).resolve().parent

for path in sorted((base / "challenge").iterdir()):
    data = path.read_bytes()
    print(path.name, len(data), "bytes")
    print("SHA-256", sha256(data).hexdigest())

    from PIL import Image
    with Image.open(path) as im:
        print(im.format, im.size, im.mode, "frames", getattr(im,"n_frames",1))
        if im.mode == "P":
            palette = im.getpalette()
            print("Palette entries",len(palette)//3)
            print("Distinct RGB values",len(set(zip(*[iter(palette)]*3))))

    print("Logical grid", tuple(x//6 for x in im.size))
