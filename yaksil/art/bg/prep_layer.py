# 뽑은 배경 겹을 게임용으로 다듬는다.
#   python3 prep_layer.py <원본> <결과> --rows 0:124 [--sky] [--key] [--remap 4:3,3:2]
#   --rows  : 쓸 줄 범위(아래쪽에 모델이 덧그린 것을 잘라낸다)
#   --sky   : 이어지는 겹의 하늘을 투명하게(맨 위에서 하늘 색으로 이어진 칸 + 바닥과 이어지지 않은 별 같은 점)
#   --key   : 마젠타(#ff00ff) 바탕을 투명하게
#   --remap : 팔레트 번호 바꾸기(밝기 낮추기 등). 0~7 = 차가운 8단계
import argparse
from PIL import Image
PC = [(0x0a,0x0e,0x18),(0x14,0x1c,0x2e),(0x22,0x30,0x4a),(0x34,0x48,0x6a),(0x4e,0x6c,0x96),(0x7a,0xa6,0xcc),(0xbf,0xe0,0xf4),(0xf2,0xf8,0xfc)]
ap = argparse.ArgumentParser(); ap.add_argument("src"); ap.add_argument("dst")
ap.add_argument("--rows", default=None); ap.add_argument("--sky", action="store_true"); ap.add_argument("--key", action="store_true"); ap.add_argument("--remap", default="")
a = ap.parse_args()
im = Image.open(a.src).convert("RGBA")
if a.rows: y0, y1 = map(int, a.rows.split(":")); im = im.crop((0, y0, im.width, y1))
w, h = im.size; px = im.load()
SKY = {PC[0], PC[1]}
if a.sky:
    # 맨 위 줄에서 시작해 하늘 색(0·1번)으로 이어진 칸을 모두 투명하게
    st = [(x, 0) for x in range(w) if px[x, 0][:3] in SKY]; seen = set(st)
    while st:
        x, y = st.pop(); px[x, y] = (0, 0, 0, 0)
        for nx, ny in ((x+1, y), (x-1, y), (x, y+1), (x, y-1)):
            if 0 <= nx < w and 0 <= ny < h and (nx, ny) not in seen and px[nx, ny][3] and px[nx, ny][:3] in SKY: seen.add((nx, ny)); st.append((nx, ny))
    # 별처럼 떠 있는 점: 맨 아래 줄과 이어지지 않은 덩어리는 지운다
    seen = set((x, h - 1) for x in range(w) if px[x, h - 1][3]); st = list(seen)
    while st:
        x, y = st.pop()
        for nx, ny in ((x+1, y), (x-1, y), (x, y+1), (x, y-1)):
            if 0 <= nx < w and 0 <= ny < h and (nx, ny) not in seen and px[nx, ny][3]: seen.add((nx, ny)); st.append((nx, ny))
    for y in range(h):
        for x in range(w):
            if px[x, y][3] and (x, y) not in seen: px[x, y] = (0, 0, 0, 0)
if a.key:
    for y in range(h):
        for x in range(w):
            r, g, b, al = px[x, y]
            if r > 200 and b > 200 and g < 80: px[x, y] = (0, 0, 0, 0)
if a.remap:
    m = {PC[int(s)]: PC[int(d)] for s, d in (p.split(":") for p in a.remap.split(","))}
    for y in range(h):
        for x in range(w):
            c = px[x, y]
            if c[3] and c[:3] in m: px[x, y] = m[c[:3]] + (255,)
im.save(a.dst); print(a.dst, im.size)
