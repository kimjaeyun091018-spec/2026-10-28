# 약실 어둠길: Qwen-Image-Edit-2511(Apache 2.0)로 빈손 기준 그림(sprites/nogun_s1.png)에서 동작 프레임 뽑기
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

SRC = Image.open(io.BytesIO(base64.b64decode("iVBORw0KGgoAAAANSUhEUgAAADAAAAAwCAYAAABXAvmHAAAE1ElEQVR4nO2Zf0iVVxjHP+feO9tVg8zFXJp42ZL9oROsiBqbwqaQ2yKrMQcbrQVtsiGj/WEM1K4wVmzKoCDDRUUQ/ZH6R6QQUjfXTEdTdq/YEtv1V7Il6iyu4o97z/54u2++u/da3fc4/aMvXO59nnPe5znf95znOec8F55haSEWyagUQjMtpdS+hQAplftbDAJyqKspbENKxjblPlUTkMPdzQQCswblOm3gWgfFflUaku0Xjury2ldfASA1s4C6qjJyd7/DkNcLQGZOkTLfqghI587cEGV/fz9DDyY0YeU6AO6PjdHWN6QsHmwqjAD80j8eoktNSORyRx9CCoQYJwA0VJVReKBSlVt1M9BQXR6i3JS/hZTMAmJsVmbm/DgLczhU70IqXLoW0xaEkMPdzQt26al1gpTs2Z6npVOFME1ASEnbpSsLtgP0nf5WUzyUVcEMAfnrhaMyL301NbU1HK85hvt6i6HDpG8SKQTXzlwEoGPEZ8JdeJiZT5m1MoEXXxIUJa/XlT97xwB474v38dxopaLhGgDOwhztt+Ld2JSxvWnrQ9bDG47VWBG4vKPkOhIB2ONqxwKcyt1M9c3b/P5gfOk3svz01dIRm8rp7lucP1yq648cPUVxWrIuu7yjxKyKY92qGAb/maHtTv/SE8hamSCzE1/g3PAA5w+Xsil/i942PjpB9Z4yAH0GXN5RXV42MyBA1n3/DcJqMxAALXi/++Ag8IhEEHtd7QQUxkHUO7EEhDX847FxsRT/UMLdgRGO1xwjeUYjcTdmNFp3EWF+I5uH8dEJUjILgEeHueLPv2R7yYekZSdz7GytSneAwrMQgPtqu0Gev7Tc11uIjYsloNIhJmdA+ucMcq+7U995I+Fx7U+LqAmEi8KKhmsMRriNBSGFwGaxKGMRNYHgCJJT15g3ZgKmfE75prg7MKLLA55GPYj/L5giYI+zh8TBk6DPfQkeTaIpRJ+FhGDKN0WvuxPPjdYnf0xKTpYfQaCGQfQEpORj54/UVZUZ0mXw9BnxMSHYV1nKoXpX1K7nI2oCAjhb8RWFByq1t/kUN61UhXFi6igBgBDsL9hqaEvJ2Eak4hZS8unbGznZfDNa1wZES0A2VJeHDeATja0RT4jDf/RG6S4ylKTuxt+0gfmnp0HKsJvZvspSms7VaUuvxaPCLaDgLBSs85xovAdS0tNet2B/CfjnZpWVVkzdiQVQ/7AeNH855ezIM3ScnvUDUF5ykJ+0tb/0F5ogLEJIKSVCK58bcrv4T2bST6IKLzTKKnMvb3grVDmllVGEPQ77rI8uT7vyqoSy81dCvJ3XX3PoH2+HVuyKtYF91kf2hgxVrgxQRsA/cc8g22xWvN1tqsxHhAoCcmPOu6yxTuuKq00XKfroE0MnT6db+WUGTKbR4H9hI392MYGf281akXfwr7/1Pj23tB1XCKvSqvS8MZiCbKguZ/L+A3J25zPpmwQgffMuAM58vV/v2OftoaLepZyAshiwr3h+wfamzjuqXBmg4o3I/A1ZunC5wz0/VeptVzo9zAUCy3cGHoeyHW+CtnsrjWRlBBxJ8TiS4vmsYCsWIcIO0rkzl0M7cyFCezRQtoQcSfGsXfGcrqwI3rgeHicsYCxqKdqRlRCIZGQx0uYzLDf8C+WZuC6cl89aAAAAAElFTkSuQmCC"))).convert("RGBA")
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

KEEP = ("Keep the exact same character: same face, goggles, hood, red scarf, beige parka, dark trousers, brown boots, "
        "same colors, same proportions and the same size. Keep the exact same chunky 48x48 pixel art style with hard pixel edges "
        "and dark outline, no blur, no new details. Strict side profile view: the character faces right, head and body turned to the right, "
        "never facing the camera. Empty hands, no weapon. Full body, plain white background. ")
TESTS = [
    ("run1", "Running, contact frame: the near leg is stretched far forward with the heel touching the ground, the far leg is extended behind, the far arm swings forward, body leaning forward, scarf trailing behind. "),
    ("run2", "Running, down frame: the near leg is bent under the body carrying the weight, the far leg is bent and lifting up behind, body slightly lower, leaning forward, scarf trailing behind. "),
    ("run3", "Running, passing frame: the near foot pushes off the ground behind, the far knee is raised high in front, both feet off the ground, body leaning forward, scarf trailing behind. "),
    ("run4", "Running, contact frame: the far leg is stretched far forward with the heel touching the ground, the near leg is extended behind, the near arm swings forward, body leaning forward, scarf trailing behind. "),
    ("run5", "Running, down frame: the far leg is bent under the body carrying the weight, the near leg is bent and lifting up behind, body slightly lower, leaning forward, scarf trailing behind. "),
    ("run6", "Running, passing frame: the far foot pushes off the ground behind, the near knee is raised high in front, both feet off the ground, body leaning forward, scarf trailing behind. "),
    ("jump_up", "Jump take-off, rising in mid-air: body stretched upward, legs straight down below, arms raised up, scarf flowing down below. "),
    ("jump_top", "Top of the jump in mid-air: knees tucked up toward the chest, arms out to the sides, scarf floating. "),
    ("jump_fall", "Falling down in mid-air after a jump: legs reaching down ready to land, arms raised above the shoulders, scarf flowing upward. "),
    ("land", "Landing squash on the ground: knees deeply bent, body low and compressed, arms forward for balance, both feet on the ground. "),
    ("idle2", "Standing idle, breathing in: the same relaxed standing pose, shoulders and chest slightly raised, scarf ends lifted a little by the wind. "),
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
for key, p in TESTS:
    for seed in (1, 2):
        go(f"{key}_s{seed}", src_img, p, seed)
json.dump({"base": BASE, "gguf": GFILE, "lora": LFILE if LORA else None, "steps": STEPS, "cfg": CFG, "size": S, "keep": KEEP, "tests": TESTS, "input": "sprites/nogun_s1.png"}, open("out/settings.json", "w"), indent=1, ensure_ascii=False)
log("done")
