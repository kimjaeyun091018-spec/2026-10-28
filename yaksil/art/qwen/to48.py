import sys, numpy as np
from PIL import Image
from collections import Counter
SRC = Image.open(sys.argv[1]).convert("RGBA")
pal_cols = np.array(sorted({p[:3] for p in SRC.getdata() if p[3] > 0}))  # 원본 스프라이트 색(50)
def to48(path):
    a = np.asarray(Image.open(path).convert("RGB")).astype(int)
    out = np.zeros((48, 48, 4), np.uint8)
    for y in range(48):
        for x in range(48):
            blk = a[16+y*10+2:16+y*10+8, 16+x*10+2:16+x*10+8].reshape(-1, 3)   # 칸 가운데 6x6
            white = (np.abs(blk - 255).sum(1) < 45)
            if white.mean() > .5: continue
            blk = blk[~white]
            d = ((blk[:, None, :] - pal_cols[None]) ** 2).sum(2).argmin(1)
            c = pal_cols[Counter(d).most_common(1)[0][0]]
            out[y, x, :3] = c; out[y, x, 3] = 255
    return Image.fromarray(out, "RGBA")
for p in sys.argv[2:]:
    to48(p).save(p.replace(".png", "_f48.png"))
