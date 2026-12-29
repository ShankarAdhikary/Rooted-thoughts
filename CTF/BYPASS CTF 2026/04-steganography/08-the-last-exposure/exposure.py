"""Compare paired frames. Check the manually transcribed data against the slate tags."""
from pathlib import Path
from collections import defaultdict
from zipfile import ZipFile
from hashlib import sha256
import struct
import numpy as np
from PIL import Image

root = Path(__file__).resolve().parent
groups = defaultdict(list)
with ZipFile(root / "challenge" / "The_Last_Exposure.zip") as archive:
    movie = archive.read("footage.avi")
offset = movie.index(b"movi") + 4
for number in range(960):
    tag, size = struct.unpack_from("<4sI", movie, offset)
    if (tag, size) != (b"00db", 480*270):
        raise ValueError("Unexpected frame layout")
    frame = np.frombuffer(movie, dtype=np.uint8, offset=offset+8, count=size)
    frame = frame.reshape(270, 480)[::-1]
    if 72 <= number < 900:
        signature = np.packbits(frame[245:268,130:200] > 128).tobytes()
        groups[signature].append((number,frame))
    offset += size+8

pairs = [g for g in groups.values() if len(g)==2]
print("CAP-ID pairs:", len(pairs))
sheet = Image.new("L", (960,240*((len(pairs)+1)//2)))
for i, pair in enumerate(pairs):
    (first,a),(second,b) = pair
    delta = np.abs(b[:240].astype(np.int16)-a[:240])
    tile = Image.fromarray(np.minimum(255,delta*60).astype("uint8"))
    sheet.paste(tile, (480*(i%2),240*(i//2)))
sheet.save(root / "overlays.png")

# Each tuple is a field transcription from the contact sheet, ordered by SEQ.
parts = [("BYPASS_CTF{","693a93d0"),("th3_c4m3r4_","84437af6"),
         ("n3v3r_","8238ab5a"),("bl1nk3d","d52a77bc"),("}","61c61436")]
current = "9f07be62"
for number,(value,end) in enumerate(parts,1):
    record = f"{current}|{number:02d}|{value}".encode("ascii")
    current = sha256(record).hexdigest()[:8]
    if current != end:
        raise ValueError("Check transcription at record %d" % number)
    print("Record %02d verified:" % number, current)
print("".join(value for value,_ in parts))
