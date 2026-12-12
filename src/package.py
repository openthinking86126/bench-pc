from zipfile import ZipFile, ZIP_STORED
from pathlib import Path
import json, subprocess as sp
from hashlib import sha256


def digest(p):
    return sha256(Path(p).read_bytes()).hexdigest()


def read(n):
    return json.loads(Path("logs/" + n + ".json").read_text())


def pack(path, items):
    with ZipFile(path, "w", ZIP_STORED) as z:
        for p, n in items:
            assert Path(p).stat().st_size > 0
            z.write(p, n)
    with ZipFile(path) as z:
        assert z.testzip() is None and len(z.namelist()) == len(items) == len(set(z.namelist()))
        for p, n in items:
            assert sha256(z.read(n)).hexdigest() == digest(p)
    print(path, len(items), "members verified", flush=True)


assert read("mesh")["pass"] and len(read("models")) == 12 and len(read("contact-results")) == 22
assert len(read("streams")) == 20
for p, m in {**read("streams"), "Bench-PC.mp4": read("reel"), "Cables.mp4": read("cables")}.items():
    assert m["sha256"] == digest(p)
    assert m["truePeak"] < 0 and m["streams"][0]["avg_frame_rate"] == "24/1"
    if "cue_peak_offset_ms" in m:
        assert max(abs(k[1]) for k in m["cue_peak_offset_ms"]) < 1000 / 24
for p, times in [
    ("Bench-PC.mp4", list(range(0, 200, 20))),
    ("Cables.mp4", [0, 8, 16, 36, 56, 64, 72]),
]:
    ch = json.loads(
        sp.check_output(["ffprobe", "-v", "error", "-show_chapters", "-of", "json", p])
    )["chapters"]
    assert [float(c["start_time"]) for c in ch] == times
models = sorted(Path("models").glob("*.blend"))
images = sorted(Path("portraits").glob("*.png"))
assert len(models) == len(images) == 10
products = [(p, str(p)) for p in models + images]
pack(
    "Components.zip",
    products
    + [
        (n, n)
        for n in [
            "Products.jpg",
            "refs/parts.md",
            "licenses/ASSETS.md",
            "src/Desktop.blend",
            "src/Bench-PC.blend",
        ]
    ],
)
clips = []
for j, p in enumerate(models, 1):
    for suffix in [".mp4", "-cover.jpg", "-detail.jpg"]:
        clips.append((f"release/{j:02}{suffix}", p.stem + suffix))
pack("Bench-PC-10.zip", clips + [("release/Contact.jpg", "Contact.jpg")])
paths = [
    "Components.zip",
    "Bench-PC-10.zip",
    "Bench-PC.mp4",
    "Cables.mp4",
    "src/Bench-PC.blend",
    "src/Desktop.blend",
    "proofs/base.jpg",
    "proofs/transition-rel.mp4",
]
Path("logs/SHA256.txt").write_text(
    "".join(digest(p) + "  " + p + "\n" for p in paths if Path(p).exists())
)
