# 48px로 줄인 프레임을 기준 그림에 맞춰 정렬하고, 한눈에 보기와 움직이는 미리보기(GIF)를 만든다.
# 사용: python3 assemble.py 기준그림.png 프레임폴더 출력폴더
# - 땅에 선 프레임(run*, land, idle*)은 발끝(맨 아래 줄)을 기준 그림과 같은 줄에 맞춘다.
# - 가로는 머리(위 12줄)의 가운데를 기준 그림 머리 가운데에 맞춘다.
import sys, os, glob
import numpy as np
from PIL import Image

base_p, src_dir, out_dir = sys.argv[1:4]
os.makedirs(out_dir, exist_ok=True)
base = Image.open(base_p).convert("RGBA")

def head_cx(a):
    al = np.asarray(a)[:, :, 3] > 0
    ys = np.where(al.any(1))[0]
    top = al[ys[0]:ys[0] + 12]
    return np.where(top.any(0))[0].mean(), ys[0], ys[-1]

bcx, btop, bbot = head_cx(base)
GROUND = ("run", "land", "idle")

def align(a, name):
    cx, top, bot = head_cx(a)
    dx = int(round(bcx - cx))
    dy = (bbot - bot) if name.startswith(GROUND) else 0
    out = Image.new("RGBA", (48, 48))
    out.paste(a, (dx, dy), a)
    return out

frames = {}
for p in sorted(glob.glob(os.path.join(src_dir, "*_f48.png"))):
    name = os.path.basename(p).replace("_f48.png", "")
    frames[name] = align(Image.open(p).convert("RGBA"), name)
    frames[name].save(os.path.join(out_dir, name + ".png"))

BG = (222, 226, 232, 255)
def on_bg(a, k):
    bg = Image.new("RGBA", (48, 48), BG); bg.alpha_composite(a)
    return bg.convert("RGB").resize((48 * k, 48 * k), Image.NEAREST)

# 한눈에 보기: 줄마다 시드 하나, 맨 앞은 기준 그림
order = ["run1", "run2", "run3", "run4", "run5", "run6", "jump_up", "jump_top", "jump_fall", "land", "idle2"]
k = 5; cell = 48 * k + 6
sheet = Image.new("RGB", (cell * (len(order) + 1), cell * 2), (60, 60, 70))
for r, sd in enumerate(("s1", "s2")):
    sheet.paste(on_bg(base, k), (3, r * cell + 3))
    for i, n in enumerate(order):
        f = frames.get(f"{n}_{sd}")
        if f is not None: sheet.paste(on_bg(f, k), ((i + 1) * cell + 3, r * cell + 3))
sheet.save(os.path.join(out_dir, "frames_sheet.png"))

# 움직이는 미리보기: 시드별 달리기 6프레임(0.1초), 점프 묶음
def gif(names, path, ms):
    ims = [on_bg(frames[n], 6) for n in names if n in frames]
    if ims: ims[0].save(path, save_all=True, append_images=ims[1:], duration=ms, loop=0)
for sd in ("s1", "s2"):
    gif([f"run{i}_{sd}" for i in range(1, 7)], os.path.join(out_dir, f"run_{sd}.gif"), 100)
    gif([f"jump_up_{sd}", f"jump_top_{sd}", f"jump_fall_{sd}", f"land_{sd}"], os.path.join(out_dir, f"jump_{sd}.gif"), 160)
print("frames", len(frames))
