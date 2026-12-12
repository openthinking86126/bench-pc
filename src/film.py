import subprocess as sp, json, sys, time
from series import names


def sound(j):
    pre = f"frames/{j:02}"
    l = "loudnorm=I=-18:TP=-2.3:LRA=8"
    z = sp.run(
        [
            "ffmpeg",
            "-hide_banner",
            "-i",
            pre + "-mix.wav",
            "-af",
            l + ":print_format=json",
            "-f",
            "null",
            "-",
        ],
        capture_output=True,
        text=True,
    ).stderr
    data = json.loads(z[z.rindex("{") : z.rindex("}") + 1])
    l += (
        ":linear=true"
        + "".join(":measured_" + k + "=" + data["input_" + k] for k in ["i", "tp", "lra", "thresh"])
        + ":offset="
        + data["target_offset"]
    )
    l += ",aresample=192000,lowpass=f=14200,alimiter=limit=0.52:level=false:attack=5:release=85:latency=true,aresample=48000"
    sp.run(
        [
            "ffmpeg",
            "-loglevel",
            "error",
            "-y",
            "-i",
            pre + "-mix.wav",
            "-af",
            l,
            "-ar",
            "48000",
            pre + "-master.wav",
        ],
        check=True,
    )


def encode(j, proof=False):
    start = time.time()
    stem = f"{j:02}"
    sound(j)
    begin, count = (141, 48) if proof else (0, 480)
    proc = sp.Popen(["frames/draw", "1920", "2", "2"], stdin=sp.PIPE, stdout=sp.PIPE)
    proc.stdin.write(
        (" ".join(str((j - 1) * 480 + t) for t in range(begin, begin + count)) + "\n").encode()
    )
    proc.stdin.close()
    graph = "[0]split=2[x][y];[x]crop=1920:1080:0:0,format=yuv420p[raw];[y]crop=1920:1080:0:1080,format=yuv420p[rel]"
    args = [
        "ffmpeg",
        "-nostdin",
        "-loglevel",
        "error",
        "-y",
        "-f",
        "rawvideo",
        "-video_size",
        "1920x2160",
        "-pixel_format",
        "rgba",
        "-framerate",
        "24",
        "-i",
        "-",
        "-ss",
        str(begin / 24),
        "-i",
        f"frames/{stem}-master.wav",
        "-filter_complex",
        graph,
    ]
    for label in ["raw", "rel"]:
        path = (
            "proofs/transition-" + label
            if proof
            else ("release/" if label == "rel" else "clean/") + stem
        )
        args += [
            "-map",
            "[" + label + "]",
            "-map",
            "1:a",
            "-t",
            str(count / 24),
            "-c:v",
            "libx264",
            "-preset",
            "veryfast",
            "-crf",
            "15" if label == "raw" else "16",
            "-pix_fmt",
            "yuv420p",
            "-c:a",
            "aac",
            "-b:a",
            "192k",
            "-movflags",
            "+faststart",
            "-metadata",
            "title=Bench PC / " + names[j - 1],
            path + ".mp4",
        ]
    sp.run(args, stdin=proc.stdout, check=True)
    assert proc.wait() == 0
    print(stem, time.time() - start, flush=True)


if __name__ == "__main__":
    if "proof" in sys.argv:
        encode(7, True)
    else:
        for j in map(int, sys.argv[1:]) if len(sys.argv) > 1 else range(1, 11):
            encode(j)
