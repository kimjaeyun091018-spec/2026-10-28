# 스노워 맵 구조 그림, 메트로배니아판 (STORY.md 6장). 실행: python3 map_plan.py → map_plan.png
import os, math
from PIL import Image, ImageDraw, ImageFont
HERE = os.path.dirname(os.path.abspath(__file__))
F = "/usr/share/fonts/truetype/wqy/wqy-zenhei.ttc"
f1, f2, f3, f4 = (ImageFont.truetype(F, s) for s in (20, 15, 13, 26))
W, H = 1620, 1000
BG, INK, SUB = (14, 20, 34), (242, 248, 252), (191, 224, 244)
OPEN, AMB, OPT, RED, NEWC = (191, 224, 244), (255, 210, 122), (122, 166, 204), (228, 120, 100), (217, 160, 102)
im = Image.new("RGB", (W, H), BG); d = ImageDraw.Draw(im)
BW, BH = 236, 84
# 이름: (가운데 x, y, 제목, 줄1, 줄2, 종류)  종류: old 있음, new 새로, one 한 방향, opt 선택
N = {
 "ridge": (330, 190, "바깥 능선 (선택)", "활공 · 린의 녹음기", "체력 조각", "opt"),
 "fac":   (790, 190, "관제 시설", "중간: 로봇 6 봉쇄전", "내리꽂기 · 관제 출입증", "old"),
 "chim":  (790, 375, "얼음 굴뚝", "세로 통로", "", "old"),
 "boss":  (1150, 375, "궤도 기지", "보스: 수호기", "", "one"),
 "aval":  (1460, 375, "눈사태 비탈", "한 번만 일어나는 탈출", "", "one"),
 "snow":  (150, 560, "설원", "시작 · 바깥", "", "old"),
 "cave":  (470, 560, "얼음 동굴", "눈먼 것들 · 조명탄", "", "old"),
 "hub":   (790, 560, "얼어붙은 역", "가운데 교차로", "경비 봉쇄전 · 연막탄", "old"),
 "gate":  (1150, 560, "기지 문", "출입증 + 전력", "돌아올 수 없음 (저장)", "old"),
 "rail":  (1460, 560, "끊긴 선로", "한 방향 질주", "", "one"),
 "deep":  (470, 760, "동굴 깊은 곳", "중간: 둥지 어미", "벽 매달리기 (린의 장갑)", "new"),
 "under": (790, 760, "지하 선로·변전소", "중간: 선로 청소 기계", "선로 붙기 · 전력", "new"),
 "end":   (1460, 760, "종착역", "반전 · 결말 둘", "(녹음기가 있으면 진짜 결말)", "new"),
}
X = lambda k: N[k][0]; Y = lambda k: N[k][1]
def side(k, o, s=0):
    x, y = N[k][:2]
    return {"l": (x-BW/2, y+s), "r": (x+BW/2, y+s), "t": (x+s, y-BH/2), "b": (x+s, y+BH/2)}[o]
def hd(xa, ya, xb, yb, col):
    a = math.atan2(yb-ya, xb-xa)
    d.polygon([(xb, yb), (xb-13*math.cos(a-.45), yb-13*math.sin(a-.45)), (xb-13*math.cos(a+.45), yb-13*math.sin(a+.45))], fill=col)
def seg(a, b, col, dash):
    (x0, y0), (x1, y1) = a, b
    if dash:
        n = max(1, int(max(abs(x1-x0), abs(y1-y0))//11))
        for i in range(0, n, 2): d.line((x0+(x1-x0)*i/n, y0+(y1-y0)*i/n, x0+(x1-x0)*(i+1)/n, y0+(y1-y0)*(i+1)/n), fill=col, width=3)
    else: d.line((x0, y0, x1, y1), fill=col, width=3)
def path(pts, col=OPEN, two=True, dash=False, label="", at=None, anchor="mm"):
    for i in range(len(pts)-1): seg(pts[i], pts[i+1], col, dash)
    hd(*pts[-2], *pts[-1], col)
    if two: hd(*pts[1], *pts[0], col)
    if label:
        bb = d.textbbox(at, label, font=f2, anchor=anchor)
        d.rectangle((bb[0]-5, bb[1]-3, bb[2]+5, bb[3]+3), fill=BG); d.text(at, label, font=f2, fill=col, anchor=anchor)
def box(k):
    x, y, t, s1, s2, kind = N[k]
    fill = {"old": (52, 72, 106), "new": (60, 44, 30), "one": (70, 30, 32), "opt": (34, 52, 80)}[kind]
    edge = {"old": SUB, "new": NEWC, "one": RED, "opt": OPT}[kind]
    d.rounded_rectangle((x-BW/2, y-BH/2, x+BW/2, y+BH/2), 10, fill=fill, outline=edge, width=2 if kind == "old" else 3)
    if s2:
        d.text((x, y-21), t, font=f1, fill=INK, anchor="mm"); d.text((x, y+5), s1, font=f3, fill=SUB, anchor="mm"); d.text((x, y+24), s2, font=f3, fill=SUB, anchor="mm")
    else:
        d.text((x, y-12), t, font=f1, fill=INK, anchor="mm"); d.text((x, y+15), s1, font=f3, fill=SUB, anchor="mm")
# 큰길 (조건 없음)
path([side("snow", "r"), side("cave", "l")])
path([side("cave", "r"), side("hub", "l")])
path([side("cave", "b"), side("deep", "t")], OPEN, two=False, label="떨어져 내려감", at=(X("cave")+12, 660), anchor="lm")
path([side("deep", "r"), side("under", "l")], OPEN, label="낮은 틈", at=((X("deep")+X("under"))/2, Y("deep")-20))
# 능력 문
path([side("hub", "b"), side("under", "t")], AMB, label="내리꽂기 (금 간 바닥)", at=(X("hub")+12, 660), anchor="lm")
path([side("hub", "t"), side("chim", "b")], AMB, label="벽 매달리기", at=(X("hub")+12, 467), anchor="lm")
path([side("chim", "t"), side("fac", "b")], OPEN)
path([side("snow", "t"), (X("snow"), Y("ridge")), side("ridge", "l")], AMB, label="선로 붙기 (높은 선로)", at=(X("snow")+12, 375), anchor="lm")
path([side("ridge", "r"), side("fac", "l")], AMB, label="활공 (지붕으로 건너기)", at=((X("ridge")+X("fac"))/2, Y("fac")-20))
path([side("hub", "r"), side("gate", "l")], AMB, two=False, label="출입증 + 전력", at=((X("hub")+X("gate"))/2, Y("hub")-22))
# 지름길 (한쪽에서만 엶)
path([side("fac", "r"), (X("fac")+170, Y("fac")), (X("fac")+170, Y("hub")-75), (X("hub")+80, Y("hub")-75), (X("hub")+80, Y("hub")-BH/2)], OPT, two=False, dash=True, label="낙하 통로", at=(X("fac")+182, 290), anchor="lm")
path([side("deep", "t", -70), (X("deep")-70, Y("cave")+BH/2)], OPT, two=False, dash=True, label="벽 매달리기로 올라옴", at=(X("deep")-82, 660), anchor="rm")
# 한 방향 탈출
path([side("gate", "t"), side("boss", "b")], RED, two=False)
path([side("boss", "r"), side("aval", "l")], RED, two=False, label="기지 붕괴", at=((X("boss")+X("aval"))/2, Y("boss")-22))
path([side("aval", "b"), side("rail", "t")], RED, two=False)
path([side("rail", "b"), side("end", "t")], RED, two=False)
# 빠른 이동
path([side("under", "b"), (X("under"), 870), (X("snow"), 870), side("snow", "b")], OPT, dash=True, label="선로 열차: 전력을 켠 뒤 설원 · 역 · 지하 선로 · 관제 시설 쉼터 사이 빠른 이동", at=(470, 870))
for k in N: box(k)
d.text((24, 22), "스노워 맵 구조 · 메트로배니아판 (초안 2026-12-17)", font=f4, fill=INK)
d.text((24, 60), "고리 1: 동굴 → 동굴 깊은 곳 → 지하 선로 → 역     고리 2: 설원 → 바깥 능선 → 관제 시설 → 역 → 동굴 → 설원", font=f2, fill=SUB)
d.text((24, 84), "벽 매달리기 뒤에는 관제 시설과 지하 선로 중 어느 쪽을 먼저 가도 된다. 바깥 능선은 선택 구역(진짜 결말의 녹음기).", font=f2, fill=SUB)
lx, ly = 24, 918
for i, (lab, fill, edge) in enumerate([("지금 있는 구역", (52, 72, 106), SUB), ("새로 만들 구역", (60, 44, 30), NEWC), ("한 방향 탈출", (70, 30, 32), RED), ("선택 구역", (34, 52, 80), OPT)]):
    x = lx + i*180; d.rounded_rectangle((x, ly, x+34, ly+22), 5, fill=fill, outline=edge, width=2); d.text((x+42, ly+11), lab, font=f2, fill=INK, anchor="lm")
for i, (lab, col, dash) in enumerate([("조건 없이 오감", OPEN, False), ("능력·열쇠가 필요", AMB, False), ("지름길·빠른 이동", OPT, True), ("되돌아갈 수 없음", RED, False)]):
    x = lx + 740 + i*215
    seg((x, ly+11), (x+40, ly+11), col, dash); d.text((x+50, ly+11), lab, font=f2, fill=INK, anchor="lm")
d.text((24, 962), "처음부터: 밀기 · 점프 · 2단 점프 · 웅크리기 · 힘 모으기 · 샷건 반동 · 들이받기     얻어야 함: 벽 매달리기 · 내리꽂기 · 선로 붙기 · 활공", font=f2, fill=SUB)
im.save(os.path.join(HERE, "map_plan.png")); print("saved", im.size)
