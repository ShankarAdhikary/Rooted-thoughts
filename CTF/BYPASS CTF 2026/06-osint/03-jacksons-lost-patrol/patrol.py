"""Verify the survey metadata and the PNG chunk boundaries without modifying the file."""
from pathlib import Path
import json
import struct
import zlib
from PIL import Image

path = Path(__file__).parent / "challenge" / "Jacksons_Lost_Patrol.png"
with Image.open(path) as image:
    doc = json.loads(image.info["Survey"])
    width, height = image.size
    survey = doc["survey"]
    print(doc["title"])
    print("Panels:", len(survey["panels"]))
    print("Panel dimensions:", width // len(survey["panels"]), "x", height)
    print("Sighting count:", sum(len(panel["sightings"]) for panel in survey["panels"]))
    print("Anchor colours:", len(survey["anchor_colors"]))

with path.open("rb") as stream:
    stream.read(8)
    while True:
        size, tag = struct.unpack(">I4s", stream.read(8))
        chunk = stream.read(size)
        expected, = struct.unpack(">I", stream.read(4))
        if zlib.crc32(tag + chunk) != expected:
            raise ValueError("Chunk failed CRC: " + tag.decode())
        if tag.decode() == doc["archive_chunk"]:
            print("Embedded archive:", tag.decode(), size, "bytes")
        if tag == b"IEND":
            break
print("PNG chunk checks passed")
