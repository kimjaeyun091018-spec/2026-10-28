# 스노워 방 배치도 그림 (../rooms_plan.json을 읽음). 실행: python3 room_plan.py → room_plan.png
import os, json
from PIL import Image, ImageDraw, ImageFont
HERE = os.path.dirname(os.path.abspath(__file__))
P = json.load(open(os.path.join(HERE, "..", "rooms_plan.json"), encoding="utf-8"))
F = "/usr/share/fonts/truetype/wqy/wqy-zenhei.ttc"
fT, fN, fS, fL = (ImageFont.truetype(F, s) for s in (26, 14, 12, 15))
S, OX, OY = 2.3, 40, 130
BG, INK, SUB = (14, 20, 34), (242, 248, 252), (191, 224, 244)
AMB, RED, OPEN = (255, 210, 122), (228, 120, 100), (191, 224, 244)
W, H = 1620, 640
im = Image.new("RGB", (W, H), BG); d = ImageDraw.Draw(im)
hexc = lambda h: tuple(int(h[i:i+2], 16) for i in (1, 3, 5))
R = {r["id"]: r for r in P["rooms"]}
def rect(r): return (OX + r["x"]*S, OY + r["y"]*S, OX + (r["x"]+r["w"])*S, OY + (r["y"]+r["h"])*S)
# 화면 한 장 크기 눈금 (27x15칸)
for gx in range(0, 668, 27):
    d.line((OX+gx*S, OY, OX+gx*S, OY+124*S), fill=(22, 30, 48))
for gy in range(0, 125, 15):
    d.line((OX, OY+gy*S, OX+667*S, OY+gy*S), fill=(22, 30, 48))
# 방
MARK = [("등불", "lamp", AMB), ("능력", "dia", (120, 230, 255)), ("중간", "sq", RED), ("보스", "sq", RED), ("체력 조각", "heart", (240, 110, 120)),
        ("쪽지", "note", INK), ("기록", "rec", SUB), ("녹음기", "star", (255, 120, 220)), ("전력", "tri", AMB), ("열차역", "bar", (122, 166, 204))]
def icon(kind, x, y, col):
    if kind == "lamp": d.ellipse((x-5, y-5, x+5, y+5), fill=col)
    elif kind == "dia": d.polygon([(x, y-6), (x+5, y), (x, y+6), (x-5, y)], fill=col)
    elif kind == "sq": d.rectangle((x-5, y-5, x+5, y+5), fill=col)
    elif kind == "heart": d.ellipse((x-5, y-5, x, y), fill=col); d.ellipse((x, y-5, x+5, y), fill=col); d.polygon([(x-5, y-2), (x+5, y-2), (x, y+5)], fill=col)
    elif kind == "note": d.rectangle((x-5, y-4, x+5, y+4), outline=col, width=2); d.line((x-4, y-3, x, y, x+4, y-3), fill=col)
    elif kind == "rec": d.rectangle((x-5, y-5, x+5, y+5), outline=col, width=1); [d.line((x-3, y+k, x+3, y+k), fill=col) for k in (-2, 0, 2)]
    elif kind == "star": d.polygon([(x, y-6), (x+2, y-2), (x+6, y-2), (x+3, y+1), (x+4, y+6), (x, y+3), (x-4, y+6), (x-3, y+1), (x-6, y-2), (x-2, y-2)], fill=col)
    elif kind == "tri": d.polygon([(x-1, y-6), (x+4, y-6), (x+1, y), (x+5, y), (x-3, y+6), (x-1, y+1), (x-5, y+1)], fill=col)
    elif kind == "bar": d.rectangle((x-6, y-2, x+6, y+2), fill=col); d.rectangle((x-4, y+3, x-2, y+5), fill=col); d.rectangle((x+2, y+3, x+4, y+5), fill=col)
LABEL = {"deep_a": "left", "crack": "right", "end": "below", "gate": "below", "ridge_s": "left"}
for r in P["rooms"]:
    a = P["areas"][r["area"]]; c = hexc(a["color"])
    fill = tuple(int(v*.28 + 14*.72) for v in c)
    x0, y0, x1, y1 = rect(r)
    d.rectangle((x0, y0, x1, y1), fill=fill, outline=c, width=2 if r["now"] else 3)
    if not r["now"]:   # 새 방: 빗금
        for k in range(int(x0) - int(y1 - y0), int(x1), 9):
            d.line((max(x0, k), y1 - max(0, max(x0, k) - k), min(x1, k + (y1 - y0)), y1 - (min(x1, k + (y1 - y0)) - k)), fill=tuple(int(v*.12 + 14*.88) for v in c))
        d.rectangle((x0, y0, x1, y1), outline=c, width=3)
    name = r["name"]; tw = d.textlength(name, font=fN)
    ks = [(m, col) for key, m, col in MARK if any(key in h for h in r["has"]) and not (key == "보스" and any("중간" in h for h in r["has"]))]
    side = LABEL.get(r["id"]) or ("in" if tw < x1 - x0 - 6 else "right")
    if side == "in":
        d.text(((x0+x1)/2, y0 + 12), name, font=fN, fill=INK, anchor="mm"); iy = y0 + 31
    elif side == "left": d.text((x0 - 5, (y0+y1)/2), name, font=fS, fill=INK, anchor="rm"); iy = y0 + 12
    elif side == "above": d.text(((x0+x1)/2, y0 - 9), name, font=fS, fill=INK, anchor="mm"); iy = y0 + 12
    elif side == "below": d.text(((x0+x1)/2, y1 + 10), name, font=fS, fill=INK, anchor="mm"); iy = y0 + 12
    else: d.text((x1 + 5, (y0+y1)/2), name, font=fS, fill=INK, anchor="lm"); iy = y0 + 12
    per = max(1, int((x1 - x0 - 6)//15)); n = len(ks)
    for i, (m, col) in enumerate(ks):
        row, c = divmod(i, per); cnt = min(per, n - row*per)
        icon(m, (x0+x1)/2 - (cnt-1)*7.5 + c*15, iy + row*15, col)
# 문
def door(da):
    a, b = R[da["a"]], R[da["b"]]
    if da.get("at"):
        x, y = da["at"]; return x, y, ("h" if y in (a["y"], a["y"]+a["h"], b["y"], b["y"]+b["h"]) and not x in (a["x"], a["x"]+a["w"]) else "v")
    ax0, ay0, ax1, ay1 = a["x"], a["y"], a["x"]+a["w"], a["y"]+a["h"]
    bx0, by0, bx1, by1 = b["x"], b["y"], b["x"]+b["w"], b["y"]+b["h"]
    if ax1 == bx0 or bx1 == ax0:
        x = ax1 if ax1 == bx0 else ax0; y = (max(ay0, by0) + min(ay1, by1))/2; return x, y, "v"
    y = ay1 if ay1 == by0 else ay0; x = (max(ax0, bx0) + min(ax1, bx1))/2; return x, y, "h"
for da in P["doors"]:
    x, y, o = door(da); px, py = OX + x*S, OY + y*S
    col = RED if da.get("oneway") else AMB if da.get("need") else OPEN
    if o == "v": d.rectangle((px-4, py-11, px+4, py+11), fill=col, outline=BG)
    else: d.rectangle((px-11, py-4, px+11, py+4), fill=col, outline=BG)
    if da.get("need") and not da.get("oneway"):
        lab = da["need"]; tx, ty, an = (px + 16, py - 11, "lm") if o == "h" else (px, py - 22, "mm")
        if da.get("lab") == "below": tx, ty, an = px, py + 22, "mm"
        bb = d.textbbox((tx, ty), lab, font=fS, anchor=an); d.rectangle((bb[0]-3, bb[1]-2, bb[2]+3, bb[3]+2), fill=BG)
        d.text((tx, ty), lab, font=fS, fill=col, anchor=an)
# 글
d.text((24, 20), "스노워 방 배치도 · 메트로배니아판 (2026-12-17, 엔진에 맞춤)", font=fT, fill=INK)
d.text((24, 58), "크기는 실제 칸 수에 비례 (눈금 한 칸 = 화면 한 장, 27×15칸). 빗금 = 새로 만든 회색 상자 방, 빗금 없음 = 예전 맵에서 잘라 쓴 방. 데이터: yaksil/rooms_plan.json (dark.html ROOMS에서 내보냄)", font=fL, fill=SUB)
d.text((24, 82), "가운데 띠가 예전 가로 맵(큰길). 위는 바깥 능선, 아래는 동굴 깊은 곳·지하 선로. 기지 문부터 오른쪽 끝까지는 한 방향", font=fL, fill=SUB)
ly = 480
for i, (lab, col) in enumerate([("조건 없는 문", OPEN), ("능력·열쇠가 필요한 문", AMB), ("한 방향 문", RED)]):
    x = 24 + i*230; d.rectangle((x, ly, x+22, ly+8), fill=col); d.text((x+30, ly+4), lab, font=fL, fill=INK, anchor="lm")
x = 24; ly2 = 512
for key, m, col in MARK:
    if key in ("보스",): continue
    lab = {"중간": "보스·중간 보스", "등불": "등불 쉼터", "능력": "능력", "체력 조각": "체력 조각", "쪽지": "린의 쪽지", "기록": "기록 단말기", "녹음기": "린의 녹음기", "전력": "전력 스위치", "열차역": "열차역"}[key]
    icon(m, x + 6, ly2, col); d.text((x + 18, ly2), lab, font=fL, fill=INK, anchor="lm"); x += 30 + d.textlength(lab, font=fL) + 14
for i, (k, a) in enumerate(P["areas"].items()):
    x = 24 + i*150; c = hexc(a["color"]); d.rectangle((x, 546, x+22, 562), fill=tuple(int(v*.28 + 14*.72) for v in c), outline=c, width=2)
    d.text((x+30, 554), a["name"], font=fL, fill=INK, anchor="lm")
tot = sum(r["w"]*r["h"] for r in P["rooms"]); new = sum(r["w"]*r["h"] for r in P["rooms"] if not r["now"])
d.text((24, 594), f"방 {len(P['rooms'])}개 · 문 {len(P['doors'])}개 · 방 넓이 합 {tot:,}칸 중 새 방 {new:,}칸 ({new*100//tot}%) · 세계 격자 667×124칸 (예전 667×30)", font=fL, fill=SUB)
im.save(os.path.join(HERE, "room_plan.png")); print("saved", im.size, tot, new)
