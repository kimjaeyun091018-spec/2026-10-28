# PixelLab 주인공 시험 (2026-12-15). 실행: python3 plab_gen.py <출력폴더>  — 토큰은 프록시가 넣는다(코드에는 가짜 값)
import json, base64, sys, urllib.request, os
OUT=sys.argv[1]; ART="/home/user/2026-10-28/yaksil/art"
def b64(p): return {"type":"base64","base64":base64.b64encode(open(p,"rb").read()).decode(),"format":"png"}
PROMPT=("a small agile wanderer, short waist-length hooded parka in pale sand color with a rust-red stripe, "
 "fur-trimmed hood, snow goggles on the forehead, long red scarf, slim dark trousers, sturdy boots, "
 "empty hands, no weapon, side view facing right, slightly crouched athletic stance, leaning forward, "
 "full body, legs clearly visible")
pal=b64(f"{ART}/ice_palette.png")
def call(ep, body, name):
    req=urllib.request.Request("https://api.pixellab.ai/v2/"+ep, data=json.dumps(body).encode(),
        headers={"Content-Type":"application/json","Authorization":"Bearer proxy-injected"})
    try:
        r=json.load(urllib.request.urlopen(req, timeout=180))
    except urllib.error.HTTPError as e:
        print(name, "ERR", e.code, e.read()[:400]); return
    img=r["image"]["base64"].split(",")[-1]
    open(f"{OUT}/{name}.png","wb").write(base64.b64decode(img))
    print(name, "usage", r.get("usage"))
common=dict(description=PROMPT, image_size={"width":48,"height":48}, view="side", direction="east",
            no_background=True, color_image=pal, outline="single color black outline",
            shading="medium shading", detail="medium detail")
for s in [101,202,303]:
    call("create-image-pixflux", dict(common, seed=s), f"pixflux_s{s}")
for s in [101,202]:
    call("create-image-bitforge", dict(common, seed=s, style_image=b64(f"{ART}/hero/f48/idle.png"), style_strength=50), f"bitforge_s{s}")
