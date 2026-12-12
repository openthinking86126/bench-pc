from series import names
import subprocess as sp
from pathlib import Path

for folder, suffix in [("release", ".mp4"), ("frames", "-master.wav")]:
    Path(folder + "/join.txt").write_text(
        "".join(f"file '{n:02}{suffix}'\nduration 20\n" for n in range(1, 11))
    )
Path("frames/marks").write_text(
    ";FFMETADATA1\ntitle=Bench PC • Ten steps\n"
    + "".join(
        f"[CHAPTER]\nTIMEBASE=1/1000\nSTART={i * 20000}\nEND={i * 20000 + 20000}\ntitle={i + 1:02} {a}\n"
        for i, a in enumerate(names)
    )
)
sp.run(
    "ffmpeg -loglevel error -y -f concat -i release/join.txt -f concat -i frames/join.txt -f ffmetadata -i frames/marks -map 0:v -map 1:a -map_metadata 2 -map_chapters 2 -c:v copy -c:a aac -b:a 192k -movflags +faststart Bench-PC.mp4".split(),
    check=True,
)
Path("release/join.txt").unlink()
