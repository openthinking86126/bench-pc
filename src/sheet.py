from PIL import Image, ImageDraw, ImageFont
from pathlib import Path
import sys, math
from series import names

paths = sorted(Path("portraits").glob("*.png"))
assert paths
s = Image.new("RGB", (1280, math.ceil(len(paths) / 2) * 452), "#0e141f")
d = ImageDraw.Draw(s)
for i, path in enumerate(paths):
    j = int(path.name[:2])
    im = Image.open(path).convert("RGBA")
    x = 640 * (i % 2)
    y = 452 * (i // 2)
    d.rectangle((x + 3, y + 3, x + 637, y + 449), fill="#1a222e")
    if "final" in sys.argv:
        assert im.size == ((2560, 3200) if j == 5 else (2400, 1600))
        l, t, r, b = im.getchannel("A").getbbox()
        assert min(l, t, im.width - r, im.height - b) > 6, (path, l, t, r, b)
        print(path, l, t, r, b)
    im.thumbnail((600, 388), Image.Resampling.LANCZOS)
    s.paste(im, (x + (640 - im.width) // 2, y + 6), im)
    d.text(
        (x + 26, y + 413),
        f"{j:02}",
        font=ImageFont.truetype("/System/Library/Fonts/Supplemental/Andale Mono.ttf", 22),
        anchor="lm",
        fill="#71dfc4",
    )
    d.text(
        (x + 76, y + 413),
        names[j - 1] if j != 7 else "Keyed plugs and headers",
        font=ImageFont.truetype("/System/Library/Fonts/Supplemental/Arial Bold.ttf", 23),
        anchor="lm",
        fill="#f2f3f4",
    )
s.save("Products.jpg", quality=96, subsampling=0)
s.thumbnail((940, 1660))
s.save("proofs/gallery.jpg", quality=95)
