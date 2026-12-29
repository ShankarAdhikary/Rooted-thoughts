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

    with Image.open(path) as im:
        for label, band in zip("RGB",im.convert("RGB").split()):
            band.point(lambda v: (v & 1)*255).save(base/(label+".png"))
            print("Wrote",label+".png")
    # Map reading from the three transcribed words
    print("Rounded location: %.3f,%.3f" % (18.606929,73.8751))
