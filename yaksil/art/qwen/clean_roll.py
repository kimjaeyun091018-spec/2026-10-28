# Qwen 구르기·벽 붙기 결과(48px)를 게임 프레임으로 손질 (2026-12-08)
# - wall: Qwen이 그린 세로 막대(33~36열)를 지움. 손이 겹친 줄은 회색 칸만 지움
# - wallslide: 막대(34열 검은 선)와 왼쪽으로 날리는 스카프 꼬리(13~18줄, 15열 왼쪽)를 지움
# - tuck: 아래로 말려 내려온 스카프 꼬리(34줄 아래 빨강)를 지움
# 사용: python3 clean_roll.py roll폴더 출력폴더(art/hero/f48, 그다음 art/hero/down32.py)
import sys, numpy as np
from PIL import Image
src, dst = sys.argv[1:3]
def kind(c):
    r, g, b, a = [int(v) for v in c]
    if a == 0: return "."
    if r + g + b < 90: return "k"
    if r > 170 and g > 150 and b > 120 and r - b < 75: return "B"
    if r > g*1.35 and r > b*1.3: return "r"
    if abs(r - g) < 18 and abs(g - b) < 18: return "g"
    return "o"
def load(n): return np.array(Image.open(f"{src}/{n}_f48.png").convert("RGBA"))
def clear(a, y, x): a[y, x] = 0

a = load("wall_s1")
for y in range(48):
    seg = "".join(kind(a[y, x]) for x in range(33, 37))
    for x in range(33, 37):
        if seg == "kggg" or kind(a[y, x]) == "g": clear(a, y, x)
    if seg != "kggg" and kind(a[y, 33]) == "k" and all(kind(a[y, x]) == "." for x in (34, 35, 36)) and kind(a[y, 32]) == ".": clear(a, y, 33)
Image.fromarray(a).save(f"{dst}/wall.png")

a = load("wallslide_s1")
for y in range(48):
    if kind(a[y, 34]) == "k" and kind(a[y, 33]) == "." and kind(a[y, 35]) == ".": clear(a, y, 34)
    if 13 <= y <= 18:
        for x in range(15): clear(a, y, x)
Image.fromarray(a).save(f"{dst}/wallslide.png")

a = load("tuck_s3")
for y in range(34, 48):
    for x in range(48):
        if kind(a[y, x]) in "rB": clear(a, y, x)
# 지운 뒤 남은 외톨이 칸 정리
for y in range(34, 48):
    for x in range(48):
        if a[y, x, 3] and not any(a[yy, xx, 3] for yy, xx in ((y-1, x), (y+1, x), (y, x-1), (y, x+1)) if 0 <= yy < 48 and 0 <= xx < 48): clear(a, y, x)
Image.fromarray(a).save(f"{dst}/tuck.png")
print("ok")
