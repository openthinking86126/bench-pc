"""English editorial layer. Draw once per shot and composite in the Metal kernel."""

from series import *
from PIL import Image, ImageDraw, ImageFont
from pathlib import Path
from functools import lru_cache
import numpy as np, json

Q = 2


@lru_cache(None)
def font(h, style):
    if style == "code":
        return ImageFont.truetype("/System/Library/Fonts/Supplemental/Andale Mono.ttf", h * Q)
    return ImageFont.truetype("/System/Library/Fonts/Avenir Next.ttc", h * Q, style)


def render(s, index):
    im = Image.new("RGBA", (1920 * Q, 1080 * Q))
    d = ImageDraw.Draw(im)
    white = "#f6f7f8"
    blue = "#97edec"
    accent = "#8af0db"
    ink = "#0b1422"
    soft = "#c6d5e3"

    def rect(x, y, w, h, r, c, stroke=None):
        d.rounded_rectangle(
            tuple(v * Q for v in (x, y, x + w, y + h)), r * Q, c, outline=stroke, width=Q * 2
        )

    def write(x, y, msg, h, c=white, style=5, bound=2000, align="lm"):
        while d.textlength(msg, font=font(h, style)) > bound * Q:
            h -= 1
        d.text((x * Q, y * Q), msg, font=font(h, style), fill=c, anchor=align)
        return h

    # Narrow top and bottom density ramps keep labels readable against silver.
    for y in range(158):
        a = round(178 * (1 - y / 158) ** 1.65)
        d.rectangle((0, y * Q, 1920 * Q, (y + 1) * Q), (3, 8, 15, a))
        d.rectangle((0, (1079 - y) * Q, 1920 * Q, (1080 - y) * Q), (3, 8, 15, a))
    ep = index // 5
    rect(76, 54, 59, 44, 8, accent)
    write(106, 76, f"{ep + 1:02}", 27, ink, 0, align="mm")
    write(156, 77, names[ep], 35, white, 2, 880)
    write(
        1841,
        78,
        "CUTAWAY   /   3D" if index + 1 in cutaways else "3D RECONSTRUCTION",
        26,
        soft,
        "code",
        480,
        "rm",
    )
    write(1840, 997, "@rollerdill", 34, (244, 248, 255, 192), 5, 245, "rm")
    write(78, 999, "BENCH PC", 23, white, 2)
    for k in range(5):
        rect(214 + k * 60, 996, 51, 5, 2, accent if k == index % 5 else (203, 218, 230, 100))
    body = s["body"].replace("’", "'")
    h = 35

    def lines(h):
        result = [""]
        for word in body.split():
            test = (result[-1] + " " + word).strip()
            if d.textlength(test, font=font(h, 5)) <= 477 * Q:
                result[-1] = test
            else:
                result.append(word)
        return result

    while len(lines(h)) > 3:
        h -= 1
    ls = lines(h)
    x = 75 if s["side"] == 1 else 1295
    diagram = {
        2: "cpu",
        7: "banks",
        8: "banks",
        10: "banks",
        19: "pwm",
        20: "pwm",
        24: "audio",
        25: "panel",
        29: "eps",
        30: "atx",
        31: "panel2",
        32: "usb",
        34: "pcie",
        35: "rgb",
        37: "pc",
        40: "gpu",
        44: "pwm",
        45: "pwm",
    }.get(index + 1)
    height = 181 + len(ls) * 45 + (75 if diagram else 0)
    y = round(538 - height / 2)
    rect(x + 3, y + 9, 550, height, 26, (0, 5, 14, 77))
    rect(x, y, 550, height, 24, (9, 18, 30, 242), (86, 109, 128, 210))
    rect(x + 31, y + 36, 23, 6, 3, accent)
    write(x + 70, y + 39, s["kicker"], 25, accent, "code", 444)
    size = write(x + 31, y + 106, s["title"], 53, white, 2, 490)
    for j, ln in enumerate(ls):
        write(x + 33, y + 171 + j * 45, ln, h, soft, 5, 483)
    if diagram:
        v = y + height - 64
        rect(x + 31, v - 31, 485, 2, 1, (108, 133, 153, 117))

        def cell(u, m, w, h, active=False):
            rect(u, m, w, h, 3, accent if active else "#475768")

        if diagram == "cpu":
            rect(x + 40, v - 6, 73, 44, 5, None, accent)
            for yy in [v - 6, v + 38]:
                rect(x + 96, yy - 5, 9, 10, 4, ink, accent)
            write(x + 506, v + 16, "EDGE KEYS", 25, accent, "code", align="rm")
        elif diagram == "banks":
            for j, label in enumerate(["A1", "A2", "B1", "B2"]):
                cell(x + 34 + j * 122, v + 7, 22, 20, j in (1, 3))
                write(x + 68 + j * 122, v + 17, label, 25, accent if j in (1, 3) else soft, "code")
        elif diagram in (
            "audio",
            "panel",
            "panel2",
            "usb",
            "pwm",
            "rgb",
            "eps",
            "atx",
            "pcie",
            "gpu",
        ):
            cols = {"usb": 10, "atx": 12, "gpu": 6, "pwm": 4, "rgb": 4, "eps": 4, "pcie": 4}.get(
                diagram, 5
            )
            step = min(28, 228 // cols)
            for j in range(1 if diagram in ("rgb", "pwm") else 2):
                for i in range(cols):
                    if j == 0 and (
                        (diagram == "audio" and i == 3)
                        or (diagram in ["panel", "panel2", "usb"] and i == cols - 1)
                    ):
                        write(x + 41 + i * step, v + 3, "×", 24, "#ffb581", "code", align="mm")
                        continue
                    enabled = (
                        (j == 0 and i < 4)
                        if diagram == "panel"
                        else (j == 1 and i < 4)
                        if diagram == "panel2"
                        else True
                    )
                    cell(x + 34 + i * step, v - 4 + j * 25, min(step - 5, 17), 17, enabled)
            if diagram == "gpu":
                for i in range(4):
                    cell(x + 66 + 24 * i, v + 41, 12, 6, True)
            caption = {
                "audio": "PIN 8 ABSENT",
                "panel": "LED     SWITCH",
                "panel2": "HDD     RESET",
                "usb": "19 CONTACTS",
                "pwm": "4-PIN PWM",
                "rgb": "12V ONLY",
                "eps": "4 + 4   EPS",
                "atx": "2 × 12",
                "pcie": "6 + 2   PCIe",
                "gpu": "12 + 4 SENSE",
            }[diagram]
            write(x + 509, v + 16, caption, 24, white, "code", 235, "rm")
        else:
            for i in range(31):
                if i != (6 if diagram == "pc" else 27):
                    cell(x + 35 + 15 * i, v + 5, 10, 24, True)
    return im.resize((1920, 1080), Image.Resampling.LANCZOS), [
        x,
        round(y + height * 0.38),
        s["side"],
        size,
        h,
        height,
    ]


if __name__ == "__main__":
    meta = []
    with open("frames/cards", "wb") as f:
        for i, s in enumerate(shots):
            img, tag = render(s, i)
            f.write(img.tobytes())
            meta.append(tag)
    np.array(meta, "f").tofile("frames/cards-meta")
    json.dump(meta, open("logs/cards.json", "w"))
