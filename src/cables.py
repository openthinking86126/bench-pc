"""A separate assembly cut using only the shots in which cables appear."""

import subprocess as sp, json
from pathlib import Path
from verify import check

items = [
    (4, 12, 8, "CPU fan pair"),
    (5, 12, 8, "Front audio and power"),
    (6, 0, 20, "PSU and motherboard"),
    (7, 0, 20, "Case leads and USB"),
    (8, 12, 8, "Graphics power"),
    (9, 12, 8, "Case fans"),
    (10, 0, 4, "Power switch"),
]
graph = []
args = ["ffmpeg", "-nostdin", "-v", "error", "-y"]
meta = ";FFMETADATA1\ntitle=Bench PC / Cable close-ups\n"
n = 0
for i, (ep, t, d, tag) in enumerate(items):
    args += ["-ss", str(t), "-t", str(d), "-i", f"release/{ep:02}.mp4"]
    graph.append(
        f"[{i}:v]trim=end_frame={d * 24},setpts=PTS-STARTPTS[v{i}];[{i}:a]atrim=duration={d},asetpts=PTS-STARTPTS,afade=in:st=0:d=0.06,afade=out:st={d - 0.08}:d=0.08[a{i}]"
    )
    meta += f"[CHAPTER]\nTIMEBASE=1/1000\nSTART={n * 1000}\nEND={(n + d) * 1000}\ntitle={tag}\n"
    n += d
Path("frames/cables.ffmeta").write_text(meta)
graph.append(
    "".join(f"[v{i}][a{i}]" for i in range(len(items))) + f"concat=n={len(items)}:v=1:a=1[v][a]"
)
sp.run(
    args
    + [
        "-f",
        "ffmetadata",
        "-i",
        "frames/cables.ffmeta",
        "-filter_complex",
        ";".join(graph),
        "-map",
        "[v]",
        "-map",
        "[a]",
        "-map_metadata",
        "7",
        "-map_chapters",
        "7",
        "-c:v",
        "libx264",
        "-crf",
        "15",
        "-preset",
        "veryfast",
        "-pix_fmt",
        "yuv420p",
        "-c:a",
        "aac",
        "-b:a",
        "192k",
        "-movflags",
        "+faststart",
        "Cables.mp4",
    ],
    check=True,
)
rec = check("Cables.mp4", 24 * n)
Path("logs/cables.json").write_text(json.dumps(rec, indent=2))
