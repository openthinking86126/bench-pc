from look import draw
import sys

ids = [int(x.split(".")[0]) * 480 - 480 + int(x.split(".")[1]) for x in sys.argv[1:]]
for f, img in zip(ids, draw(ids, 960)):
    img.save("proofs/shot" + str(f) + ".jpg", quality=96)
