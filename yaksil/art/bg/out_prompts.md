# 바깥 설원 배경 겹: Retro Diffusion 붙여 넣기용

이 파일은 `rd_gen.py --md out`으로 만든다. 프롬프트를 고칠 때는 `rd_gen.py`를 고치고 다시 만든다.

## 모든 항목 공통
- 모델: RD Plus
- 프롬프트 자동 확장(Prompt expansion)이 있으면 **끈다**
- 배경 지우기(Remove background)는 **끈다** (마젠타 바탕을 나중에 지운다)
- 받은 파일 이름: `항목이름_0.png`, `항목이름_1.png` … (예: `out_mtn_0.png`)

## 1. 오로라 — `out_aurora`
- 스타일 `low_res` · 크기 **384×128** · 가로 이어짐(Tile X) **켬** · 팔레트 `pal_bg_far.png` · 시드 **1100** · 4장

```
faint aurora borealis curtains hanging high in a night sky, thin vertical light streaks, soft folds drifting sideways, only the lower edge slightly brighter, on a plain empty flat black sky, no stars, very sparse, dithered, seamless horizontally, one single layer of a side-scrolling game background, only the subject described, nothing else in the image, crisp pixel art, no anti-aliasing, flat orthographic side view, cold palette of deep navy, near-black and glacier cyan, no warm colors, big simple shapes, strong silhouettes, low contrast, frozen ice age, no people, no lamps, no text
```

## 2. 먼 설산 — `out_mtn`  ✅ 2026-12-09 뽑음, 3번 고름 → out_mtn.png
- 스타일 `low_res` · 크기 **384×170** · 가로 이어짐(Tile X) **켬** · 팔레트 `pal_bg_far.png` · 시드 **1101** · 4장

```
distant glacier mountain range silhouette, a few tall sharp peaks and broad shoulders, snow caps only on the upper slopes, lit side slightly brighter than the shadow side, hazy and pale against the night, bottom third is a flat solid mass, seamless horizontally, plain empty flat black sky above, no stars, no moon, one single layer of a side-scrolling game background, only the subject described, nothing else in the image, crisp pixel art, no anti-aliasing, flat orthographic side view, cold palette of deep navy, near-black and glacier cyan, no warm colors, big simple shapes, strong silhouettes, low contrast, frozen ice age, no people, no lamps, no text
```

## 3. 거대 구조물: 궤도 엘리베이터 — `out_mega_elev`
- 스타일 `low_res` · 크기 **96×384** · 가로 이어짐(Tile X) **끔** · 팔레트 `pal_bg_far_key.png` · 시드 **1102** · 2장

```
a colossal space elevator tether rising straight up out of frame, very thin at the top, a few horizontal maintenance rings along its length, wider anchor base at the bottom buried in snow, distant hazy silhouette, minimal detail, single isolated object centered, solid flat magenta #ff00ff background, empty margin on the left and right edges, nothing touches the left or right border, flat bottom edge, one single layer of a side-scrolling game background, only the subject described, nothing else in the image, crisp pixel art, no anti-aliasing, flat orthographic side view, cold palette of deep navy, near-black and glacier cyan, no warm colors, big simple shapes, strong silhouettes, low contrast, frozen ice age, no people, no lamps, no text
```

## 4. 거대 구조물: 빙하에 묻힌 돔 — `out_mega_dome`
- 스타일 `low_res` · 크기 **256×160** · 가로 이어짐(Tile X) **끔** · 팔레트 `pal_bg_far_key.png` · 시드 **1103** · 2장

```
a gigantic futuristic glass dome arcology half buried in a glacier, only the upper curve visible, thin ribbed frame lines on the dome, a smooth wave of glacier ice covering its lower half, distant hazy silhouette, single isolated object centered, solid flat magenta #ff00ff background, empty margin on the left and right edges, nothing touches the left or right border, flat bottom edge, one single layer of a side-scrolling game background, only the subject described, nothing else in the image, crisp pixel art, no anti-aliasing, flat orthographic side view, cold palette of deep navy, near-black and glacier cyan, no warm colors, big simple shapes, strong silhouettes, low contrast, frozen ice age, no people, no lamps, no text
```

## 5. 거대 구조물: 고리 탑 — `out_mega_ring`
- 스타일 `low_res` · 크기 **128×256** · 가로 이어짐(Tile X) **끔** · 팔레트 `pal_bg_far_key.png` · 시드 **1104** · 2장

```
a tall slender futuristic tower with two flat horizontal rings near the top, like a frozen broadcast tower, needle antenna at the tip, snow on the rings, distant hazy silhouette, single isolated object centered, solid flat magenta #ff00ff background, empty margin on the left and right edges, nothing touches the left or right border, flat bottom edge, one single layer of a side-scrolling game background, only the subject described, nothing else in the image, crisp pixel art, no anti-aliasing, flat orthographic side view, cold palette of deep navy, near-black and glacier cyan, no warm colors, big simple shapes, strong silhouettes, low contrast, frozen ice age, no people, no lamps, no text
```

## 6. 빙하 앞면 — `out_glacier`
- 스타일 `low_res` · 크기 **384×120** · 가로 이어짐(Tile X) **켬** · 팔레트 `pal_bg_far.png` · 시드 **1105** · 4장

```
front wall of an enormous glacier seen from the side, a long low ice shelf with a jagged broken top edge, vertical crevasse lines and layered bands of old ice, a few large ice chunks fallen in front, bottom half is a flat solid ice mass, seamless horizontally, plain empty flat black sky above, no stars, no moon, one single layer of a side-scrolling game background, only the subject described, nothing else in the image, crisp pixel art, no anti-aliasing, flat orthographic side view, cold palette of deep navy, near-black and glacier cyan, no warm colors, big simple shapes, strong silhouettes, low contrast, frozen ice age, no people, no lamps, no text
```

## 7. 도시 탑 무리 A (뾰족 탑) — `out_city_a`
- 스타일 `low_res` · 크기 **256×256** · 가로 이어짐(Tile X) **끔** · 팔레트 `pal_bg_near_key.png` · 시드 **1106** · 2장

```
a cluster of sleek futuristic skyscrapers frozen in an ice age, dark smooth silhouettes, snow piled on every ledge and roof, rows of icicles hanging under ledges, a handful of tiny windows still glowing pale cyan, most windows dark, one tall needle spire tapering to a thin antenna, two shorter flat-roof towers beside it, single isolated object centered, solid flat magenta #ff00ff background, empty margin on the left and right edges, nothing touches the left or right border, flat bottom edge, one single layer of a side-scrolling game background, only the subject described, nothing else in the image, crisp pixel art, no anti-aliasing, flat orthographic side view, cold palette of deep navy, near-black and glacier cyan, no warm colors, big simple shapes, strong silhouettes, low contrast, frozen ice age, no people, no lamps, no text
```

## 8. 도시 탑 무리 B (원반 탑) — `out_city_b`
- 스타일 `low_res` · 크기 **256×256** · 가로 이어짐(Tile X) **끔** · 팔레트 `pal_bg_near_key.png` · 시드 **1107** · 2장

```
a cluster of sleek futuristic skyscrapers frozen in an ice age, dark smooth silhouettes, snow piled on every ledge and roof, rows of icicles hanging under ledges, a handful of tiny windows still glowing pale cyan, most windows dark, a tower on a thin stem holding two wide flat discs, snow on the discs, icicles under them, single isolated object centered, solid flat magenta #ff00ff background, empty margin on the left and right edges, nothing touches the left or right border, flat bottom edge, one single layer of a side-scrolling game background, only the subject described, nothing else in the image, crisp pixel art, no anti-aliasing, flat orthographic side view, cold palette of deep navy, near-black and glacier cyan, no warm colors, big simple shapes, strong silhouettes, low contrast, frozen ice age, no people, no lamps, no text
```

## 9. 도시 탑 무리 C (캡슐 탑) — `out_city_c`
- 스타일 `low_res` · 크기 **256×256** · 가로 이어짐(Tile X) **끔** · 팔레트 `pal_bg_near_key.png` · 시드 **1108** · 2장

```
a cluster of sleek futuristic skyscrapers frozen in an ice age, dark smooth silhouettes, snow piled on every ledge and roof, rows of icicles hanging under ledges, a handful of tiny windows still glowing pale cyan, most windows dark, rounded capsule-shaped towers with domed tops, connected by a thin skybridge, single isolated object centered, solid flat magenta #ff00ff background, empty margin on the left and right edges, nothing touches the left or right border, flat bottom edge, one single layer of a side-scrolling game background, only the subject described, nothing else in the image, crisp pixel art, no anti-aliasing, flat orthographic side view, cold palette of deep navy, near-black and glacier cyan, no warm colors, big simple shapes, strong silhouettes, low contrast, frozen ice age, no people, no lamps, no text
```

## 10. 도시 탑 무리 D (계단 탑) — `out_city_d`
- 스타일 `low_res` · 크기 **256×256** · 가로 이어짐(Tile X) **끔** · 팔레트 `pal_bg_near_key.png` · 시드 **1109** · 2장

```
a cluster of sleek futuristic skyscrapers frozen in an ice age, dark smooth silhouettes, snow piled on every ledge and roof, rows of icicles hanging under ledges, a handful of tiny windows still glowing pale cyan, most windows dark, a wide stepped tower block with terraces, a broken skybridge hanging off one side, single isolated object centered, solid flat magenta #ff00ff background, empty margin on the left and right edges, nothing touches the left or right border, flat bottom edge, one single layer of a side-scrolling game background, only the subject described, nothing else in the image, crisp pixel art, no anti-aliasing, flat orthographic side view, cold palette of deep navy, near-black and glacier cyan, no warm colors, big simple shapes, strong silhouettes, low contrast, frozen ice age, no people, no lamps, no text
```

## 11. 탑 밑을 묻는 빙하 띠 — `out_iceband`
- 스타일 `low_res` · 크기 **384×64** · 가로 이어짐(Tile X) **켬** · 팔레트 `pal_bg_near.png` · 시드 **1110** · 4장

```
a low continuous band of glacier ice and packed snow, rough rolling top edge with small ice ridges, a few dark tips of buried structures poking through, solid mass below, seamless horizontally, plain empty flat black sky above, no stars, no moon, one single layer of a side-scrolling game background, only the subject described, nothing else in the image, crisp pixel art, no anti-aliasing, flat orthographic side view, cold palette of deep navy, near-black and glacier cyan, no warm colors, big simple shapes, strong silhouettes, low contrast, frozen ice age, no people, no lamps, no text
```

## 12. 자기 부상 선로 — `out_rail`
- 스타일 `low_res` · 크기 **384×128** · 가로 이어짐(Tile X) **켬** · 팔레트 `pal_bg_near_key.png` · 시드 **1111** · 4장

```
an elevated maglev train track: a single smooth rounded concrete beam running straight across the whole image, supported by one Y-shaped pylon, thick snow on top of the beam, long icicles hanging under it, a faint pale cyan guide strip along the side of the beam, beam at one third from the top, solid flat magenta #ff00ff background, seamless horizontally, one single layer of a side-scrolling game background, only the subject described, nothing else in the image, crisp pixel art, no anti-aliasing, flat orthographic side view, cold palette of deep navy, near-black and glacier cyan, no warm colors, big simple shapes, strong silhouettes, low contrast, frozen ice age, no people, no lamps, no text
```

## 13. 멈춘 열차 — `out_train`
- 스타일 `low_res` · 크기 **192×64** · 가로 이어짐(Tile X) **끔** · 팔레트 `pal_bg_near_key.png` · 시드 **1112** · 2장

```
a sleek two-car maglev train stopped and frozen, streamlined nose, dark windows, snow drifts piled on the roof, icicles along the bottom edge, side view, single isolated object centered, solid flat magenta #ff00ff background, empty margin on the left and right edges, nothing touches the left or right border, flat bottom edge, one single layer of a side-scrolling game background, only the subject described, nothing else in the image, crisp pixel art, no anti-aliasing, flat orthographic side view, cold palette of deep navy, near-black and glacier cyan, no warm colors, big simple shapes, strong silhouettes, low contrast, frozen ice age, no people, no lamps, no text
```

## 14. 끊어진 선로 끝 — `out_railend`
- 스타일 `low_res` · 크기 **128×128** · 가로 이어짐(Tile X) **끔** · 팔레트 `pal_bg_near_key.png` · 시드 **1113** · 2장

```
the broken end of an elevated maglev beam sagging downward, snapped and hanging at an angle, exposed cables dangling, icicles, snow on top, side view, single isolated object centered, solid flat magenta #ff00ff background, empty margin on the left and right edges, nothing touches the left or right border, flat bottom edge, one single layer of a side-scrolling game background, only the subject described, nothing else in the image, crisp pixel art, no anti-aliasing, flat orthographic side view, cold palette of deep navy, near-black and glacier cyan, no warm colors, big simple shapes, strong silhouettes, low contrast, frozen ice age, no people, no lamps, no text
```

## 15. (비교) 먼 설산을 default 스타일로 — `out_mtn_default`
- 스타일 `default` · 크기 **384×170** · 가로 이어짐(Tile X) **켬** · 팔레트 `pal_bg_far.png` · 시드 **1101** · 4장

```
distant glacier mountain range silhouette, a few tall sharp peaks and broad shoulders, snow caps only on the upper slopes, lit side slightly brighter than the shadow side, hazy and pale against the night, bottom third is a flat solid mass, seamless horizontally, plain empty flat black sky above, no stars, no moon, one single layer of a side-scrolling game background, only the subject described, nothing else in the image, crisp pixel art, no anti-aliasing, flat orthographic side view, cold palette of deep navy, near-black and glacier cyan, no warm colors, big simple shapes, strong silhouettes, low contrast, frozen ice age, no people, no lamps, no text
```

## 16. (비교) 도시 탑 A를 default 스타일로 — `out_city_a_default`
- 스타일 `default` · 크기 **256×256** · 가로 이어짐(Tile X) **끔** · 팔레트 `pal_bg_near_key.png` · 시드 **1106** · 2장

```
a cluster of sleek futuristic skyscrapers frozen in an ice age, dark smooth silhouettes, snow piled on every ledge and roof, rows of icicles hanging under ledges, a handful of tiny windows still glowing pale cyan, most windows dark, one tall needle spire tapering to a thin antenna, two shorter flat-roof towers beside it, single isolated object centered, solid flat magenta #ff00ff background, empty margin on the left and right edges, nothing touches the left or right border, flat bottom edge, one single layer of a side-scrolling game background, only the subject described, nothing else in the image, crisp pixel art, no anti-aliasing, flat orthographic side view, cold palette of deep navy, near-black and glacier cyan, no warm colors, big simple shapes, strong silhouettes, low contrast, frozen ice age, no people, no lamps, no text
```
