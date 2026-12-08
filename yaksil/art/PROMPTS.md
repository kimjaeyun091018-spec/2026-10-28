# 약실 어둠길 도트 그림 프롬프트 모음

빙하기 도트판(640×360 화면, 캐릭터 48×48로 뽑아 게임에서는 32×32로 줄여 씀 — 2026-12-08, `hero/down32.py`)용입니다. 그림은 **Retro Diffusion**에서 뽑고, 모든 그림에 공통 팔레트 `ice_palette.png`(16색)를 넣습니다.
뽑은 뒤에는 맨 아래 「뽑은 기록」에 모델·스타일·크기·시드를 적습니다(CLAUDE.md 이미지 규칙).

## 지킬 것
- 팔레트: `ice_palette.png`를 팔레트 입력란에 넣는다. 색은 아래 16색뿐이다(2026-12-08 주인공 파카 2색·스카프 빨강 2색 추가).
  `#0a0e18 #141c2e #22304a #34486a #4e6c96 #7aa6cc #bfe0f4 #f2f8fc #3a2a24 #8a5a3a #d9a066 #ffd27a #e4d4b7 #a8887a #9e4137 #612025`
  - 차가운 8단계(앞 8색): 배경은 어두운 4단계(0~3), 지형은 2~5단계. 게임이 밝기에 맞춰 이 단계로 바꾸므로 배경·타일은 색보다 **밝기 대비**가 중요하다.
  - 따뜻한 색(호박·파카·빨강)은 주인공, 등불, 표지판 같은 눈에 띄어야 할 것에만 쓴다.
- 캐릭터는 **옆 시점**. 주인공·경비는 오른쪽을 보고, 괴물은 왼쪽을 본다.
- 주인공 동작은 모두 **고른 기준 그림 한 장**을 넣고 뽑는다(옷·얼굴이 바뀌지 않게).
- 주인공은 **빈손**으로 뽑는다. 총과 팔은 게임에서 따로 그려 마우스 쪽으로 돌린다.
- 시트는 GIF가 아니라 **PNG 스프라이트 시트**로 받는다.
- 다른 게임 화면(이나리 등)을 참고 그림으로 넣거나 프롬프트에 게임 이름을 쓰지 않는다. 원하는 느낌은 말로 적는다.

## 공통 화풍 문장
캐릭터를 뺀 그림(배경·타일·효과)에는 프롬프트 끝에 붙인다. 캐릭터는 짧게 쓰는 편이 잘 나와서 붙이지 않아도 된다.
```
side-view 2D action platformer pixel art, crisp pixel grid, no anti-aliasing, limited palette,
one dominant cold hue per scene: deep navy and near-black with glacier cyan light,
warm amber only for lamps and the hero's coat, big simple shapes, strong silhouettes,
moody frozen ice age world where a futuristic maglev civilization was buried in snow, no text
```

---

## 1. 주인공 기준 그림
설정: RD Plus · 스타일 `low_res`(또는 `classic`) · 48×48 · 배경 지우기 켬 · 팔레트 넣기 · 4장

### 1-A. 액션용 (추천, 다음에 뽑을 것)
```
a small agile wanderer, short waist-length hooded parka in pale sand color with a rust-red stripe,
fur-trimmed hood, snow goggles on the forehead, long red scarf, slim dark trousers, sturdy boots,
empty hands, no weapon, side view facing right, slightly crouched athletic stance, leaning forward,
full body, legs clearly visible
```

### 1-B. 첫 시도 (2026-12-07에 뽑음, 참고용)
결과: 긴 A자 파카에 총을 가슴 앞에 든 모습. 깔끔하지만 RPG에 가깝고, 다리가 안 보이며 총 자세가 고정돼 액션에 안 맞음.
```
a small lone wanderer, hooded fur-trimmed parka in pale sand color with a rust-red stripe, snow goggles on the hood,
short scarf, dark trousers, boots, holding a short double-barrel shotgun, side view facing right, standing, full body,
frozen ice age world
```

## 2. 주인공 동작
설정: 애니메이션 기능에 1-A에서 고른 그림을 넣는다. 48×48, PNG 시트.

| 순서 | 동작 | 프리셋 | 프롬프트에 더할 말 |
|---|---|---|---|
| 1 | 달리기 | Walking | `running fast, leaning forward, long strides, scarf trailing behind` |
| 2 | 서 있기 | Idle | `breathing, scarf moving slightly in the wind` |
| 3 | 점프 | Jump | `jumping, knees tucked, scarf flowing up` |
| 4 | 착지·웅크리기 | Idle 또는 Attack | `crouching low, knees bent, landing from a jump` |

- 애니메이션 기능이 걷기뿐이면 `walking_and_idle`(48×48, 4방향)을 쓰고, **오른쪽을 보는 줄**만 쓴다.
- 천장 걷기는 달리기를 위아래로 뒤집어 쓰므로 뽑지 않는다.
- 사격 반동은 팔·총을 따로 그리므로 뽑지 않는다(몸이 튕기는 건 게임에서 처리).

### (선택) 참고 그림을 따르는 범용 모델로 프레임을 만들 때
Nano Banana Pro, GPT 이미지 같은 모델에 기준 그림을 넣고:
```
Using the attached character exactly (same colors, same proportions, same pixel size),
make a horizontal sprite sheet of a 6-frame RUN cycle, side view facing right,
each frame on a 48x48 cell, evenly spaced, flat magenta #ff00ff background,
scarf and parka hem trail behind and bounce with each step, no new colors, crisp pixels, no blur
```
`6-frame RUN cycle` 자리를 `4-frame IDLE breathing`, `2-frame JUMP rising + 2-frame FALLING`, `2-frame LANDING squash`, `2-frame CROUCH`로 바꿔 쓴다.

## 3. 적
설정: 1번과 같음(RD Plus · `low_res` · 48×48 · 배경 지우기 · 팔레트).

경비:
```
a station guard in a long padded steel-gray winter coat and fur hat, holding a rifle with a flashlight,
side view facing right, standing, full body
```
얼음 동굴 괴물:
```
a blind pale ice cave creature crawling on all fours, long thin spider-like limbs,
smooth eyeless frost-covered head, hunched low body, side view facing left
```
동작은 같은 방식으로 기준 그림을 넣어 걷기(경비 순찰, 괴물 기어가기)만 뽑는다.

## 4. 효과
설정: 애니메이션 `vfx` · 32~48px · PNG 시트.

| 효과 | 프롬프트 |
|---|---|
| 총구 불꽃 | `shotgun muzzle flash burst, bright amber and white` |
| 연막 | `grey smoke puff expanding and fading` |
| 착지 눈보라 | `small burst of snow powder kicked up from the ground` |
| 조명탄 | `orange flare sparks crackling` |
| 중력 장치(슈퍼 점프) | `purple ring shockwave with sparks` |

## 5. 지형 타일
설정: RD Plus `low_res` 또는 RD Tile · 가로·세로 이어짐 켬 · 팔레트 넣기. 공통 화풍 문장을 붙인다.

| 구역 | 프롬프트 |
|---|---|
| 바깥 설원 | `packed snow and blue glacier ice ground, snow-capped top edge, embedded dark rocks` |
| 얼음 동굴 | `dark blue cracked glacier ice, faint cyan glow in the cracks` |
| 얼어붙은 역 | `frosted dark steel wall panels with rivets, thin ice on the edges` |
| 얇은 발판 | `thin frozen steel catwalk platform, side view` |
| 가시 | `row of sharp ice spikes pointing up, side view` |

## 6. 배경 겹
설정: RD Plus `low_res` 또는 `environment` · 384×270 · 가로 이어짐(tile X) 켬 · 팔레트 넣기. 공통 화풍 문장을 붙인다.
겹마다 따로 뽑는다. 먼 겹일수록 색을 적게, 가까운 겹일수록 어둡게. 먼 겹이 아닌 것은 마젠타 바탕으로 받아 잘라낸다.

### 바깥 설원
```
FAR layer: pale low sun behind glacier mountains and a faint aurora in a dark blue sky, very few colors, large flat shapes, seamless horizontally
```
```
MID layer: half-buried ruins of sleek towers and a broken elevated maglev rail line under snow, isolated on flat magenta background
```
```
NEAR layer: snow drifts, frozen maglev pylons, faint cyan glowing rail strips, isolated on flat magenta background
```
```
FOREGROUND: near-black silhouettes of broken pylons and hanging cables, isolated on flat magenta background
```

### 얼음 동굴
```
FAR layer: deep glacier ice cavern, translucent blue ice walls, faint cyan glow far away, very few colors, seamless horizontally
```
```
MID layer: hanging icicles and frozen remains of buried machinery, isolated on flat magenta background
```
```
FOREGROUND: near-black silhouettes of large icicles and ice pillars, isolated on flat magenta background
```

### 얼어붙은 자기 부상 역 (경비 구역)
```
FAR layer: abandoned frozen maglev station hall, frosted steel walls, dim and cold, very few colors, seamless horizontally
```
```
MID layer: frosted steel pillars and beams, dim warm hanging lamps, frozen cargo crates, isolated on flat magenta background
```
```
FOREGROUND: near-black silhouettes of steel girders and hanging chains, isolated on flat magenta background
```

---

## 뽑은 기록
| 날짜 | 그림 | 프롬프트 | 모델 · 스타일 | 크기 | 시드 | 고름 | 메모 |
|---|---|---|---|---|---|---|---|
| 2026-12-07 | 주인공 기준 | 1-B | RD Plus · (미기록) | 48×48 | (미기록) | 1장 | 액션에 안 맞아 1-A로 다시 뽑기로 함 |
| 2026-12-07 | 주인공 걷기 | 1-B 그림 | 애니메이션 · (미기록) | 48×48, 8프레임 | (미기록) | 시트 1장 | 프레임 0.15초, RPG식 걷기 |
| 2026-12-07 | 주인공 동작 15장 (시험) | `qwen/qwen_edit.py`의 KEEP+TESTS | Qwen-Image-Edit-2511 Q4_K_S + Lightning 4단계 | 512 → 48×48 | 1, 2, 3 | 고르기 전 | 1-B 기준 그림에서 자세 바꾸기. 결과는 `qwen/README.md` |
| 2026-12-08 | 주인공 동작 프레임 22장 (시험) | `qwen/qwen_frames.py`의 KEEP+TESTS | Qwen-Image-Edit-2511 Q4_K_S + Lightning 4단계 | 512 → 48×48 | 1, 2 | 달리기 대표 1장, 점프 꼭대기, 착지 s1 | 빈손 기준. 달리기 6단계 구분 실패. 결과는 `qwen/README.md` |
