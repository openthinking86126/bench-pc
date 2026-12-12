from look import draw
from PIL import Image, ImageDraw
import numpy as np, sys

a = np.fromfile("frames/leaders", "f").reshape(-1, 2)
out = Image.new("RGB", (5 * 360, 10 * 202))
ids = [i * 96 + int(sys.argv[2]) for i in range(50)]
for f, im in zip(ids, draw(ids, 640, 2)):
    x, y = a[f] / 3
    d = ImageDraw.Draw(im)
    out.paste(im.resize((360, 202)), ((f // 96) % 5 * 360, f // 480 * 202))
out.save("proofs/" + sys.argv[1] + ".jpg", quality=96)
