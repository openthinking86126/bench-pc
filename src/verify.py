"""Inspect every stream, fully decode and sample the delivered movies."""

import json, subprocess as sp, numpy as np, hashlib, sys, io, re
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
from series import names, hits as cues, covers, shots


def cmd(*arg):
    return sp.check_output(list(map(str, arg)))


def still(p, n):
    return Image.open(
        io.BytesIO(
            cmd(
                "ffmpeg",
                "-loglevel",
                "error",
                "-ss",
                str(n / 24),
                "-i",
                p,
                "-frames:v",
                "1",
                "-f",
                "image2pipe",
                "-vcodec",
                "png",
                "-",
            )
        )
    ).convert("RGB")


def check(path, count):
    info = json.loads(
        cmd("ffprobe", "-v", "error", "-show_streams", "-show_format", "-of", "json", path)
    )
    v, a = info["streams"][:2]
    assert (
        v["width"],
        v["height"],
        v["codec_name"],
        v["pix_fmt"],
        v["r_frame_rate"],
        int(v["nb_frames"]),
    ) == (1920, 1080, "h264", "yuv420p", "24/1", count), path
    assert (a["codec_name"], a["channels"], int(a["sample_rate"])) == ("aac", 2, 48000)
    assert abs(float(a["duration"]) - count / 24) < 0.042
    data = Path(path).read_bytes()
    assert 0 < data.find(b"moov") < data.find(b"mdat")
    run = sp.run(
        [
            "ffmpeg",
            "-hide_banner",
            "-xerror",
            "-i",
            path,
            "-vf",
            "scale=128:72",
            "-af",
            "ebur128=peak=true:framelog=verbose",
            "-f",
            "null",
            "-",
        ],
        capture_output=True,
        check=True,
    )
    txt = run.stderr.decode()
    loud = float(re.findall(r"I:\s+([-0-9.]+) LUFS", txt)[-1])
    peak = float(re.findall(r"Peak:\s+([-0-9.]+) dBFS", txt)[-1])
    assert peak < 0 and -22 < loud < -15, (path, loud, peak)
    info.update(sha256=hashlib.sha256(data).hexdigest(), LUFS=loud, truePeak=peak)
    print(path, count, loud, peak, flush=True)
    return info


def sheet():
    table = Image.new("RGB", (5 * 360, 10 * 203), "#111723")
    cover = Image.new("RGB", (2 * 640, 5 * 360), "#111723")
    log = {}
    ends = Image.new("RGB", (10 * 224, 10 * 126), "#111723")
    for j, name in enumerate(names, 1):
        hits = cues[j - 1]
        c, m = covers[j - 1]
        n = f"{j:02}"
        soc = "release/" + n + ".mp4"
        raw = "clean/" + n + ".mp4"
        import time

        for retry in range(180):
            if (
                Path(raw).exists()
                and Path(soc).exists()
                and sp.run(["ffprobe", "-loglevel", "quiet", soc]).returncode == 0
            ):
                break
            time.sleep(1)
        for v in (soc, raw):
            log[v] = check(v, 480)
        samples = [42, 144, 237, 333, 431]
        frames = cmd(
            "ffmpeg",
            "-v",
            "error",
            "-i",
            soc,
            "-vf",
            "scale=360:202,format=rgb24",
            "-f",
            "rawvideo",
            "-",
        )
        imgs = np.frombuffer(frames, "uint8").reshape(480, 202, 360, 3)
        for k, f in enumerate(samples):
            table.paste(Image.fromarray(imgs[f]), (k * 360, (j - 1) * 203))
        for k in range(10):
            ends.paste(
                Image.fromarray(imgs[96 * (k // 2) + 95 * (k % 2)]).resize((224, 126)),
                (224 * k, (j - 1) * 126),
            )
        dif = np.abs(np.diff(imgs[::1, ::3, ::3].astype("i2"), axis=0)).mean((1, 2, 3))
        log[soc]["max_delta_inside_shot"] = round(
            float(np.delete(dif, [95, 191, 287, 383]).max()), 3
        )
        log[soc]["min_delta"] = round(float(dif.min()), 3)
        assert imgs.mean(axis=(1, 2, 3)).min() > 10
        log[soc]["review_frames"] = samples
        for f, suffix in [(c, "cover"), (m, "detail")]:
            im = still(raw, f)
            im.save(f"release/{n}-{suffix}.jpg", quality=96, subsampling=0)
            if suffix == "cover":
                thumb = still(soc, c).resize((640, 360), Image.Resampling.LANCZOS)
                cover.paste(thumb, ((j - 1) % 2 * 640, (j - 1) // 2 * 360))
        pcm = np.frombuffer(
            cmd("ffmpeg", "-v", "error", "-i", soc, "-f", "f32le", "-"), "f"
        ).reshape(-1, 2)
        mono = pcm.mean(axis=1)
        record = []
        for t in hits:
            pos = int(t * 48000)
            clip = np.abs(mono[pos - 1800 : pos + 1950])
            record.append(
                (t, round((int(clip.argmax()) - 1800) / 48, 1), round(float(clip.max()), 3))
            )
        log[soc]["cue_peak_offset_ms"] = record
        assert np.max(abs(pcm)) < 1 and np.std(mono) > 0.75 * np.std(pcm)
        diff = np.abs(np.array(still(soc, c), dtype="i2") - np.array(still(raw, c), dtype="i2"))
        assert diff[960:1014, 1640:1830].mean() > 5
    table.save("proofs/delivery.jpg", quality=95)
    ends.save("proofs/edges.jpg", quality=96)
    cover.save("release/Contact.jpg", quality=95)
    Path("logs/streams.json").write_text(json.dumps(log, indent=2))


if __name__ == "__main__":
    if "reel" in sys.argv:
        log = check("Bench-PC.mp4", 4800)
        Path("logs/reel.json").write_text(json.dumps(log, indent=2))
    else:
        sheet()
