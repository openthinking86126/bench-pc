from PIL import Image
import subprocess, sys


def draw(frames, w, ss=2, hud=1):
    p = subprocess.Popen(
        ["frames/draw", str(w), str(ss), str(hud)], stdout=subprocess.PIPE, stdin=subprocess.PIPE
    )
    p.stdin.write((" ".join(map(str, frames)) + "\n").encode())
    p.stdin.close()
    for i in frames:
        yield Image.frombytes("RGBA", (w, w * 9 // 16), p.stdout.read(w * w * 9 // 4)).convert(
            "RGB"
        )
    assert p.wait() == 0
