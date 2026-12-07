# 약실 어둠길: Qwen-Image-Edit-2511(Apache 2.0)로 주인공 기준 그림의 자세·옷 바꾸기 시험
import subprocess, sys, os, io, time, base64, json, traceback
def sh(c): print("$", c, flush=True); subprocess.run(c, shell=True)
sh(f"{sys.executable} -m pip install -q -U bitsandbytes gguf")
# Kaggle 기본 torchao(0.10)가 있으면 LoRA를 못 얹는다(LoRA 학습 때와 같은 오류) -> 지운다
sh(f"{sys.executable} -m pip uninstall -y -q torchao")
os.environ["PYTORCH_CUDA_ALLOC_CONF"] = "expandable_segments:True"
import torch
from PIL import Image
from huggingface_hub import HfApi, hf_hub_download
import diffusers
from diffusers import QwenImageEditPlusPipeline, QwenImageTransformer2DModel, GGUFQuantizationConfig
from transformers import Qwen2_5_VLForConditionalGeneration, BitsAndBytesConfig
print("diffusers", diffusers.__version__, "gpus", torch.cuda.device_count(), flush=True)
os.makedirs("out", exist_ok=True)
T0 = time.time()
def log(*a): print(f"[{time.time()-T0:7.1f}s]", *a, flush=True)

SRC = Image.open(io.BytesIO(base64.b64decode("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"))).convert("RGBA")
S = 512; UP = 10   # 48px -> 480px (10배, 계단 유지) -> 512 흰 바탕
def prep(im):
    c = Image.new("RGB", (S, S), (255, 255, 255))
    big = im.resize((48*UP, 48*UP), Image.NEAREST)
    c.paste(big, ((S-48*UP)//2, (S-48*UP)//2), big)
    return c
src_img = prep(SRC); src_img.save("out/input.png")
PAL_SRC = SRC  # 원본 스프라이트의 색으로 줄이기

api = HfApi()
CANDS = []
try:
    fs = [s.rfilename for s in api.model_info("unsloth/Qwen-Image-Edit-2511-GGUF").siblings if s.rfilename.endswith(".gguf")]
    log("unsloth 2511 files:", fs)
    pick = [f for f in fs if "Q4_K_S" in f] or [f for f in fs if "Q4" in f]
    if pick: CANDS.append(("Qwen/Qwen-Image-Edit-2511", "unsloth/Qwen-Image-Edit-2511-GGUF", pick[0], "lightx2v/Qwen-Image-Edit-2511-Lightning", "Qwen-Image-Edit-2511-Lightning-4steps-V1.0-bf16.safetensors"))
except Exception as e: log("list err", e)
CANDS.append(("Qwen/Qwen-Image-Edit-2509", "QuantStack/Qwen-Image-Edit-2509-GGUF", "Qwen-Image-Edit-2509-Q4_K_S.gguf", "lightx2v/Qwen-Image-Lightning", "Qwen-Image-Edit-2509/Qwen-Image-Edit-2509-Lightning-4steps-V1.0-bf16.safetensors"))

DT = torch.bfloat16
transformer = None
for base, grepo, gfile, lrepo, lfile in CANDS:
    try:
        log("load transformer", grepo, gfile)
        path = hf_hub_download(grepo, gfile)
        transformer = QwenImageTransformer2DModel.from_single_file(path, quantization_config=GGUFQuantizationConfig(compute_dtype=DT), torch_dtype=DT, config=base, subfolder="transformer")
        BASE, LREPO, LFILE, GFILE = base, lrepo, lfile, gfile
        break
    except Exception:
        traceback.print_exc(); transformer = None
assert transformer is not None
log("load text encoder (4bit)")
te = Qwen2_5_VLForConditionalGeneration.from_pretrained(BASE, subfolder="text_encoder",
    quantization_config=BitsAndBytesConfig(load_in_4bit=True, bnb_4bit_quant_type="nf4", bnb_4bit_compute_dtype=DT), dtype=DT, device_map={"": 1})
pipe = QwenImageEditPlusPipeline.from_pretrained(BASE, transformer=transformer, text_encoder=te, torch_dtype=DT)
STEPS, CFG, LORA = 4, 1.0, True
try:
    pipe.load_lora_weights(LREPO, weight_name=LFILE); log("lightning lora ok")
except Exception:
    traceback.print_exc(); STEPS, CFG, LORA = 24, 4.0, False; log("no lightning -> steps", STEPS)
# 조건 그림을 1024²로 키우지 않도록(속도): 512² 로 제한
import diffusers.pipelines.qwenimage.pipeline_qwenimage_edit_plus as P
for k in dir(P):
    if k.isupper() and "SIZE" in k: log("const", k, getattr(P, k))
if hasattr(P, "VAE_IMAGE_SIZE"): P.VAE_IMAGE_SIZE = S * S
# 두 GPU에 나눠 싣기: 0번=본체(transformer)만, 1번=텍스트 인코더·VAE
G0, G1 = torch.device("cuda:0"), torch.device("cuda:1")
pipe.transformer.to(G0); pipe.vae.to(G1)
type(pipe)._execution_device = property(lambda self: G0)
_gq = pipe._get_qwen_prompt_embeds
def _gq2(prompt=None, image=None, device=None, dtype=None):
    e, m = _gq(prompt, image, G1, dtype); return e.to(G0), m.to(G0)
pipe._get_qwen_prompt_embeds = _gq2
_enc = pipe._encode_vae_image
pipe._encode_vae_image = lambda image, generator: _enc(image.to(G1), generator).to(G0)
_dec = pipe.vae.decode
def _dec2(z, *a, **k):
    r = _dec(z.to(G1), *a, **k)
    if isinstance(r, tuple): return tuple(t.to(G0) for t in r)
    r.sample = r.sample.to(G0); return r
pipe.vae.decode = _dec2
log("gpu0", round(torch.cuda.memory_allocated(0)/1e9, 2), "GB  gpu1", round(torch.cuda.memory_allocated(1)/1e9, 2), "GB")
pipe.set_progress_bar_config(disable=True)

KEEP = ("Keep the exact same character: same face, goggles, red scarf, same colors, same proportions. "
        "Keep the exact same chunky 48x48 pixel art style with hard pixel edges and dark outline, no blur, no new details. "
        "Side view facing right, full body, plain white background. ")
TESTS = [
    ("nogun",  "Remove the shotgun completely. Both hands are empty, arms relaxed at the sides. "),
    ("short",  "Remove the shotgun. Change the long coat into a short waist-length hooded parka so the legs and trousers are clearly visible. Empty hands. "),
    ("run",    "Remove the shotgun. The character is running fast, leaning forward, one leg far forward and the other far back, arms swinging, scarf trailing behind. "),
    ("jump",   "Remove the shotgun. The character is jumping in mid-air, knees tucked up, arms raised, scarf flowing upward. "),
    ("crouch", "Remove the shotgun. The character is crouching low after landing, knees deeply bent, body lowered, one hand touching the ground. "),
    ("idle",   "The character stands in a relaxed idle pose, holding nothing, slightly crouched athletic stance, leaning forward. "),
]
NEG = "blurry, smooth shading, realistic, 3d render, extra limbs, text, watermark"
def run(img, prompt, seed):
    g = torch.Generator("cpu").manual_seed(seed)
    kw = dict(image=[img], prompt=prompt, num_inference_steps=STEPS, generator=g, height=S, width=S)
    if CFG > 1: kw.update(true_cfg_scale=CFG, negative_prompt=NEG)
    else: kw.update(true_cfg_scale=1.0)
    return pipe(**kw).images[0]

# 48px로 줄이기: 흰 바탕을 빼고 원본과 같은 키(44px)로 맞춘 뒤 원본 색으로 줄임
pal = PAL_SRC.convert("RGB").quantize(colors=32, method=Image.MEDIANCUT)
def to48(im):
    im = im.convert("RGB")
    import numpy as np
    a = np.asarray(im).astype(int)
    fg = (np.abs(a - 255).sum(2) > 60)
    ys, xs = np.where(fg)
    if len(ys) == 0: return Image.new("RGBA", (48, 48))
    box = (xs.min(), ys.min(), xs.max()+1, ys.max()+1)
    crop = im.crop(box); m = Image.fromarray((fg*255).astype("uint8")).crop(box)
    h = 44; w = max(1, round(crop.width * h / crop.height))
    if w > 48: w = 48; h = max(1, round(crop.height * 48 / crop.width))
    c = crop.resize((w, h), Image.BOX).quantize(palette=pal, dither=Image.Dither.NONE).convert("RGBA")
    mm = m.resize((w, h), Image.BOX).point(lambda v: 255 if v > 110 else 0)
    c.putalpha(mm)
    out = Image.new("RGBA", (48, 48)); out.paste(c, ((48-w)//2, 47-h), c); return out

results = []
def save_sheet():
    cell = 256
    sheet = Image.new("RGB", (cell*2*len(results) if results else cell, cell), (60, 60, 70))
    for i, (tag, im, sm) in enumerate(results):
        sheet.paste(im.resize((cell, cell)), (i*2*cell, 0))
        bg = Image.new("RGBA", (48, 48), (222, 226, 232, 255)); bg.alpha_composite(sm)
        sheet.paste(bg.resize((cell-8, cell-8), Image.NEAREST), (i*2*cell+cell+4, 4))
    sheet.save("out/sheet.png")

def go(tag, img, prompt, seed):
    t = time.time()
    try:
        im = run(img, KEEP + prompt, seed)
    except Exception:
        traceback.print_exc(); return None
    im.save(f"out/{tag}.png"); sm = to48(im); sm.save(f"out/{tag}_48.png")
    results.append((tag, im, sm)); save_sheet()
    log(tag, f"{time.time()-t:.1f}s", "peak gpu0", round(torch.cuda.max_memory_allocated(0)/1e9, 1), "gpu1", round(torch.cuda.max_memory_allocated(1)/1e9, 1), "GB")
    return im

log("model", BASE, GFILE, "lora", LORA, "steps", STEPS)
first = go("short_s1", src_img, TESTS[1][1], 1)
for key, p in TESTS:
    for seed in (1, 2):
        if key == "short" and seed == 1: continue
        go(f"{key}_s{seed}", src_img, p, seed)
# 이어서: 짧은 파카·빈손 결과를 새 기준으로 삼아 동작 뽑기
if first is not None:
    base2 = prep(to48(first))
    base2.save("out/base2.png")
    for key in ("run", "jump", "crouch"):
        p = dict(TESTS)[key].replace("Remove the shotgun. ", "")
        go(f"chain_{key}", base2, p, 3)
json.dump({"base": BASE, "gguf": GFILE, "lora": LFILE if LORA else None, "steps": STEPS, "cfg": CFG, "size": S, "keep": KEEP, "tests": TESTS}, open("out/settings.json", "w"), indent=1, ensure_ascii=False)
log("done")
