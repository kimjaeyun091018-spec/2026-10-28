# 주인공 프레임 48px(f48/) → 32px (2026-12-08). 캐릭터를 2/3 크기로 줄여 몸 판정(18×30)과 그림 키를 맞춤
# 32칸 하나가 48칸 1.5개를 덮는다. 덮는 넓이로 색마다 표를 주고(어두운 외곽선은 1.6배), 가장 많은 색을 고른다
# 실행: python3 down32.py  (f48/의 11장 → 이 폴더의 32px 11장, 비교 그림 f48/cmp32.png)
import sys, numpy as np
from PIL import Image
from collections import defaultdict
import os
HERE=os.path.dirname(os.path.abspath(__file__)); SRC=os.path.join(HERE,'f48')+'/'
names=["idle","run1","run2","run3","run4","rise","air","crouch","tuck","wall","wallslide"]
def down(a, N=32, S=48):
    out=np.zeros((N,N,4),np.uint8); k=S/N
    for y in range(N):
        for x in range(N):
            w=defaultdict(float); tot=0
            y0,y1,x0,x1=y*k,(y+1)*k,x*k,(x+1)*k
            for sy in range(int(y0),int(np.ceil(y1))):
                for sx in range(int(x0),int(np.ceil(x1))):
                    ov=(min(y1,sy+1)-max(y0,sy))*(min(x1,sx+1)-max(x0,sx))
                    p=a[sy,sx]
                    if p[3]<128: w['t']+=ov; continue
                    lum=p[:3].astype(int).sum()
                    # 어두운 색(외곽선)에 가중치: 선이 끊기지 않게
                    wt=ov*(1.6 if lum<150 else 1)
                    w[tuple(p[:3])]+=wt
            best=max(w,key=w.get)
            if best=='t' and w['t']<=sum(v for kk,v in w.items() if kk!='t')*1.0: best=max((kk for kk in w if kk!='t'),key=w.get,default='t')
            if best!='t': out[y,x,:3]=best; out[y,x,3]=255
    return out
sheet=Image.new('RGBA',(len(names)*(48+4)*4,(48*2+8)*4),(60,70,90,255))
for i,n in enumerate(names):
    a=np.asarray(Image.open(SRC+n+'.png').convert('RGBA'))
    o=down(a); Image.fromarray(o).save(os.path.join(HERE, n+'.png'))
    sheet.paste(Image.fromarray(a).resize((192,192),Image.NEAREST),(i*208,0),Image.fromarray(a).resize((192,192),Image.NEAREST))
    im=Image.fromarray(o).resize((128,128),Image.NEAREST); sheet.paste(im,(i*208+32,208),im)
sheet.save(os.path.join(HERE,'f48','cmp32.png'))
