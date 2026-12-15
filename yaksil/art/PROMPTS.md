# 스노워(Snower) 도트 그림 프롬프트 모음

> 옛 이름 「약실 어둠길」. 프롬프트 원문에는 게임 이름을 넣지 않는다.

빙하기 도트판(640×360 화면, 캐릭터 48×48로 뽑아 게임에서는 32×32로 줄여 씀 — 2026-12-08, `hero/down32.py`)용입니다. 그림은 **Retro Diffusion**에서 뽑고, 모든 그림에 공통 팔레트 `ice_palette.png`(16색)를 넣습니다.
뽑은 뒤에는 맨 아래 「뽑은 기록」에 모델·스타일·크기·시드를 적습니다(CLAUDE.md 이미지 규칙).

## 지킬 것
- 팔레트: `ice_palette.png`를 팔레트 입력란에 넣는다(배경 겹은 예외: 차가운 색만 든 `pal_bg_*.png`를 넣는다, 6-0 참고). 색은 아래 16색뿐이다(2026-12-08 주인공 파카 2색·스카프 빨강 2색 추가).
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

## 6. 배경 겹 (2026-12-09 다시 씀: 미래도시 + 빙하기)

지금 게임의 겹 배경(`dark.html`의 `buildBgLayers`, 코드로 그린 임시 그림)을 Retro Diffusion 그림으로 바꾸기 위한 프롬프트다. 겹 나누기·움직이는 비율·세로 자리는 지금 코드와 같게 두고 그림만 바꾼다.
(이전 6번 프롬프트는 git 기록에 있다. 「얼어붙은 역」 중간 겹에 있던 `dim warm hanging lamps`는 뺐다. 배경에 따뜻한 불빛이 있으면 쉼터 등불로 잘못 볼 수 있기 때문이다.)

### 6-0. 먼저 알아 둘 것

**세계관 한 줄.** 자기 부상 기술이 정점이던 미래 도시가 갑자기 빙하기에 묻혔다. 사람은 없고, 탑은 빙하에 반쯤 잠겼으며, 아직 꺼지지 않은 차가운 하늘색 표시등과 창 몇 개만 남았다. "폐허"보다는 **"얼어서 멈춘 깨끗한 미래"** 쪽이다. 무너진 콘크리트, 녹, 덩굴, 낙서는 넣지 않는다.

**도구 설정 (RD Plus 기준, 2026-12-09에 API 문서로 확인).**
- 크기는 한 변이 64~384px다. 게임 화면이 640×360이라 한 장으로는 화면을 다 덮지 못한다. 그래서 다음 두 가지로 나눈다.
  - **이어지는 겹** (하늘 쪽, 산, 빙하, 동굴 벽, 역 뒷벽): `tile_x` 켜기, 너비 384. 게임에서 가로로 반복한다. 먼 겹은 느리게 움직여 반복이 눈에 잘 띄지 않는다.
  - **따로 놓는 물체** (탑 무리, 거대 구조물, 열차, 기둥): 마젠타 바탕으로 따로 뽑고, 게임이 간격을 섞어 늘어놓는다. 그래서 **물체가 그림의 왼쪽·오른쪽 끝에 닿지 않게** 한다. 그래야 어느 그림끼리 붙여도 이음매가 생기지 않는다.
- `input_palette`에는 `ice_palette.png`(16색) 대신 배경 전용 팔레트를 넣는다. 16색을 넣으면 따뜻한 색이 섞이고, 마젠타가 팔레트에 없어서 마젠타 바탕이 다른 색으로 바뀐다.

  | 파일 | 색 | 쓰는 곳 |
  |---|---|---|
  | `pal_bg_far.png` | 0~4 (가장 어두운 남색 ~ 중간 파랑) | 이어지는 먼 겹 |
  | `pal_bg_far_key.png` | 0~4 + 마젠타 `#ff00ff` | 따로 놓는 먼 물체 |
  | `pal_bg_near.png` | 0~6 (밝은 하늘색까지) | 이어지는 가까운 겹, 실내 뒷벽 |
  | `pal_bg_near_key.png` | 0~6 + 마젠타 | 따로 놓는 가까운 물체 |

  마젠타는 뽑은 뒤 투명으로 바꾼다. RD의 배경 지우기(`remove_bg`)도 있지만 풍경에서는 잘 지워지는지 확인하지 못했다. 그래서 마젠타 방식을 기본으로 한다.
- 스타일은 `low_res`(「저해상도 도트 소품·배경」)를 기본으로 하고 `default`와 비교한다. `environment`는 모델 설명상 「한 점 원근 장면」이라 옆에서 본 평평한 겹과 맞지 않아 쓰지 않는다(2026-12-09 Replicate 모델 설명에서 확인).
- 「프롬프트 자동 확장」(`bypass_prompt_expansion`)은 켜서 끈다. 확장이 켜져 있으면 적지 않은 말(따뜻한 불빛, 원근 등)이 붙을 수 있다.
- 생성은 `bg/rd_gen.py`로 한다. 프롬프트·크기·팔레트·시드가 이 파일에 있고, 결과와 설정은 묶음 폴더의 `log.json`에 남는다. **한 구역 안의 겹은 모두 같은 스타일로** 뽑는다(섞으면 겹마다 화풍이 달라 보인다).
- 한 번에 4장(batch 4)을 뽑아 `sheet.png`에 나란히 놓고 고른다. 시드는 구역마다 정해 두고 겹마다 1씩 올린다: 바깥 1100~, 동굴 1200~, 역 1300~. 고른 시드는 맨 아래 「뽑은 기록」에 적는다.
- 크기 감각: 주인공이 32px이다. 먼 겹의 창은 2px 점, 가까운 겹의 기둥 폭은 10~20px 정도가 맞다. 프롬프트에 크기를 숫자로 쓰면 무시되기 쉬우므로 "tiny windows", "thin" 같은 말로 쓴다.

**밝기 규칙 (게임이 16색 → 밝기 단계로 바꿔 그리므로 색보다 밝기가 중요).**
- 땅(지형 무늬)은 2~5단계로 가장 밝다. 배경이 땅보다 밝으면 어디가 발판인지 헷갈린다. 그래서 **배경 겹은 땅보다 어둡게** 둔다.
- 먼 겹은 안개 낀 듯 2~4단계, 대비가 낮고 덩어리가 크다. 가까운 겹은 1~2단계의 어두운 실루엣에 윗면 눈만 3~4단계다. 겹이 가까울수록 어둡고 또렷하다.
- 5~6단계(밝은 하늘색)는 **점처럼 작게만**: 켜진 창, 표시등, 산꼭대기 눈의 밝은 쪽, 오로라 끝. 넓은 면을 칠하지 않는다.
- 겹 사이에 밝기 차이가 있어야 원근이 읽힌다. 같은 밝기의 겹이 겹치면 한 덩어리로 보인다.

**배경 전용 화풍 문장** (모든 배경 프롬프트 끝에 붙인다. 위 「공통 화풍 문장」은 붙이지 않는다):
```
one single layer of a side-scrolling game background, only the subject described, nothing else in the image,
crisp pixel art, no anti-aliasing, flat orthographic side view,
cold palette of deep navy, near-black and glacier cyan, no warm colors, big simple shapes, strong silhouettes, low contrast,
frozen ice age, no people, no lamps, no text
```
하늘이 보이는 이어지는 겹(산·빙하·띠)에는 물체 설명 뒤에 이것도 붙인다(하늘을 지우기 쉽게, 별은 게임이 그린다):
```
plain empty flat black sky above, no stars, no moon
```
- 고친 내력 (2026-12-09)
  - 1차: 공통 화풍 문장 + 배경용 문장을 둘 다 붙였다. 공통 문장의 `warm amber only for lamps`가 `no warm colors`와 부딪히고 길이도 800자가 넘어 한 문장으로 합쳤다.
  - 2차: 합친 문장에 `parallax background layer`와 `buried futuristic maglev city`가 있었더니, 산 그림 4장 모두 아래에 도시·어두운 띠를 덧그렸다(겹 여러 장을 한 장면으로 그림). 도시 말을 빼고 `one single layer ... nothing else in the image`로 바꿨다. 도시는 도시 항목 프롬프트에만 쓴다.
- `flat orthographic side view`: 원근으로 기울어진 건물을 막는다. 겹 배경은 정면 옆모습이어야 가로로 밀어도 어색하지 않다.
- `no lamps, no warm colors`: 배경의 따뜻한 빛은 게임에서 쉼터 등불과 헷갈린다.
- `no text`: 간판 글자가 생기면 의미 없는 글자처럼 보인다. 안내판은 빈 사각형·막대 모양으로만 둔다.

마젠타 바탕으로 뽑는 물체에는 이것을 물체 설명 뒤, 화풍 문장 앞에 넣는다:
```
single isolated object centered, solid flat magenta #ff00ff background, empty margin on the left and right edges,
nothing touches the left or right border, flat bottom edge
```
(위쪽은 잘려도 된다. 궤도 엘리베이터처럼 화면 위로 뚫고 올라가는 물체가 있다.)

**붙여 넣기용 완성 프롬프트**는 `bg/out_prompts.md`에 있다(`bg/rd_gen.py --md out`으로 만듦). 아래 6-A~C의 프롬프트는 물체 설명 부분이다.

---

### 6-A. 바깥 설원 (구역 1)

화면에서의 배치(뒤 → 앞). 비율은 카메라가 1 움직일 때 겹이 움직이는 양이다(땅 = 1).

| 순서 | 겹 | 비율 | 방식 | 크기 | 팔레트 | 시드 |
|---|---|---|---|---|---|---|
| 0 | 하늘 그라데이션·별·해 | 0~0.008 | **코드 그대로** | | | |
| 1 | 오로라 | 0.01 | 이어짐 | 384×128 | far | 1100 |
| 2 | 구름 | 0.05 | 코드 그대로 (흘러가야 해서) | | | |
| 3 | 먼 설산 | 0.1 | 이어짐 | 384×170 | far | 1101 |
| 4 | 거대 구조물 | 0.14 | 따로 3종 | 아래 표 | far_key | 1102~1104 |
| 5 | 빙하 앞면 | 0.2 | 이어짐 | 384×120 | far | 1105 |
| 6 | 미래 도시 탑 무리 | 0.3 | 따로 4종 | 256×256 | near_key | 1106~1109 |
| 6b | 탑 밑을 묻는 빙하 띠 | 0.3 | 이어짐 | 384×64 | near | 1110 |
| 7 | 자기 부상 선로 | 0.45 | 이어짐 | 384×128 | near_key | 1111 |
| 7b | 멈춘 열차, 끊어진 선로 끝 | 0.45 | 따로 2종 | 192×64, 128×128 | near_key | 1112~1113 |
| 8 | 눈보라(땅 앞) | 1.15~1.65 | 코드 그대로 | | | |

하늘·구름·눈보라·표시등 깜빡임은 코드로 둔다. 그라데이션과 움직임이 필요하고, 그림으로 바꿔도 좋아질 것이 없기 때문이다.

#### 1. 오로라 (384×128, tile_x, far)
```
faint aurora borealis curtains hanging high in a night sky, thin vertical light streaks,
soft folds drifting sideways, only the lower edge slightly brighter, mostly empty dark navy sky,
very sparse, dithered, seamless horizontally
```
- 하늘 위쪽 1/3에 걸린다. 화면을 밝히면 안 되므로 `very sparse`·`mostly empty`로 비워 둔다.
- 나쁜 결과: 초록·보라 오로라(팔레트가 막아 주지만 덩어리가 커짐), 화면 전체를 덮는 빛 → 다시 뽑는다.

#### 3. 먼 설산 (384×170, tile_x, far)
```
distant glacier mountain range silhouette, a few tall sharp peaks and broad shoulders,
snow caps only on the upper slopes, lit side slightly brighter than the shadow side,
hazy and pale against the night, bottom third is a flat solid mass, seamless horizontally
```
- 아래 1/3은 같은 색 덩어리로 둔다. 게임이 그림 밑을 같은 색(2번 색)으로 채워서, 카메라가 내려가도 빈틈이 생기지 않는다.
- 봉우리는 그림 하나에 3~5개. 너무 많으면 톱니처럼 보인다(코드판에서 겪은 문제).

#### 4. 거대 구조물 (far_key, 따로)
화면 뒤쪽에 1~2개만 보이는 이정표다. 도시보다 훨씬 크고 흐릿하다.

| 이름 | 크기 | 프롬프트 |
|---|---|---|
| 궤도 엘리베이터 | 96×384 | 아래 4-a |
| 묻힌 돔 | 256×160 | 아래 4-b |
| 고리 탑 | 128×256 | 아래 4-c |

4-a 궤도 엘리베이터
```
a colossal space elevator tether rising straight up out of frame, very thin at the top,
a few horizontal maintenance rings along its length, wider anchor base at the bottom buried in snow,
distant hazy silhouette, minimal detail
```
4-b 빙하에 묻힌 돔
```
a gigantic futuristic glass dome arcology half buried in a glacier, only the upper curve visible,
thin ribbed frame lines on the dome, a smooth wave of glacier ice covering its lower half,
distant hazy silhouette
```
4-c 고리 탑
```
a tall slender futuristic tower with two flat horizontal rings near the top, like a frozen broadcast tower,
needle antenna at the tip, snow on the rings, distant hazy silhouette
```
- `distant hazy silhouette`: 디테일을 줄이고 산과 같은 밝기대(2~3)로 만든다. 창이나 불빛은 넣지 않는다. 표시등은 게임이 꼭대기에 깜빡이는 점으로 따로 그린다.

#### 5. 빙하 앞면 (384×120, tile_x, far)
```
front wall of an enormous glacier seen from the side, a long low ice shelf with a jagged broken top edge,
vertical crevasse lines and layered bands of old ice, a few large ice chunks fallen in front,
bottom half is a flat solid ice mass, seamless horizontally
```
- 산(0.1)과 도시(0.3) 사이를 메우는 겹이다. 윗면만 밝고(3~4) 몸통은 2단계로 단순하게 둔다.

#### 6. 미래 도시 탑 무리 (256×256, near_key, 따로 4종)
4장 모두 같은 앞 문장에 탑 구성만 바꾼다. 탑 아래 1/5은 6b 빙하 띠가 덮으므로 아랫부분은 대충 잘려도 된다.

앞 문장:
```
a cluster of sleek futuristic skyscrapers frozen in an ice age, dark smooth silhouettes,
snow piled on every ledge and roof, rows of icicles hanging under ledges,
a handful of tiny windows still glowing pale cyan, most windows dark,
```
이어 붙일 구성 (4종):
| 시드 | 구성 |
|---|---|
| 1106 | `one tall needle spire tapering to a thin antenna, two shorter flat-roof towers beside it` |
| 1107 | `a tower on a thin stem holding two wide flat discs, snow on the discs, icicles under them` |
| 1108 | `rounded capsule-shaped towers with domed tops, connected by a thin skybridge` |
| 1109 | `a wide stepped tower block with terraces, a broken skybridge hanging off one side` |

- 같은 구역 그림이 다 비슷하면 반복이 보이므로, 4종은 **윤곽(지붕선)부터 다르게** 한다.
- 몸통은 1단계(거의 검은 남색), 왼쪽 가장자리와 눈은 2~4단계, 켜진 창은 5단계 점 몇 개뿐이다.
- 나쁜 결과: 원근으로 아래가 넓어지는 건물, 불 켜진 창이 반 넘게 차는 그림(살아 있는 도시처럼 보임), 무너진 콘크리트·철근 → 뺀다.

#### 6b. 탑 밑을 묻는 빙하 띠 (384×64, tile_x, near)
```
a low continuous band of glacier ice and packed snow, rough rolling top edge with small ice ridges,
a few dark tips of buried structures poking through, solid mass below, seamless horizontally
```
- 탑 무리 그림 아래에 겹쳐 그려, 도시가 빙하에 잠긴 것처럼 보이게 한다. 탑 무리를 따로 뽑아도 이음매가 이 띠에 가려진다.

#### 7. 자기 부상 선로 (384×128, tile_x, near_key)
```
an elevated maglev train track: a single smooth rounded concrete beam running straight across the whole image,
supported by one Y-shaped pylon, thick snow on top of the beam, long icicles hanging under it,
a faint pale cyan guide strip along the side of the beam, beam at one third from the top,
seamless horizontally
```
- 이어지는 그림인데 바탕이 비어야 하므로 near_key 팔레트로 뽑아 마젠타를 지운다. 이어짐(`tile_x`)이 마젠타 바탕에서도 맞는지 처음 4장에서 확인한다.
- 선로 보의 높이가 그림 위 1/3이어야 게임에서 주인공 허리 높이에 겹치는 일이 줄어든다(지금 코드판에서 발판처럼 보일 수 있는 자리).
- 가장 가까운 배경 겹이므로 가장 어둡게(0~1단계). 윗면 눈만 4단계.

#### 7b. 열차와 끊어진 선로 (near_key, 따로)
열차 (192×64):
```
a sleek two-car maglev train stopped and frozen, streamlined nose, dark windows,
snow drifts piled on the roof, icicles along the bottom edge, side view
```
끊어진 선로 끝 (128×128):
```
the broken end of an elevated maglev beam sagging downward, snapped and hanging at an angle,
exposed cables dangling, icicles, snow on top, side view
```
- 열차는 7번 선로 보 위에 얹는다. 보와 높이가 맞게 열차 바닥을 그림 아래 끝에 붙인다(`flat bottom edge`).

---

### 6-B. 얼음 동굴 (구역 2, 어둠 구역)

동굴은 어둠 구역이라 등불·조명탄 빛 안에서만 배경이 보인다. 그래서 **밝은 부분을 늘리기보다 빛이 닿았을 때 읽히는 큰 모양**이 중요하다. 세로로도 반복되므로(`tileY`) 위아래도 이어져야 한다.

| 겹 | 비율 | 방식 | 크기 | 팔레트 | 시드 |
|---|---|---|---|---|---|
| 깊은 벽 (묻힌 기계 포함) | 0.1 | 가로·세로 이어짐 | 384×384 | far | 1200 |
| 바위 벽·고드름 (천장과 바닥) | 0.25 | 가로 이어짐 | 384×360 | far_key | 1201 |
| 얼음 기둥 | 0.5 | 따로 3종 | 64×360 | near_key | 1202~1204 |
| 앞 종유석 (땅 앞) | 1.3 | 가로 이어짐 | 384×80 | near_key | 1205 |

깊은 벽 (384×384, tile_x + tile_y, far)
```
the deep back wall of a glacier ice cavern, translucent layered blue ice with soft vertical striations,
frozen inside the ice: buried pipes, a dead hovering drone, a steel girder, all dim and blurred by the ice,
very low contrast, seamless horizontally and vertically
```
- `frozen inside the ice`: 기계가 얼음 속에 갇혀 흐릿하게 보이는 것이 미래 도시와 이어 주는 장치다. 기계가 앞으로 튀어나오면 지형처럼 보인다.

바위 벽·고드름 (384×360, tile_x, far_key)
```
ice cave ceiling and floor edges framing the image: jagged ice ceiling with long icicles hanging from the top,
uneven ice rubble rising from the bottom, the whole middle area empty magenta, seamless horizontally
```
- 가운데를 비워야 깊은 벽이 보인다.

얼음 기둥 (64×360, near_key, 따로 3종)
```
a single thick column of glacier ice connecting floor and ceiling, narrower in the middle,
cracked surface, a faint cyan glow line inside one crack, dark and solid
```
- 3종은 굵기와 가운데 잘록한 높이만 다르게 둔다.

앞 종유석 (384×80, tile_x, near_key)
```
a row of large dark icicles and stalactites hanging from the top edge, different lengths,
near-black silhouettes, the lower part of the image empty magenta, seamless horizontally
```
- 땅 앞에 그리는 겹이다. 화면 **위쪽 가장자리에만** 둔다. 땅 위에 어두운 덩어리가 겹치면 구멍처럼 보인다(실수 기록).

---

### 6-C. 얼어붙은 자기 부상 역 (구역 3, 경비 구역)

| 겹 | 비율 | 방식 | 크기 | 팔레트 | 시드 |
|---|---|---|---|---|---|
| 뒷벽·아치 창 | 0.2 | 가로·세로 이어짐 | 384×384 | near | 1300 |
| 천장 철골 | 0.45 | 가로 이어짐 | 384×96 | near_key | 1301 |
| 기둥 | 0.6 | 따로 2종 | 64×360 | near_key | 1302~1303 |
| 앞 철골 (땅 앞) | 1.4 | 따로 1종 | 64×360 | near_key | 1304 |

뒷벽 (384×384, tile_x + tile_y, near)
```
interior back wall of an abandoned futuristic maglev station hall, tall arched windows with frosted glass
showing only darkness outside, smooth curved wall panels, an unlit holographic sign frame as an empty
rectangle with no letters, frost creeping up from the bottom of the wall, dim cold light,
seamless horizontally and vertically
```
- `showing only darkness outside`: 창밖에 풍경을 그리면 겹이 하나 더 생긴 것처럼 보이고 밝아진다.
- 꺼진 홀로그램 안내판은 빈 테두리만. 글자는 넣지 않는다.

천장 철골 (384×96, tile_x, near_key)
```
a horizontal steel roof truss with diagonal braces running across the image near the top,
frost on the beams, short icicles hanging under it, empty below, seamless horizontally
```

기둥 (64×360, near_key, 따로 2종)
```
a tall sleek station pillar with a flared capital at the top, a thin vertical cyan light strip
that is broken and dark in places, icicles hanging from the capital, frost at the base
```
- 하늘색 조명 띠는 5단계로 끊긴 선 하나만 둔다. 넓게 빛나면 안 된다.

앞 철골 (64×360, near_key)
```
a near-black vertical steel girder with rivets and a hanging chain, very dark silhouette, no highlights
```
- 땅 앞에 지나가는 기둥이다. 가끔만 지나가게 게임이 간격을 넓게 둔다.

---

### 6-D. 뽑은 뒤 할 일
1. 4장씩 `sheet.png`로 나란히 놓고, 같은 구역의 다른 겹과 **한 화면에 겹쳐 보며** 고른다. 화풍이 튀는 장은 뺀다.
2. 마젠타(`#ff00ff`)를 투명으로 바꾼다. 마젠타가 반쯤 섞인 가장자리 점이 남지 않았는지 확대해서 본다.
3. `yaksil/art/bg/{구역}_{겹}.png`로 저장한다 (예: `out_city_a.png`, `cave_back.png`).
4. 게임에 넣고 세 가지를 본다.
   - 땅보다 어두운가.
   - 이어짐 이음매가 보이지 않는가(가로로 끝까지 달려 본다).
   - 초당 프레임이 떨어지지 않는가(실수 기록: 큰 그림은 아틀라스로 묶는다).
5. 아티팩트를 다시 올릴 때 그림 파일도 `files`로 같이 올린다(실수 기록).
6. 아래 「뽑은 기록」에 날짜·겹·모델·스타일·크기·시드·고른 장을 적는다.

---

## 뽑은 기록
| 날짜 | 그림 | 프롬프트 | 모델 · 스타일 | 크기 | 시드 | 고름 | 메모 |
|---|---|---|---|---|---|---|---|
| 2026-12-07 | 주인공 기준 | 1-B | RD Plus · (미기록) | 48×48 | (미기록) | 1장 | 액션에 안 맞아 1-A로 다시 뽑기로 함 |
| 2026-12-07 | 주인공 걷기 | 1-B 그림 | 애니메이션 · (미기록) | 48×48, 8프레임 | (미기록) | 시트 1장 | 프레임 0.15초, RPG식 걷기 |
| 2026-12-07 | 주인공 동작 15장 (시험) | `qwen/qwen_edit.py`의 KEEP+TESTS | Qwen-Image-Edit-2511 Q4_K_S + Lightning 4단계 | 512 → 48×48 | 1, 2, 3 | 고르기 전 | 1-B 기준 그림에서 자세 바꾸기. 결과는 `qwen/README.md` |
| 2026-12-08 | 주인공 동작 프레임 22장 (시험) | `qwen/qwen_frames.py`의 KEEP+TESTS | Qwen-Image-Edit-2511 Q4_K_S + Lightning 4단계 | 512 → 48×48 | 1, 2 | 달리기 대표 1장, 점프 꼭대기, 착지 s1 | 빈손 기준. 달리기 6단계 구분 실패. 결과는 `qwen/README.md` |
| 2026-12-09 | 바깥 먼 설산 | 6-A 3번(1차 화풍 문장) | RD Plus · low_res · 팔레트 pal_bg_far | 384×170, tile X | 1101 | 4장 중 4번째(`bg/out_test1/out_mtn_3.png`) | 아래 도시 띠는 잘라냄(0~120줄), 하늘 지움, 한 단계 어둡게(4→3, 3→2). `bg/prep_layer.py`로 다듬어 `bg/out_mtn.png`. 게임에서 y0 44 |
| 2026-12-15 | 주인공 기준 (PixelLab 시험) | 1-A | PixelLab pixflux · 옆 시점·동쪽·검은 외곽선·중간 음영·중간 디테일 · 팔레트 `ice_palette.png`(color_image) · 배경 없음 | 48×48 | 101, 202, 303 | 고르기 전 | 7장에 체험판 7회 사용. 16색 안에 깔끔하나 몸이 가늘고 길다. 202는 왼쪽을 봄(뒤집어 씀), 303은 긴 코트. `hero/plab_test/` |
| 2026-12-15 | 주인공 기준 (PixelLab 시험) | 1-A + 지금 `f48/idle.png`을 style_image(세기 50) | PixelLab bitforge · 위와 같은 설정 | 48×48 | 101, 202 | 버림 | 덩어리가 뭉개지고 팔이 튀어나옴. 화풍 참고 그림을 넣으면 오히려 나빠짐 |
| 2026-12-15 | 주인공 기준 (PixelLab 시험) | 1-A | PixelLab pixflux · 위와 같은 설정 | 32×32 바로 | 101, 303 | 고르기 전 | 줄이지 않아 선은 안 끊기지만 여전히 가늚. 303은 정면을 봄. 게임 안 비교는 `hero/plab_test/ingame.png`(서 있는 그림만 바꿔 끼움) |
