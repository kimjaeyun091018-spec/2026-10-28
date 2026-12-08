# 주인공 프레임에서 그려 넣은 스카프 꼬리를 지운다 (게임에서 줄로 따로 그리기 위해, 2026-12-08)
# 사용: art/hero 안에서 python3 descarf.py .  → orig/의 원본을 읽어 f48/에 같은 이름으로 저장(그다음 down32.py)하고, 목 뒤 위치 [x, y]를 출력
# 출력값에 x+1(몸 안쪽으로 한 칸)을 한 것이 dark.html의 HERO_NECK
import numpy as np, json, sys
from PIL import Image
from collections import deque
D = sys.argv[1]
def kind(c):
    r,g,b,a = [int(v) for v in c]
    if a < 128: return 'none'
    if r+g+b < 60: return 'ink'
    if r > g*1.35 and r > b*1.3 and r < 200: return 'red'
    if r > 170 and g > 150 and b > 120 and r - b < 75: return 'beige'   # 파카(연한 모래색). 스카프의 밝은 주황은 빼야 함
    return 'other'
out = {}
for n in ['idle','run1','run2','run3','run4','rise','air','crouch']:
    a = np.array(Image.open(f'{D}/orig/{n}.png').convert('RGBA'))
    K = [[kind(a[y,x]) for x in range(48)] for y in range(48)]
    al = a[:,:,3] > 0
    ys = np.where(al.any(1))[0]; top = ys[0]
    # 두건 뒤끝: 머리 위 8줄의 가장 왼쪽 칸
    hood_left = min(np.where(al[y])[0][0] for y in range(top, top+8))
    if n not in ('idle','crouch'):
        # 움직이는 프레임: 꼬리가 두건 높이까지 올라올 수 있어, 두건(베이지)의 가장 왼쪽 칸 - 1(외곽선)로 잡는다
        hood_left = min(next((x for x in range(48) if K[y][x] == 'beige'), 48) for y in range(top, top+8)) - 1
    # 목 둘레 빨간 줄: 두건 뒤끝 바로 오른쪽(1~4칸)에 빨강이 있는 줄들
    neck_rows = [y for y in range(top, top+24) if any(K[y][x] == 'red' for x in range(hood_left, hood_left+5))]
    ny = int(round(np.mean(neck_rows))) if neck_rows else top+12
    removed = 0
    if n not in ('idle','crouch'):
        # 코트(베이지)가 두건 뒤끝보다 왼쪽에 처음 나오는 줄 = 꼬리를 지울 수 있는 마지막 줄 다음
        coat_top = next((y for y in range(top+6, 48) if any(K[y][x] == 'beige' for x in range(0, hood_left))), 48)
        # 두건 뒤끝 왼쪽, 코트가 나오기 전 줄들은 꼬리뿐이라 색과 상관없이 모두 지운다
        seen = {(y,x) for y in range(top, coat_top) for x in range(0, hood_left) if K[y][x] != 'none'}
        for y,x in seen: a[y,x] = (0,0,0,0)
        removed = len(seen)
        # 몸통에 붙지 않은 작은 조각(꼬리 끝 잔여)을 지운다
        al2 = a[:,:,3] > 0; lab = -np.ones((48,48), int); comps = []
        for y in range(48):
            for x in range(48):
                if al2[y,x] and lab[y,x] < 0:
                    q = deque([(y,x)]); lab[y,x] = len(comps); pts = []
                    while q:
                        cy, cx = q.popleft(); pts.append((cy,cx))
                        for dy, dx in ((-1,0),(1,0),(0,-1),(0,1)):   # 상하좌우로만 이어진 것 (대각선으로 닿은 꼬리 끝은 따로)
                                yy, xx = cy+dy, cx+dx
                                if 0 <= yy < 48 and 0 <= xx < 48 and al2[yy,xx] and lab[yy,xx] < 0: lab[yy,xx] = len(comps); q.append((yy,xx))
                    comps.append(pts)
        big = max(comps, key=len)
        for c in comps:
            if c is not big and len(c) < 40:
                for y,x in c: a[y,x] = (0,0,0,0); removed += 1
        # 외톨이 칸 정리
        al2 = a[:,:,3] > 0
        for y in range(48):
            for x in range(48):
                if al2[y,x] and x < hood_left and y < coat_top and al2[max(0,y-1):y+2, max(0,x-1):x+2].sum() <= 1: a[y,x] = (0,0,0,0)
    Image.fromarray(a).save(f'{D}/f48/{n}.png')   # 48px는 f48/에 저장 (게임 그림은 down32.py로 줄인 32px)
    out[n] = [int(hood_left), ny]
    print(n, 'hood_left', hood_left, 'neck_y', ny, 'removed', removed)
print(json.dumps(out))
