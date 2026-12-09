# 약실 어둠길 배경 겹 생성 (Retro Diffusion RD Plus, Replicate 경유)
# 프롬프트와 설정은 ../PROMPTS.md 6번과 같게 둔다. 바꾸면 양쪽을 같이 고친다.
# 쓰는 법: python3 rd_gen.py <묶음 이름> [항목 이름 ...]   (예: python3 rd_gen.py out_test1)
import base64, json, os, subprocess, sys, time, urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
ART = os.path.dirname(HERE)
MODEL = "retro-diffusion/rd-plus"

# 배경 전용 화풍 문장. 2026-12-09 2차: "buried futuristic maglev city"와 "parallax background layer"를 넣었더니
# 산 그림 아래에 도시·어두운 띠까지 한 장면으로 그려져, 도시 말은 빼고 "이 한 겹만"을 넣었다.
BGSTYLE = ("one single layer of a side-scrolling game background, only the subject described, nothing else in the image, "
           "crisp pixel art, no anti-aliasing, flat orthographic side view, "
           "cold palette of deep navy, near-black and glacier cyan, no warm colors, big simple shapes, strong silhouettes, low contrast, "
           "frozen ice age, no people, no lamps, no text")
# 하늘이 보이는 이어지는 겹(산·빙하·띠)에 붙인다: 하늘을 지우기 쉽게 비워 둔다(별은 게임이 그린다)
SKY = "plain empty flat black sky above, no stars, no moon"
ISO = ("single isolated object centered, solid flat magenta #ff00ff background, empty margin on the left and right edges, "
       "nothing touches the left or right border, flat bottom edge")

CITY = ("a cluster of sleek futuristic skyscrapers frozen in an ice age, dark smooth silhouettes, "
        "snow piled on every ledge and roof, rows of icicles hanging under ledges, "
        "a handful of tiny windows still glowing pale cyan, most windows dark, ")

# 이름: (프롬프트, 너비, 높이, tile_x, 팔레트, 따로 놓는 물체인가, 시드, 장 수, 스타일)
JOBS = {
 "out_aurora": ("faint aurora borealis curtains hanging high in a night sky, thin vertical light streaks, soft folds drifting sideways, "
                "only the lower edge slightly brighter, on a plain empty flat black sky, no stars, very sparse, dithered, seamless horizontally",
                384, 128, True, "pal_bg_far", False, 1100, 4, "low_res"),
 "out_mtn": ("distant glacier mountain range silhouette, a few tall sharp peaks and broad shoulders, snow caps only on the upper slopes, "
             "lit side slightly brighter than the shadow side, hazy and pale against the night, bottom third is a flat solid mass, seamless horizontally",
             384, 170, True, "pal_bg_far", False, 1101, 4, "low_res"),
 "out_mega_elev": ("a colossal space elevator tether rising straight up out of frame, very thin at the top, a few horizontal maintenance rings along its length, "
                   "wider anchor base at the bottom buried in snow, distant hazy silhouette, minimal detail",
                   96, 384, False, "pal_bg_far_key", True, 1102, 2, "low_res"),
 "out_mega_dome": ("a gigantic futuristic glass dome arcology half buried in a glacier, only the upper curve visible, thin ribbed frame lines on the dome, "
                   "a smooth wave of glacier ice covering its lower half, distant hazy silhouette",
                   256, 160, False, "pal_bg_far_key", True, 1103, 2, "low_res"),
 "out_mega_ring": ("a tall slender futuristic tower with two flat horizontal rings near the top, like a frozen broadcast tower, needle antenna at the tip, "
                   "snow on the rings, distant hazy silhouette",
                   128, 256, False, "pal_bg_far_key", True, 1104, 2, "low_res"),
 "out_glacier": ("front wall of an enormous glacier seen from the side, a long low ice shelf with a jagged broken top edge, vertical crevasse lines "
                 "and layered bands of old ice, a few large ice chunks fallen in front, bottom half is a flat solid ice mass, seamless horizontally",
                 384, 120, True, "pal_bg_far", False, 1105, 4, "low_res"),
 "out_city_a": (CITY + "one tall needle spire tapering to a thin antenna, two shorter flat-roof towers beside it", 256, 256, False, "pal_bg_near_key", True, 1106, 2, "low_res"),
 "out_city_b": (CITY + "a tower on a thin stem holding two wide flat discs, snow on the discs, icicles under them", 256, 256, False, "pal_bg_near_key", True, 1107, 2, "low_res"),
 "out_city_c": (CITY + "rounded capsule-shaped towers with domed tops, connected by a thin skybridge", 256, 256, False, "pal_bg_near_key", True, 1108, 2, "low_res"),
 "out_city_d": (CITY + "a wide stepped tower block with terraces, a broken skybridge hanging off one side", 256, 256, False, "pal_bg_near_key", True, 1109, 2, "low_res"),
 "out_iceband": ("a low continuous band of glacier ice and packed snow, rough rolling top edge with small ice ridges, a few dark tips of buried structures "
                 "poking through, solid mass below, seamless horizontally",
                 384, 64, True, "pal_bg_near", False, 1110, 4, "low_res"),
 "out_rail": ("an elevated maglev train track: a single smooth rounded concrete beam running straight across the whole image, supported by one Y-shaped pylon, "
              "thick snow on top of the beam, long icicles hanging under it, a faint pale cyan guide strip along the side of the beam, "
              "beam at one third from the top, solid flat magenta #ff00ff background, seamless horizontally",
              384, 128, True, "pal_bg_near_key", False, 1111, 4, "low_res"),
 "out_train": ("a sleek two-car maglev train stopped and frozen, streamlined nose, dark windows, snow drifts piled on the roof, icicles along the bottom edge, side view",
               192, 64, False, "pal_bg_near_key", True, 1112, 2, "low_res"),
 "out_railend": ("the broken end of an elevated maglev beam sagging downward, snapped and hanging at an angle, exposed cables dangling, icicles, snow on top, side view",
                 128, 128, False, "pal_bg_near_key", True, 1113, 2, "low_res"),
}
# 스타일 비교용: 같은 프롬프트·시드를 default로
JOBS["out_mtn_default"] = JOBS["out_mtn"][:8] + ("default",)
JOBS["out_city_a_default"] = JOBS["out_city_a"][:8] + ("default",)

def data_uri(path):
    return "data:image/png;base64," + base64.b64encode(open(path, "rb").read()).decode()

def post(body):
    r = subprocess.run(["curl", "-sS", "-X", "POST", f"https://api.replicate.com/v1/models/{MODEL}/predictions",
                        "-H", "Content-Type: application/json", "-H", "Prefer: wait=60", "--data-binary", "@-"],
                       input=json.dumps(body).encode(), capture_output=True)
    return json.loads(r.stdout)

def get(url):
    r = subprocess.run(["curl", "-sS", url], capture_output=True); return json.loads(r.stdout)

def run(batch, names):
    out = os.path.join(HERE, batch); os.makedirs(out, exist_ok=True)
    logp = os.path.join(out, "log.json"); log = json.load(open(logp)) if os.path.exists(logp) else {}
    for name in names:
        prompt, w, h, tx, pal, iso, seed, n, style = JOBS[name]
        full = ", ".join([prompt] + ([ISO] if iso else []) + ([SKY] if tx and not pal.endswith("_key") and name != "out_aurora" else []) + [BGSTYLE])
        inp = {"prompt": full, "width": w, "height": h, "tile_x": tx, "style": style, "seed": seed, "num_images": n,
               "input_palette": data_uri(os.path.join(ART, pal + ".png")), "bypass_prompt_expansion": True}
        p = post({"input": inp})
        while p.get("status") in ("starting", "processing"):
            time.sleep(3); p = get(p["urls"]["get"])
        if p.get("status") != "succeeded":
            print(name, "실패", p.get("status"), p.get("error") or p.get("detail")); log[name] = {"error": str(p.get("error") or p.get("detail"))}; continue
        outs = p["output"] if isinstance(p["output"], list) else [p["output"]]
        files = []
        for i, u in enumerate(outs):
            fn = f"{name}_{i}.png"; subprocess.run(["curl", "-sS", "-o", os.path.join(out, fn), u], check=True); files.append(fn)
        rec = {k: v for k, v in inp.items() if k != "input_palette"}; rec.update(palette=pal, model=MODEL, version=p.get("version"), files=files, id=p.get("id"))
        log[name] = rec; print(name, "완료", files)
        json.dump(log, open(logp, "w"), ensure_ascii=False, indent=1)

KO = {"out_aurora": "오로라", "out_mtn": "먼 설산", "out_mega_elev": "거대 구조물: 궤도 엘리베이터", "out_mega_dome": "거대 구조물: 빙하에 묻힌 돔",
      "out_mega_ring": "거대 구조물: 고리 탑", "out_glacier": "빙하 앞면", "out_city_a": "도시 탑 무리 A (뾰족 탑)", "out_city_b": "도시 탑 무리 B (원반 탑)",
      "out_city_c": "도시 탑 무리 C (캡슐 탑)", "out_city_d": "도시 탑 무리 D (계단 탑)", "out_iceband": "탑 밑을 묻는 빙하 띠", "out_rail": "자기 부상 선로",
      "out_train": "멈춘 열차", "out_railend": "끊어진 선로 끝", "out_mtn_default": "(비교) 먼 설산을 default 스타일로", "out_city_a_default": "(비교) 도시 탑 A를 default 스타일로"}

DONE = {"out_mtn": "2026-12-09 뽑음, 3번 고름 → out_mtn.png"}

def write_md(prefix):
    # 사이트에서 복사해 붙여 넣을 프롬프트 모음을 JOBS에서 그대로 만든다(손으로 고치지 않는다).
    L = ["# 바깥 설원 배경 겹: Retro Diffusion 붙여 넣기용", "", "이 파일은 `rd_gen.py --md out`으로 만든다. 프롬프트를 고칠 때는 `rd_gen.py`를 고치고 다시 만든다.", "",
         "## 모든 항목 공통", "- 모델: RD Plus", "- 프롬프트 자동 확장(Prompt expansion)이 있으면 **끈다**", "- 배경 지우기(Remove background)는 **끈다** (마젠타 바탕을 나중에 지운다)",
         "- 받은 파일 이름: `항목이름_0.png`, `항목이름_1.png` … (예: `out_mtn_0.png`)", ""]
    for i, (name, (prompt, w, h, tx, pal, iso, seed, n, style)) in enumerate([(k, v) for k, v in JOBS.items() if k.startswith(prefix)], 1):
        full = ", ".join([prompt] + ([ISO] if iso else []) + ([SKY] if tx and not pal.endswith("_key") and name != "out_aurora" else []) + [BGSTYLE])
        L += [f"## {i}. {KO.get(name, name)} — `{name}`" + (f"  ✅ {DONE[name]}" if name in DONE else ""),
              f"- 스타일 `{style}` · 크기 **{w}×{h}** · 가로 이어짐(Tile X) **{'켬' if tx else '끔'}** · 팔레트 `{pal}.png` · 시드 **{seed}** · {n}장", "", "```", full, "```", ""]
    open(os.path.join(HERE, prefix + "_prompts.md"), "w").write("\n".join(L)); print("썼음", prefix + "_prompts.md")

if __name__ == "__main__":
    if sys.argv[1] == "--md": write_md(sys.argv[2]); sys.exit()
    batch = sys.argv[1]; names = sys.argv[2:] or list(JOBS)
    run(batch, names)
