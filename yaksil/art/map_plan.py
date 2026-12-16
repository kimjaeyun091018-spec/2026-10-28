# 스노워 맵 구조 그림 (STORY.md 6장). 실행: python3 map_plan.py → map_plan.png
import os
from PIL import Image, ImageDraw, ImageFont
HERE = os.path.dirname(os.path.abspath(__file__))
F = "/usr/share/fonts/truetype/wqy/wqy-zenhei.ttc"
f1, f2, f3, f4 = (ImageFont.truetype(F, s) for s in (21, 15, 14, 26))
W, H = 1600, 960
BG, INK, SUB = (14, 20, 34), (242, 248, 252), (191, 224, 244)
OLD, NEW, ONE, OPT = (52, 72, 106), (217, 160, 102), (158, 65, 55), (122, 166, 204)
im = Image.new("RGB", (W, H), BG); d = ImageDraw.Draw(im)
# 이름: (가운데 x, y, 제목, 설명, 종류)  종류: old 있음, new 새로, one 한 방향 탈출, opt 선택
N = {
 "ridge": (150, 330, "바깥 능선 (선택)", "활공 · 체력 · 린의 쪽지", "opt"),
 "snow": (150, 520, "설원", "시작 · 조작 익히기", "old"),
 "cave": (440, 520, "얼음 동굴", "눈먼 것들 · 조명탄", "old"),
 "hub": (760, 520, "얼어붙은 역 (허브)", "경비 봉쇄전 · 연막탄 · 무전", "old"),
 "deep": (440, 730, "동굴 깊은 곳", "벽 매달리기 (린의 장갑)", "new"),
 "under": (760, 730, "지하 선로·변전소", "선로 붙기 · 전력 · 빠른 이동", "new"),
 "chim": (760, 330, "얼음 굴뚝", "벽을 타고 오른다", "old"),
 "fac": (760, 160, "관제 시설", "로봇 6 · 내리꽂기 · 출입증", "old"),
 "gate": (1080, 520, "기지 문", "출입증 + 전력이 있어야 열림", "old"),
 "boss": (1080, 330, "궤도 기지 · 수호기", "보스 · 무전 \"고마워, 정비공\"", "one"),
 "aval": (1400, 330, "눈사태 비탈", "한 방향 탈출", "one"),
 "rail": (1400, 520, "끊긴 선로", "한 방향 질주", "one"),
 "end": (1400, 730, "종착역", "반전 · 엔딩", "new"),
}
BW, BH = 220, 74
def box(k):
    x, y, t, s, kind = N[k]
    fill = {"old": OLD, "new": (60, 44, 30), "one": (70, 30, 32), "opt": (34, 52, 80)}[kind]
    edge = {"old": SUB, "new": NEW, "one": (228, 120, 100), "opt": OPT}[kind]
    d.rounded_rectangle((x-BW/2, y-BH/2, x+BW/2, y+BH/2), 10, fill=fill, outline=edge, width=3 if kind != "old" else 2)
    d.text((x, y-13), t, font=f1, fill=INK, anchor="mm"); d.text((x, y+16), s, font=f3, fill=SUB, anchor="mm")
def side(k, o):
    x, y = N[k][:2]
    return {"l": (x-BW/2, y), "r": (x+BW/2, y), "t": (x, y-BH/2), "b": (x, y+BH/2)}[o]
def arrow(a, b, label="", col=SUB, two=False, dash=False, off=(0, 0), head=True, tail=False):
    (x0, y0), (x1, y1) = a, b
    if dash:
        n = int(max(abs(x1-x0), abs(y1-y0))//12) or 1
        for i in range(0, n, 2):
            d.line((x0+(x1-x0)*i/n, y0+(y1-y0)*i/n, x0+(x1-x0)*(i+1)/n, y0+(y1-y0)*(i+1)/n), fill=col, width=3)
    else: d.line((x0, y0, x1, y1), fill=col, width=3)
    import math
    def hd(xa, ya, xb, yb):
        ang = math.atan2(yb-ya, xb-xa)
        pts = [(xb, yb), (xb-14*math.cos(ang-.45), yb-14*math.sin(ang-.45)), (xb-14*math.cos(ang+.45), yb-14*math.sin(ang+.45))]
        d.polygon(pts, fill=col)
    if head: hd(x0, y0, x1, y1)
    if two or tail: hd(x1, y1, x0, y0)
    if label:
        mx, my = (x0+x1)/2 + off[0], (y0+y1)/2 + off[1]
        bb = d.textbbox((mx, my), label, font=f2, anchor="mm")
        d.rectangle((bb[0]-5, bb[1]-3, bb[2]+5, bb[3]+3), fill=BG)
        d.text((mx, my), label, font=f2, fill=col, anchor="mm")
RED, AMB = (228, 120, 100), (255, 210, 122)
def path(pts, label="", col=SUB, dash=False, two=False, at=None, anchor="mm"):
    for i in range(len(pts)-1):
        last = i == len(pts)-2
        arrow(pts[i], pts[i+1], "", col, dash=dash, head=last, tail=two and i == 0)
    if label:
        mx, my = at
        bb = d.textbbox((mx, my), label, font=f2, anchor=anchor)
        d.rectangle((bb[0]-5, bb[1]-3, bb[2]+5, bb[3]+3), fill=BG); d.text((mx, my), label, font=f2, fill=col, anchor=anchor)
X = lambda k: N[k][0]; Y = lambda k: N[k][1]
path([side("snow","r"), side("cave","l")])
path([side("cave","r"), side("hub","l")])
path([(X("hub")-70, Y("hub")+BH/2), (X("hub")-70, 630), (X("deep")+60, 630), (X("deep")+60, Y("deep")-BH/2)], "역 아래 무너진 통로", AMB, at=((X("hub")+X("deep"))/2 - 5, 612))
path([side("deep","t"), side("cave","b")], "지름길: 장갑으로 벽 타기", OPT, dash=True, at=(X("cave")-12, Y("cave")+140), anchor="rm")
path([side("hub","t"), side("chim","b")], "벽 매달리기", AMB, at=(X("hub")+12, Y("hub")-95), anchor="lm")
path([side("chim","t"), side("fac","b")])
path([side("fac","r"), (X("fac")+150, Y("fac")), (X("fac")+150, Y("hub")-60), (X("hub")+70, Y("hub")-60), (X("hub")+70, Y("hub")-BH/2)], "지름길: 낙하 통로", OPT, dash=True, at=(X("fac")+160, Y("fac")+90), anchor="lm")
path([side("hub","b"), side("under","t")], "내리꽂기로 바닥 깨기", AMB, at=(X("hub")+12, Y("hub")+105), anchor="lm")
path([side("snow","t"), side("ridge","b")], "선로 붙기 (높은 선로)", AMB, two=True, at=(X("snow")+12, Y("snow")-95), anchor="lm")
path([side("under","b"), (X("under"), 850), (X("snow"), 850), side("snow","b")], "빠른 이동: 쉼터 사이 선로 열차 (전력을 켠 뒤)", OPT, dash=True, two=True, at=(X("cave")+20, 850))
path([side("hub","r"), side("gate","l")], "출입증 + 전력", AMB, at=((X("hub")+X("gate"))/2, Y("hub")-32))
path([side("gate","t"), side("boss","b")], "", RED)
path([side("boss","r"), side("aval","l")], "기지 붕괴", RED, at=((X("boss")+X("aval"))/2, Y("boss")-22))
path([side("aval","b"), side("rail","t")], "", RED)
path([side("rail","b"), side("end","t")], "", RED)
for k in N: box(k)
# 부분 표시
d.text((24, 24), "스노워 맵 구조 (초안 2026-12-16)", font=f4, fill=INK)
d.text((24, 64), "1부 설원·동굴: 한 방향   2부 역 허브: 갈림길·되돌아가기   3부 기지부터: 한 방향 탈출", font=f2, fill=SUB)
d.text((24, 88), "갈래 순서: 동굴 깊은 곳 → 굴뚝·관제 시설 → 지하 선로 → 기지 문   (바깥 능선은 언제든, 선택)", font=f2, fill=SUB)
# 범례
lx, ly = 24, 892
for i, (lab, fill, edge) in enumerate([("지금 있는 구역", OLD, SUB), ("새로 만들 구역", (60, 44, 30), NEW), ("한 방향 탈출", (70, 30, 32), RED), ("선택 구역", (34, 52, 80), OPT)]):
    x = lx + i*190; d.rounded_rectangle((x, ly, x+34, ly+22), 5, fill=fill, outline=edge, width=2); d.text((x+42, ly+11), lab, font=f2, fill=INK, anchor="lm")
for i, (lab, col, dash) in enumerate([("필요한 능력·조건", AMB, False), ("지름길·빠른 이동", OPT, True), ("되돌아갈 수 없음", RED, False)]):
    x = lx + 800 + i*240
    if dash:
        for j in range(0, 40, 12): d.line((x+j, ly+11, x+j+6, ly+11), fill=col, width=3)
    else: d.line((x, ly+11, x+40, ly+11), fill=col, width=3)
    d.text((x+50, ly+11), lab, font=f2, fill=INK, anchor="lm")
d.text((24, 930), "처음부터: 밀기 · 점프 · 2단 점프 · 웅크리기 · 힘 모으기 · 샷건 반동 · 들이받기     뒤로 미룸: 벽 매달리기 · 내리꽂기 · 선로 붙기 · 활공", font=f2, fill=SUB)
im.save(os.path.join(HERE, "map_plan.png")); print("saved", im.size)
