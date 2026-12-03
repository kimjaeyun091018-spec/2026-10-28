# 약실 그림 생성기: 게임에 쓰는 모든 그림을 이 파일 하나로 만든다 (Kaggle GPU 노트북에서 실행).
# 화풍을 맞추는 장치
#  1) 모든 프롬프트 끝에 같은 STYLE 문장을 붙인다
#  2) 같은 모델(SDXL-Turbo), 같은 단계 수, 고정 시드
#  3) 생성 후 모든 그림을 공통 팔레트(PALETTE_SIZE색) 하나로 줄인다 → 색감이 강제로 같아진다
#  4) 기준 그림(STYLE_REF) 하나를 먼저 만들고, 나머지는 IP-Adapter로 그 화풍을 따라 그린다.
#     내용까지 베끼지 않도록 화풍을 맡는 층에만 적용한다 (InstantStyle 방식)
#  5) 배경은 가로로, 지형 무늬는 가로세로로 이음매 없이 반복되게 만든다 (합성곱 원형 패딩)
# 게임에 쓰는 것(시드 번호): IP-Adapter 적용판 실행 후 다시 고름 (이전 판: bg_out 0, bg_cave 1, bg_hall 1, tex_out 1, tex_cave 1, tex_hall 1, player 3, guard 0, crawler 1)
#  → yaksil/art/ 에 배경은 jpg, 무늬는 128px png(4배 축소), 캐릭터는 높이 140/100px png로 저장
# 새 그림이 필요하면 다른 노트북을 만들지 말고 ASSETS에 한 줄 추가해서 전체를 다시 돌린다.
import subprocess, sys, os
# rembg는 CPU로 돌린다: GPU에서는 EP_FAIL이 나거나, 생성 모델과 메모리를 나눠 쓰다 모자라 멈춘다
subprocess.run([sys.executable, "-m", "pip", "install", "-q", "rembg", "onnxruntime"], check=False)
try:
    import diffusers  # noqa
except ImportError:
    subprocess.run([sys.executable, "-m", "pip", "install", "-q", "diffusers", "accelerate"], check=True)
import torch, torch.nn.functional as F
from diffusers import AutoPipelineForText2Image
from PIL import Image

STYLE = ("2D side-scrolling video game art, flat painterly style, simple bold shapes, soft edges, "
         "limited muted palette of deep indigo, plum purple, dusty rose, rust orange and warm sand, "
         "moody dusk lighting, no text, no watermark")
CHAR = "solo, one single figure only, full body, side view profile, centered with empty space around, plain white background, no turnaround, no multiple views"
PALETTE_SIZE = 48
# 화풍 기준: ASSETS 맨 앞 그림의 이 시드. 나머지 그림은 모두 이 그림의 화풍을 따른다
STYLE_REF = ("bg_out", 0)
IP_SCALE = 0.7

# kind: bg = 가로 반복 배경, tex = 가로세로 반복 무늬, char = 배경을 지운 캐릭터
ASSETS = [
    ("bg_out",  "bg",   "wide background of desert badlands at dusk, layered flat mesa silhouettes, large low setting sun, starry indigo sky, dust haze, empty landscape, no people"),
    ("bg_cave", "bg",   "wide background of a dark underground cavern interior, layered rock pillars and hanging stalactites, faint purple glow far away, deep shadows, empty, no people"),
    ("bg_hall", "bg",   "wide background of the interior of an abandoned frontier fortress storehouse at night, dark brick walls, wooden beams and pillars, dim hanging lamps, empty, no people"),
    ("tex_out", "tex",  "seamless texture of layered red sandstone rock, flat front view, uniform pattern filling the whole frame"),
    ("tex_cave","tex",  "seamless texture of dark purple cave rock, cracked stone, flat front view, uniform pattern filling the whole frame"),
    ("tex_hall","tex",  "seamless texture of old dark purple brick wall, flat front view, uniform pattern filling the whole frame"),
    ("player",  "char", "a lone wanderer wearing a sand-colored poncho with a rust-red stripe and a wide brimmed dark brown hat, dark trousers, boots, standing, arms at sides, empty hands, no weapon"),
    ("guard",   "char", "a fortress guard in a long purple-gray coat and flat cap, holding a rifle, standing"),
    ("crawler", "char", "a blind pale cave creature crawling on all fours, long thin spider-like limbs, smooth eyeless head, hunched low body"),
]
SEEDS = {"bg": 3, "tex": 3, "char": 6}
SIZE = {"bg": (1024, 576), "tex": (512, 512), "char": (512, 512)}

pipe = AutoPipelineForText2Image.from_pretrained("stabilityai/sdxl-turbo", torch_dtype=torch.float16, variant="fp16").to("cuda")
convs = [m for net in (pipe.unet, pipe.vae) for m in net.modules() if isinstance(m, torch.nn.Conv2d) and m.padding != (0, 0)]

def set_tiling(mx, my):
    # mx, my: "circular"(이어짐) 또는 None(보통)
    for m in convs:
        if mx is None and my is None:
            if "forward" in m.__dict__: del m.forward
            continue
        py, px = m.padding
        def fwd(x, m=m, px=px, py=py):
            x = F.pad(x, (px, px, 0, 0), mode=mx or "constant")
            x = F.pad(x, (0, 0, py, py), mode=my or "constant")
            return F.conv2d(x, m.weight, m.bias, m.stride, 0, m.dilation, m.groups)
        m.forward = fwd

try:
    from rembg import remove, new_session
    sess = new_session("isnet-general-use", providers=["CPUExecutionProvider"])
except Exception as e:
    print("rembg unavailable:", e); remove = None

os.makedirs("raw", exist_ok=True); os.makedirs("out", exist_ok=True)
made = []
ref = None
assert ASSETS[0][0] == STYLE_REF[0], "화풍 기준 그림이 ASSETS 맨 앞에 있어야 한다"
for ai, (name, kind, desc) in enumerate(ASSETS):
    if ai == 1:
        # 기준 그림이 나온 뒤에 IP-Adapter를 붙이고, 화풍 층(up block_0의 두 번째 어텐션)에만 건다
        ref = Image.open(f"raw/{STYLE_REF[0]}_{STYLE_REF[1]}.png").convert("RGB")
        pipe.load_ip_adapter("h94/IP-Adapter", subfolder="sdxl_models", weight_name="ip-adapter_sdxl.bin")
        pipe.set_ip_adapter_scale({"up": {"block_0": [0.0, IP_SCALE, 0.0]}})
    set_tiling("circular" if kind in ("bg", "tex") else None, "circular" if kind == "tex" else None)
    prompt = f"{desc}. {CHAR + ', ' if kind == 'char' else ''}{STYLE}"
    w, h = SIZE[kind]
    for s in range(SEEDS[kind]):
        g = torch.Generator("cuda").manual_seed(7000 + ai * 100 + s)
        extra = {"ip_adapter_image": ref} if ref is not None else {}
        img = pipe(prompt=prompt, num_inference_steps=4, guidance_scale=0.0, width=w, height=h, generator=g, **extra).images[0]
        img.save(f"raw/{name}_{s}.png")
        if kind == "char" and remove:
            try:
                img = remove(img, session=sess)
                bb = img.getbbox()
                if bb: img = img.crop(bb)
            except Exception as e:
                print("rembg failed", name, s, e)
        made.append((name, kind, s, img.convert("RGBA")))
set_tiling(None, None)

# 공통 팔레트: 모든 그림의 (보이는) 픽셀을 모아 색 PALETTE_SIZE개를 뽑는다
samples = []
for name, kind, s, img in made:
    im = img.copy(); im.thumbnail((256, 256))
    rgb = Image.new("RGB", im.size, (0, 0, 0)); rgb.paste(im, mask=im.split()[3])
    if kind == "char":  # 투명한 곳은 빼고 캐릭터 색만
        px = [p for p, a in zip(rgb.getdata(), im.split()[3].getdata()) if a > 128]
        if not px: continue
        rgb = Image.new("RGB", (len(px), 1)); rgb.putdata(px)
    samples.append(rgb)
tw = sum(i.width * i.height for i in samples)
strip = Image.new("RGB", (tw, 1)); x = 0
for i in samples:
    d = list(i.getdata()); part = Image.new("RGB", (len(d), 1)); part.putdata(d); strip.paste(part, (x, 0)); x += len(d)
pal = strip.quantize(colors=PALETTE_SIZE, method=Image.Quantize.MEDIANCUT)
pal.resize((PALETTE_SIZE * 8, 8)).convert("RGB").save("out/palette.png")

for name, kind, s, img in made:
    q = img.convert("RGB").quantize(palette=pal, dither=Image.Dither.NONE).convert("RGBA")
    q.putalpha(img.split()[3])
    q.save(f"out/{name}_{s}.png")

# 한눈에 보기
thumbs = [Image.open(f"out/{n}_{s}.png") for n, k, s, _ in made]
cell = 200; cols = 6; rows = (len(thumbs) + cols - 1) // cols
sheet = Image.new("RGB", (cols * cell, rows * cell), (40, 40, 48))
for i, t in enumerate(thumbs):
    t = t.copy(); t.thumbnail((cell - 8, cell - 8))
    bgc = Image.new("RGB", t.size, (90, 90, 100)); bgc.paste(t, mask=t.split()[3])
    sheet.paste(bgc, ((i % cols) * cell + 4, (i // cols) * cell + 4))
sheet.save("out/sheet.png")
print("done", len(made))
