**[한국어](#ko) · [English](#en) · [中文](#zh) · [日本語](#ja) · [Oʻzbekcha](#uz) · [Русский](#ru) · [Tiếng Việt](#vi)**

---

<a id="ko"></a>

# creature_math_09_octopus · 문어 수학 연구실

> 숫자와 한글 자모로 만든 문어가 여덟 팔을 말았다 펴고, 먹이를 향해 한 팔을 뻗고, 팔끼리 의논해 박자를 맞춰 걷습니다. 코드 한 줄마다 어떤 수학(곡률과 분산 제어)이 들어 있는지 값을 직접 바꿔 보며 확인하는 연구실 콘텐츠입니다.

글 · 안상선 ((주)M-Robo 대표) · Ahn Sangsun

생물 수학 시리즈 9편 · 1편 [해파리](https://github.com/adminmrobo/creature_math_01_jellyfish) · 2편 [슬라임](https://github.com/adminmrobo/creature_math_02_slime) · 3편 [아메바](https://github.com/adminmrobo/creature_math_03_amoeba) · 4편 [바이러스](https://github.com/adminmrobo/creature_math_04_virus)

![연구실 식구 표지](img/cover_octopus.webp)

![3D 놀이터 미리 보기](img/preview_one.webp)

## 언어

이 시리즈는 한국어 원본과 외국어판 6개로 볼 수 있다.

- 고르는 방법: 화면 최상단 메뉴의 🌐 언어 선택 상자나 오른쪽 아래 🌐 배너에서 고른다. 고른 언어는 브라우저에 기억된다.
- 자동 전환: 한국어 페이지에 처음 들어오면, 브라우저 언어가 지원 언어일 때 그 언어판으로 옮겨 간다. 번역판 주소로 들어오면 그대로 연다.
- 주소 끝에 `?lang=en`처럼 붙이면 그 언어로 바로 연다.
- 언어판 파일은 `이름.언어코드.html` 꼴이다.

<!-- i18n:langtable -->
| 언어 | 파일 이름 | 바로 보기 |
|---|---|---|
| 한국어 | `index.html` | [바로 보기](https://adminmrobo.github.io/creature_math_09_octopus/index.html) |
| English | `index.en.html` | [바로 보기](https://adminmrobo.github.io/creature_math_09_octopus/index.en.html) |
| 中文 | `index.zh.html` | [바로 보기](https://adminmrobo.github.io/creature_math_09_octopus/index.zh.html) |
| 日本語 | `index.ja.html` | [바로 보기](https://adminmrobo.github.io/creature_math_09_octopus/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [바로 보기](https://adminmrobo.github.io/creature_math_09_octopus/index.uz.html) |
| Русский | `index.ru.html` | [바로 보기](https://adminmrobo.github.io/creature_math_09_octopus/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [바로 보기](https://adminmrobo.github.io/creature_math_09_octopus/index.vi.html) |
<!-- /i18n:langtable -->

## 들어 있는 것

| 파일 | 하는 일 |
|---|---|
| `index.html` | 첫 화면 — 표지, 3줄 소개, 그림 카드 목차, 영상 모음, 참고 학습 링크, 지식 색인 |
| `playground.html` | 3D 놀이터 — 마우스로 돌려 보고, 마디 수·곡률·굵기 줄이기·네제곱/제곱·겨누기·팔끼리 의논·박자 늦춤 값을 바꿔 보기. 1·3마리, 미는 힘 합 그래프 |
| `js/octopus-core.js` | 문어 엔진 — 계산만 담당 (그리기와 분리되어 해설 페이지·영상이 같은 식을 씀) |
| `js/octopus-render.js` | Three.js로 점마다 글자를 찍고, 테두리 빛과 빛 번짐을 입힘 |
| `js/vendor/three/` | Three.js r187 (MIT) — 인터넷 연결 없이도 열리도록 함께 넣음 |

몸은 숫자 0~9와 자음·모음, 빨판은 'ㅇ'으로 되어 있습니다. 가까이 가 보면 보입니다.

![가까이 보기](img/preview_zoom.webp)

## 문어 속 수학 (해설 페이지의 7개 장)

| 장 | 엔진 속 이름 | 하는 일 | 수학 |
|---|---|---|---|
| 1 | `chain` | 마디마다 각도를 더해 가며 짧은 화살표를 이음 | 정기구학(각도 누적) |
| 2 | `arcTip`, `shapeFrom` | κ = 꺾인 각도 ÷ 길이, 끝 = (sin κL ÷ κ, (1 − cos κL) ÷ κ) | 곡률, 원호 |
| 3 | `waveKappa` | 굽은 곳이 s = v·t로 팔을 따라 흘러가며 펴짐 | 진행파 |
| 4 | `radiusAt`, `stiffGain` | 굽힘 강성 ∝ r⁴ → 끝(가는 곳)만 말림 | 거듭제곱, 굽힘 강성 |
| 5 | `pStep` | 새 각도 = 각도 + k × (목표 − 각도), 0 < k < 2면 안정 | 비례 제어(되먹임) |
| 6 | `talkStep` | 이웃 팔과 차이만큼 맞춤, 평균 그대로, ε ≤ 0.5 | 분산 제어(합의) |
| 7 | `gaitForce`, `totalPush` | 팔마다 45도씩 박자를 늦추면 미는 힘 합이 2.41~2.61로 고름 | 위상차, 걸음새 |

## 직접 열어 보기

```bash
python3 -m http.server 8000
# 브라우저에서 http://localhost:8000/ 또는 /playground.html
```

주소 뒤에 `?n=3`을 붙이면 문어 세 마리로 시작합니다. `?curl=0.3`, `?lag=0`, `?power=2`처럼 값을 미리 정할 수도 있습니다.

## 구성

1. ✅ 엔진 + 3D 놀이터 (`playground.html`)
2. ✅ 해설 7개 장 (`ch01.html` ~ `ch07.html`) — 상황 대화, 조수 수식, 다이어그램, 실험 애니메이션, 일상·한계, 파이썬 코드(`python/`), 코드를 만드는 프롬프트와 AI 판단 코너, 확인 질문 3개, 15초 쇼츠, 같이 읽으면 좋은 연구실 해설
3. ✅ 실전 연습장 (`practice/`) — 로봇 팔 공방 · 수족관 관리실 · 탐사 로봇 기지, 미션 9개
4. ✅ 영상
   - `video/octopus_build.mp4` — 40초 세로, 코드 한 줄마다 완성되는 문어 (`video/render.html`)
   - `video/shorts/short_ch1~7.mp4` — 장별 15초 쇼츠 (`video/short.html?ch=N`)
   - `video/ng_fruitfly.mp4` — 초파리의 NG 모음 (`video/short.html?ng=1`)
   - `video/cinematic_16x9.mp4` — 가로 30초 시네마틱, 문어 세 마리 (`video/cinematic.html`)
5. ✅ 수업 자료
   - `worksheet/ch01~07.html` — 인쇄용 활동지(질문 3개, 실험 기록표, AI 결과 확인표, 교사용 답)
   - `python/notebooks/*.ipynb` — Colab에서 설치 없이 실행 (장 페이지 ⑥의 링크)
   - `python/check_ai.py` — 프롬프트로 AI가 만든 코드를 실행해 기준값과 대조: `python check_ai.py ch05 ai.py`
6. ✅ 지식 색인·꾸러미 `data/ontology.json`(서지 포함), 참고 학습 링크 `build/refs.py`, 페이지 빌드 `python3 build/build.py`

## 그림

`img/`의 표지와 장면 그림 4장은 GPT 이미지 생성(치비 피규어 화풍)으로 만들었습니다(요청 목록 `img/jobs/gpt_jobs_r1.jsonl`, 문어 봇 설정 시트 `img/refs/ref_octopusbot_sheet.png`). 연구실 공통 수위 기준을 따랐습니다.

![표지](img/cover_octopus.webp)

![문어 봇이 여덟 팔을 차례로 내디디며 걷는 장면](img/scene_04_eight_arms_march.webp)

## 참고

- Gutfreund, Y. et al. (1996). Organization of octopus arm movements. *J. Neuroscience*.
- Sumbre, G. et al. (2001). Control of octopus arm extension by a peripheral motor program. *Science*.
- Yekutieli, Y. et al. (2005). Dynamic model of the octopus arm. *J. Neurophysiology*.
- Hochner, B. (2012). An embodied view of octopus neurobiology. *Current Biology*.
- Levy, G. et al. (2015). Arm coordination in octopus crawling. *Current Biology*.
- Kier, W. M., & Smith, K. K. (1985). Tongues, tentacles and trunks. *Zool. J. Linnean Soc.*
- Webster, R. J., & Jones, B. A. (2010). Design and kinematic modeling of constant curvature continuum robots. *IJRR*.
- Olfati-Saber, R. et al. (2007). Consensus and cooperation in networked multi-agent systems. *Proc. IEEE*.
- Ijspeert, A. J. (2008). Central pattern generators for locomotion control. *Neural Networks*.
- three.js — https://threejs.org (MIT)

---

<a id="en"></a>

# creature_math_09_octopus · Octopus Math Lab

> An octopus made of numbers and Korean jamo curls and uncurls its eight arms, reaches one arm toward food, and has its arms talk together to match timing as it walks. It is a lab content piece where you change the values yourself to see which math (curvature and distributed control) lies behind each line of code.

Text · Ahn Sangsun (CEO, M-Robo Inc.) · Ahn Sangsun

Biological math series, Part 9 · Part 1 [Jellyfish](https://github.com/adminmrobo/creature_math_01_jellyfish) · Part 2 [Slime](https://github.com/adminmrobo/creature_math_02_slime) · Part 3 [Amoeba](https://github.com/adminmrobo/creature_math_03_amoeba) · Part 4 [Virus](https://github.com/adminmrobo/creature_math_04_virus)

![Lab crew cover](img/cover_octopus.webp)

![3D playground preview](img/preview_one.webp)

## Language

This series is available in the Korean original and six foreign-language editions.

- How to choose: pick from the 🌐 language selector in the top menu bar or the 🌐 banner at the bottom right. Your choice is remembered in the browser.
- Auto switch: on first visiting the Korean page, if the browser language is a supported language, it moves to that language edition. If you enter via a translated address, it opens as is.
- Adding `?lang=en` (for example) to the end of the address opens that language directly.
- Language edition files take the form `name.languagecode.html`.

<!-- i18n:langtable -->
| Language | File name | Open directly |
|---|---|---|
| 한국어 | `index.html` | [Open directly](https://adminmrobo.github.io/creature_math_09_octopus/index.html) |
| English | `index.en.html` | [Open directly](https://adminmrobo.github.io/creature_math_09_octopus/index.en.html) |
| 中文 | `index.zh.html` | [Open directly](https://adminmrobo.github.io/creature_math_09_octopus/index.zh.html) |
| 日本語 | `index.ja.html` | [Open directly](https://adminmrobo.github.io/creature_math_09_octopus/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Open directly](https://adminmrobo.github.io/creature_math_09_octopus/index.uz.html) |
| Русский | `index.ru.html` | [Open directly](https://adminmrobo.github.io/creature_math_09_octopus/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Open directly](https://adminmrobo.github.io/creature_math_09_octopus/index.vi.html) |
<!-- /i18n:langtable -->

## What's inside

| Files | What it does |
|---|---|
| `index.html` | Front page — cover, 3-line intro, picture-card table of contents, video collection, reference learning links, knowledge index |
| `playground.html` | 3D playground — drag to rotate, change segment count, curvature, thickness-reduction, square/fourth-power, aiming, arm consensus, and timing-delay values. 1 or 3 octopuses, total pushing force graph |
| `js/octopus-core.js` | Octopus engine — handles only calculation (separated from drawing, so the explanation pages and videos use the same formulas) |
| `js/octopus-render.js` | Stamps characters at each point with Three.js and applies edge light and glow |
| `js/vendor/three/` | Three.js r187 (MIT) — bundled so it opens without an internet connection |

The body is made of the digits 0–9 plus consonants and vowels, and the suckers are made of 'ㅇ'. You can see it when you zoom in close.

![Close-up view](img/preview_zoom.webp)

## Math inside the octopus (7 chapters on the explanation pages)

| Chapter | Name in the engine | What it does | Math |
|---|---|---|---|
| 1 | `chain` | Adds angles segment by segment and chains short arrows together | Forward kinematics (angle accumulation) |
| 2 | `arcTip`, `shapeFrom` | κ = bend angle ÷ length, tip = (sin κL ÷ κ, (1 − cos κL) ÷ κ) | Curvature, arc |
| 3 | `waveKappa` | A bend flows along the arm as s = v·t and straightens out | Traveling wave |
| 4 | `radiusAt`, `stiffGain` | Bending stiffness ∝ r⁴ → only the tip (the thin part) curls | Power law, bending stiffness |
| 5 | `pStep` | New angle = angle + k × (target − angle); stable when 0 < k < 2 | Proportional control (feedback) |
| 6 | `talkStep` | Match the difference with neighboring arms; average unchanged, ε ≤ 0.5 | Distributed control (consensus) |
| 7 | `gaitForce`, `totalPush` | Delaying each arm's timing by 45° makes the total pushing force even, 2.41–2.61 | Phase difference, gait |

## Open it yourself

```bash
python3 -m http.server 8000
# 브라우저에서 http://localhost:8000/ 또는 /playground.html
```

Add `?n=3` to the address to start with three octopuses. You can also preset values like `?curl=0.3`, `?lag=0`, or `?power=2`.

## Contents

1. ✅ Engine + 3D playground (`playground.html`)
2. ✅ 7 explanation chapters (`ch01.html` ~ `ch07.html`) — situation dialogue, assistant formulas, diagrams, experiment animation, everyday life and limits, Python code (`python/`), prompts for writing code and an AI judgment corner, 3 check questions, 15-second shorts, and related lab explanations
3. ✅ Practice room (`practice/`) — robot arm workshop · aquarium management office · exploration robot base, 9 missions
4. ✅ Videos
   - `video/octopus_build.mp4` — 40-second vertical video, the octopus completes one line of code at a time (`video/render.html`)
   - `video/shorts/short_ch1~7.mp4` — 15-second shorts per chapter (`video/short.html?ch=N`)
   - `video/ng_fruitfly.mp4` — The fruit fly's NG collection (`video/short.html?ng=1`)
   - `video/cinematic_16x9.mp4` — 30-second landscape cinematic, three octopuses (`video/cinematic.html`)
5. ✅ Teaching materials
   - `worksheet/ch01~07.html` — printable worksheets (3 questions, experiment log, AI result check sheet, teacher's answers)
   - `python/notebooks/*.ipynb` — run in Colab without installing anything (links on chapter page ⑥)
   - `python/check_ai.py` — runs code that AI wrote from a prompt and compares it with reference values: `python check_ai.py ch05 ai.py`
6. ✅ Knowledge index and bundle `data/ontology.json` (including bibliography), reference learning links `build/refs.py`, page build `python3 build/build.py`

## Figure

The cover and four scene pictures in `img/` were made with GPT image generation (chibi figure style) (request list `img/jobs/gpt_jobs_r1.jsonl`, octopus bot setting sheet `img/refs/ref_octopusbot_sheet.png`). We followed the lab's common standard for the level of detail.

![Cover](img/cover_octopus.webp)

![Octopus bot marching, placing its eight arms one after another](img/scene_04_eight_arms_march.webp)

## References

- Gutfreund, Y. et al. (1996). Organization of octopus arm movements. *J. Neuroscience*.
- Sumbre, G. et al. (2001). Control of octopus arm extension by a peripheral motor program. *Science*.
- Yekutieli, Y. et al. (2005). Dynamic model of the octopus arm. *J. Neurophysiology*.
- Hochner, B. (2012). An embodied view of octopus neurobiology. *Current Biology*.
- Levy, G. et al. (2015). Arm coordination in octopus crawling. *Current Biology*.
- Kier, W. M., & Smith, K. K. (1985). Tongues, tentacles and trunks. *Zool. J. Linnean Soc.*
- Webster, R. J., & Jones, B. A. (2010). Design and kinematic modeling of constant curvature continuum robots. *IJRR*.
- Olfati-Saber, R. et al. (2007). Consensus and cooperation in networked multi-agent systems. *Proc. IEEE*.
- Ijspeert, A. J. (2008). Central pattern generators for locomotion control. *Neural Networks*.
- three.js — https://threejs.org (MIT)

---

<a id="zh"></a>

# creature_math_09_octopus · 章鱼数学实验室

> 由数字和韩文字母组成的章鱼会卷起和展开八条腕，向食物伸出一条腕，还让腕与腕协商节拍向前走。这是一个研究室内容，可以逐行查看代码背后用到的数学（曲率与分散控制），并直接修改数值来验证。

文：安相善（(株)M-Robo 代表） · Ahn Sangsun

生物数学系列第9篇 · 第1篇 [水母](https://github.com/adminmrobo/creature_math_01_jellyfish) · 第2篇 [史莱姆](https://github.com/adminmrobo/creature_math_02_slime) · 第3篇 [变形虫](https://github.com/adminmrobo/creature_math_03_amoeba) · 第4篇 [病毒](https://github.com/adminmrobo/creature_math_04_virus)

![研究室成员封面](img/cover_octopus.webp)

![3D 游乐场预览](img/preview_one.webp)

## 语言

本系列有韩语原版和 6 个外语版本可以阅读。

- 选择方法：点击页面最上方菜单中的 🌐 语言选择框，或右下角的 🌐 横幅选择。所选语言会记录在浏览器中。
- 自动切换：首次访问韩语页面时，如果浏览器语言是支持的语言，会自动切换到该语言版本。通过译文地址访问则直接打开。
- 在地址末尾加上 `?lang=en` 等可直接以该语言打开。
- 语言版文件名格式为 `名称.语言代码.html`。

<!-- i18n:langtable -->
| 语言 | 文件名 | 直接查看 |
|---|---|---|
| 한국어 | `index.html` | [直接查看](https://adminmrobo.github.io/creature_math_09_octopus/index.html) |
| English | `index.en.html` | [直接查看](https://adminmrobo.github.io/creature_math_09_octopus/index.en.html) |
| 中文 | `index.zh.html` | [直接查看](https://adminmrobo.github.io/creature_math_09_octopus/index.zh.html) |
| 日本語 | `index.ja.html` | [直接查看](https://adminmrobo.github.io/creature_math_09_octopus/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [直接查看](https://adminmrobo.github.io/creature_math_09_octopus/index.uz.html) |
| Русский | `index.ru.html` | [直接查看](https://adminmrobo.github.io/creature_math_09_octopus/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [直接查看](https://adminmrobo.github.io/creature_math_09_octopus/index.vi.html) |
<!-- /i18n:langtable -->

## 包含的内容

| 文件 | 作用 |
|---|---|
| `index.html` | 首页 — 封面、三行简介、图卡目录、视频合集、参考学习链接、知识索引 |
| `playground.html` | 3D 游乐场 — 用鼠标旋转观看，修改节数、曲率、变细程度、四次方/平方、瞄准、腕间协商、节拍错开等数值。1·3 只章鱼，推力总和图表 |
| `js/octopus-core.js` | 章鱼引擎 — 仅负责计算（与绘图分离，讲解页和视频使用同一套公式） |
| `js/octopus-render.js` | 用 Three.js 在每个点绘制文字，并加上边缘光与辉光 |
| `js/vendor/three/` | Three.js r187（MIT）— 已随附，无需联网即可打开 |

身体由数字 0~9 以及辅音和元音组成，吸盘是“ㅇ”。凑近看就能发现。

![近看](img/preview_zoom.webp)

## 章鱼里的数学（讲解页中的 7 章）

| 章 | 引擎中的名称 | 作用 | 数学 |
|---|---|---|---|
| 1 | `chain` | 逐节累加角度，用短箭头相连 | 正运动学（角度累加） |
| 2 | `arcTip`, `shapeFrom` | κ = 弯折角 ÷ 长度，末端 = (sin κL ÷ κ, (1 − cos κL) ÷ κ) | 曲率，圆弧 |
| 3 | `waveKappa` | 弯曲处以 s = v·t 沿腕流动并展开 | 行波 |
| 4 | `radiusAt`, `stiffGain` | 弯曲刚度 ∝ r⁴ → 只有末端（细处）卷起 | 幂次，弯曲刚度 |
| 5 | `pStep` | 新角度 = 角度 + k × (目标 − 角度)，0 < k < 2 时稳定 | 比例控制（反馈） |
| 6 | `talkStep` | 与相邻腕的差距逐步对齐，平均保持不变，ε ≤ 0.5 | 分散控制（一致性） |
| 7 | `gaitForce`, `totalPush` | 每条腕错开 45 度节拍，推力总和在 2.41~2.61 之间，较均匀 | 相位差，步态 |

## 直接体验

```bash
python3 -m http.server 8000
# 브라우저에서 http://localhost:8000/ 또는 /playground.html
```

在地址后加上 `?n=3` 即可以三只章鱼开始。还可以用 `?curl=0.3`、`?lag=0`、`?power=2` 等预先设定数值。

## 构成

1. ✅ 引擎 + 3D 游乐场（`playground.html`）
2. ✅ 7 个章节讲解（`ch01.html` ~ `ch07.html`）— 情景对话、助手公式、示意图、实验动画、日常与局限、Python 代码（`python/`）、编写代码的提示词与 AI 判断角、3 道思考题、15 秒短视频、一起阅读的研究室解说
3. ✅ 实战练习场（`practice/`）— 机器人手臂工坊 · 水族馆管理室 · 探测机器人基地，共 9 个任务
4. ✅ 视频
   - `video/octopus_build.mp4` — 40 秒竖屏，每行代码完成一部分的章鱼（`video/render.html`）
   - `video/shorts/short_ch1~7.mp4` — 分章 15 秒短视频（`video/short.html?ch=N`）
   - `video/ng_fruitfly.mp4` — 果蝇的 NG 合集（`video/short.html?ng=1`）
   - `video/cinematic_16x9.mp4` — 横版 30 秒电影式，三只章鱼（`video/cinematic.html`）
5. ✅ 课堂资料
   - `worksheet/ch01~07.html` — 打印用活动单（3 道思考题、实验记录表、AI 结果核对表、教师用答案）
   - `python/notebooks/*.ipynb` — 在 Colab 中无需安装即可运行（章节页 ⑥ 的链接）
   - `python/check_ai.py` — 运行 AI 根据提示词生成的代码并与基准值比对：`python check_ai.py ch05 ai.py`
6. ✅ 知识索引与包 `data/ontology.json`（含文献信息）、参考学习链接 `build/refs.py`、页面构建 `python3 build/build.py`

## 图

`img/` 中的封面和 4 张场景图是用 GPT 图像生成（Chibi 手办画风）制作的（请求清单 `img/jobs/gpt_jobs_r1.jsonl`，章鱼机器人设定表 `img/refs/ref_octopusbot_sheet.png`）。遵循了研究室统一的尺度标准。

![封面](img/cover_octopus.webp)

![章鱼机器人依次迈出八条腕行走的场景](img/scene_04_eight_arms_march.webp)

## 参考

- Gutfreund, Y. et al. (1996). Organization of octopus arm movements. *J. Neuroscience*.
- Sumbre, G. et al. (2001). Control of octopus arm extension by a peripheral motor program. *Science*.
- Yekutieli, Y. et al. (2005). Dynamic model of the octopus arm. *J. Neurophysiology*.
- Hochner, B. (2012). An embodied view of octopus neurobiology. *Current Biology*.
- Levy, G. et al. (2015). Arm coordination in octopus crawling. *Current Biology*.
- Kier, W. M., & Smith, K. K. (1985). Tongues, tentacles and trunks. *Zool. J. Linnean Soc.*
- Webster, R. J., & Jones, B. A. (2010). Design and kinematic modeling of constant curvature continuum robots. *IJRR*.
- Olfati-Saber, R. et al. (2007). Consensus and cooperation in networked multi-agent systems. *Proc. IEEE*.
- Ijspeert, A. J. (2008). Central pattern generators for locomotion control. *Neural Networks*.
- three.js — https://threejs.org (MIT)

---

<a id="ja"></a>

# creature_math_09_octopus · タコ数学研究室

> 数字と韓国語の字母で作ったタコが、八本の腕を巻いたり伸ばしたり、餌へ一本の腕を伸ばしたり、腕同士で相談して拍を合わせて歩きます。コードの一行ごとにどんな数学（曲率と分散制御）が入っているかを、値を直接変えながら確かめる研究室コンテンツです。

文 · 安相善（(株)M-Robo 代表） · Ahn Sangsun

生物数学シリーズ 9編 · 1編 [クラゲ](https://github.com/adminmrobo/creature_math_01_jellyfish) · 2編 [スライム](https://github.com/adminmrobo/creature_math_02_slime) · 3編 [アメーバ](https://github.com/adminmrobo/creature_math_03_amoeba) · 4編 [ウイルス](https://github.com/adminmrobo/creature_math_04_virus)

![研究室の仲間 表紙](img/cover_octopus.webp)

![3Dプレイグラウンドのプレビュー](img/preview_one.webp)

## 言語

このシリーズは韓国語の原本と外国語版6つで見られます。

- 選び方：画面最上部のメニューの 🌐 言語選択ボックス、または右下の 🌐 バナーから選びます。選んだ言語はブラウザに記憶されます。
- 自動切り替え：韓国語のページに初めて来ると、ブラウザの言語が対応言語であればその言語版へ移ります。翻訳版のアドレスで来た場合はそのまま開きます。
- アドレスの末尾に `?lang=en` のように付けると、その言語ですぐ開きます。
- 言語版のファイルは `名前.言語コード.html` の形です。

<!-- i18n:langtable -->
| 言語 | ファイル名 | すぐ見る |
|---|---|---|
| 한국어 | `index.html` | [すぐ見る](https://adminmrobo.github.io/creature_math_09_octopus/index.html) |
| English | `index.en.html` | [すぐ見る](https://adminmrobo.github.io/creature_math_09_octopus/index.en.html) |
| 中文 | `index.zh.html` | [すぐ見る](https://adminmrobo.github.io/creature_math_09_octopus/index.zh.html) |
| 日本語 | `index.ja.html` | [すぐ見る](https://adminmrobo.github.io/creature_math_09_octopus/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [すぐ見る](https://adminmrobo.github.io/creature_math_09_octopus/index.uz.html) |
| Русский | `index.ru.html` | [すぐ見る](https://adminmrobo.github.io/creature_math_09_octopus/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [すぐ見る](https://adminmrobo.github.io/creature_math_09_octopus/index.vi.html) |
<!-- /i18n:langtable -->

## 入っているもの

| ファイル | 役割 |
|---|---|
| `index.html` | 最初の画面 — 表紙、3行紹介、絵カードの目次、動画集、参考学習リンク、知識索引 |
| `playground.html` | 3Dプレイグラウンド — マウスで回して見る、節の数・曲率・太さの減らし方・二乗/一乗・狙い・腕同士の相談・拍のずらしの値を変える。一本・三匹、押す力の和のグラフ |
| `js/octopus-core.js` | タコエンジン — 計算だけを担当（描画と分離されているので、解説ページや動画が同じ式を使う） |
| `js/octopus-render.js` | Three.jsで点ごとに文字を打ち、縁の光とにじみを入れる |
| `js/vendor/three/` | Three.js r187（MIT）— インターネット接続がなくても開けるように同梱 |

体は数字0〜9とハングルの子音・母音、吸盤は「ㅇ」でできています。近づいてみると見えます。

![近くで見る](img/preview_zoom.webp)

## タコの中の数学（解説ページの7つの章）

| 章 | エンジン内の名前 | 役割 | 数学 |
|---|---|---|---|
| 1 | `chain` | 節ごとに角度を足しながら短い矢印をつなぐ | 順運動学（角度の累積） |
| 2 | `arcTip`, `shapeFrom` | κ = 曲がった角度 ÷ 長さ、先端 = (sin κL ÷ κ, (1 − cos κL) ÷ κ) | 曲率、円弧 |
| 3 | `waveKappa` | 曲がった場所が s = v·t で腕に沿って流れ、伸びていく | 進行波 |
| 4 | `radiusAt`, `stiffGain` | 曲げ剛性 ∝ r⁴ → 先端（細い所）だけが巻く | べき乗、曲げ剛性 |
| 5 | `pStep` | 新しい角度 = 角度 + k × （目標 − 角度）、0 < k < 2 なら安定 | 比例制御（フィードバック） |
| 6 | `talkStep` | 隣の腕との差だけ合わせる、平均は変わらない、ε ≤ 0.5 | 分散制御（合意） |
| 7 | `gaitForce`, `totalPush` | 腕ごとに45度ずつ拍をずらすと押す力の和が2.41〜2.61で一定に | 位相差、歩き方 |

## 直接開いてみる

```bash
python3 -m http.server 8000
# 브라우저에서 http://localhost:8000/ 또는 /playground.html
```

アドレスの後ろに `?n=3` を付けると、タコ三匹で始まります。`?curl=0.3`、`?lag=0`、`?power=2` のように値をあらかじめ決めることもできます。

## 構成

1. ✅ エンジン + 3Dプレイグラウンド（`playground.html`）
2. ✅ 解説7章（`ch01.html` ～ `ch07.html`）— 状況の対話、助手の数式、図解、実験アニメーション、日常と限界、Pythonコード（`python/`）、コードを作るプロンプトとAIの判断コーナー、確認の質問3つ、15秒ショート、一緒に読むと良い研究室の解説
3. ✅ 実践の練習場（`practice/`）— ロボットアーム工房・水族館管理室・探査ロボット基地、ミッション9つ
4. ✅ 動画
   - `video/octopus_build.mp4` — 40秒の縦型、コードの一行ごとに完成するタコ（`video/render.html`）
   - `video/shorts/short_ch1~7.mp4` — 章ごとの15秒ショート（`video/short.html?ch=N`）
   - `video/ng_fruitfly.mp4` — ショウジョウバエのNG集（`video/short.html?ng=1`）
   - `video/cinematic_16x9.mp4` — 横長30秒シネマティック、タコ三匹（`video/cinematic.html`）
5. ✅ 授業の資料
   - `worksheet/ch01~07.html` — 印刷用の活動紙（質問3つ、実験記録表、AI結果の確認表、教師用の答え）
   - `python/notebooks/*.ipynb` — Colabで設置なしに実行（章ページ⑥のリンク）
   - `python/check_ai.py` — プロンプトでAIが作ったコードを実行し、基準値と照合：`python check_ai.py ch05 ai.py`
6. ✅ 知識索引・パッケージ `data/ontology.json`（書誌情報を含む）、参考学習リンク `build/refs.py`、ページのビルド `python3 build/build.py`

## 図

`img/`の表紙と場面の絵4点は、GPTイメージ生成（ちびフィギュア画風）で作りました（依頼リスト `img/jobs/gpt_jobs_r1.jsonl`、タコボットの設定シート `img/refs/ref_octopusbot_sheet.png`）。研究室共通の表現基準に従っています。

![表紙](img/cover_octopus.webp)

![タコボットが八本の腕を順に踏み出して歩く場面](img/scene_04_eight_arms_march.webp)

## 参考

- Gutfreund, Y. et al. (1996). Organization of octopus arm movements. *J. Neuroscience*.
- Sumbre, G. et al. (2001). Control of octopus arm extension by a peripheral motor program. *Science*.
- Yekutieli, Y. et al. (2005). Dynamic model of the octopus arm. *J. Neurophysiology*.
- Hochner, B. (2012). An embodied view of octopus neurobiology. *Current Biology*.
- Levy, G. et al. (2015). Arm coordination in octopus crawling. *Current Biology*.
- Kier, W. M., & Smith, K. K. (1985). Tongues, tentacles and trunks. *Zool. J. Linnean Soc.*
- Webster, R. J., & Jones, B. A. (2010). Design and kinematic modeling of constant curvature continuum robots. *IJRR*.
- Olfati-Saber, R. et al. (2007). Consensus and cooperation in networked multi-agent systems. *Proc. IEEE*.
- Ijspeert, A. J. (2008). Central pattern generators for locomotion control. *Neural Networks*.
- three.js — https://threejs.org (MIT)

---

<a id="uz"></a>

# creature_math_09_octopus · Oktopus matematikasi laboratoriyasi

> Raqamlar va hangul undosh-unlilardan yasalgan oktopus sakkiz tirsagini o'raydi va yozadi, ozuqa tomon bir tirsagini cho'zadi, tirsaklar bir-biri bilan maslahatlashib taktni moslaydi. Har bir kod qatorida qanday matematika (egrilik va taqsimlangan boshqaruv) borligini qiymatlarni o'zgartirib tekshiradigan laboratoriya kontenti.

Matn · Ahn Sangsun ((M-Robo kompaniyasi rahbari)) · Ahn Sangsun

Biologik matematika seriyasi 9-qism · 1-qism [Meduza](https://github.com/adminmrobo/creature_math_01_jellyfish) · 2-qism [Shilimshiq](https://github.com/adminmrobo/creature_math_02_slime) · 3-qism [Amyoba](https://github.com/adminmrobo/creature_math_03_amoeba) · 4-qism [Virus](https://github.com/adminmrobo/creature_math_04_virus)

![Laboratoriya a'zosi muqovasi](img/cover_octopus.webp)

![3D o'yin maydoni oldindan ko'rinishi](img/preview_one.webp)

## Til

Bu seriya koreys tilidagi asl nusxa va 6 ta tarjimada ko'riladi.

- Tanlash usuli: sahifa yuqori menyusidagi 🌐 til tanlash oynasi yoki pastki o'ng burchakdagi 🌐 bannerdan tanlang. Tanlangan til brauzerda eslab qolinadi.
- Avtomatik o'tish: koreys tilidagi sahifaga birinchi kirganda, brauzer tili qo'llab-quvvatlanadigan bo'lsa, o'sha tildagi sahifaga o'tiladi. Tarjima manzili bilan kirilsa, o'sha holatda ochiladi.
- Manzil oxiriga `?lang=en` kabi qo'shsangiz, o'sha tilda darhol ochiladi.
- Tarjima fayli `nom.tilkodi.html` ko'rinishida.

<!-- i18n:langtable -->
| Til | Fayl nomi | Ko'rish |
|---|---|---|
| 한국어 | `index.html` | [Ko'rish](https://adminmrobo.github.io/creature_math_09_octopus/index.html) |
| English | `index.en.html` | [Ko'rish](https://adminmrobo.github.io/creature_math_09_octopus/index.en.html) |
| 中文 | `index.zh.html` | [Ko'rish](https://adminmrobo.github.io/creature_math_09_octopus/index.zh.html) |
| 日本語 | `index.ja.html` | [Ko'rish](https://adminmrobo.github.io/creature_math_09_octopus/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Ko'rish](https://adminmrobo.github.io/creature_math_09_octopus/index.uz.html) |
| Русский | `index.ru.html` | [Ko'rish](https://adminmrobo.github.io/creature_math_09_octopus/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Ko'rish](https://adminmrobo.github.io/creature_math_09_octopus/index.vi.html) |
<!-- /i18n:langtable -->

## Nimalar bor

| Fayllar | Vazifasi |
|---|---|
| `index.html` | Bosh sahifa — muqova, 3 qatorli tanishtiruv, rasmli mundarija kartalari, videolar to'plami, tavsiya etilgan o'quv havolalari, bilimlar indeksi |
| `playground.html` | 3D o'yin maydoni — sichqoncha bilan aylantiring, segment soni, egrilik, qalinlikni kamaytirish, kvadrat/to'rtinchi daraja, nishonga olish, tirsaklar maslahati, takt siljitish qiymatlarini o'zgartiring. 1 va 3 ta oktopus, itarish kuchi yig'indisi grafigi |
| `js/octopus-core.js` | Oktopus dvigateli — faqat hisoblash (chizishdan ajratilgan, sharh sahifalari va videolar bir xil formulani ishlatadi) |
| `js/octopus-render.js` | Three.js bilan har nuqtaga harf chiqariladi, chekka nur va nur tarqalishi qo'shiladi |
| `js/vendor/three/` | Three.js r187 (MIT) — internetsiz ham ochilishi uchun birga joylangan |

Tanasi 0–9 raqamlari hamda undosh va unli harflardan, soʻrgʻichlari «ㅇ» dan tuzilgan. Yaqinlashib qarasangiz, koʻrinadi.

![Yaqindan ko'rinish](img/preview_zoom.webp)

## Oktopus ichidagi matematika (sharh sahifasidagi 7 bob)

| Bob | Dvigatel ichidagi nom | Vazifasi | Matematika |
|---|---|---|---|
| 1 | `chain` | Har bo'g'inda burchakni qo'shib, qisqa strelkalarni ulash | To'g'ri kinematika (burchaklarni yig'ish) |
| 2 | `arcTip`, `shapeFrom` | κ = burilgan burchak ÷ uzunlik, uch = (sin κL ÷ κ, (1 − cos κL) ÷ κ) | Egrilik, yoy |
| 3 | `waveKappa` | Egilgan joy s = v·t bilan tirsak bo'ylab oqib, yoyiladi | Siljuvchi to'lqin |
| 4 | `radiusAt`, `stiffGain` | Egilish qattiqligi ∝ r⁴ → faqat uch (ingichka joy) o'raladi | Darajali funksiya, egilish qattiqligi |
| 5 | `pStep` | Yangi burchak = burchak + k × (maqsad − burchak), 0 < k < 2 bo'lsa barqaror | Proporsional boshqaruv (teskari aloqa) |
| 6 | `talkStep` | Qo'shni tirsak bilan farq baravar bo'ladi, o'rtacha o'zgarmaydi, ε ≤ 0.5 | Taqsimlangan boshqaruv (kelishuv) |
| 7 | `gaitForce`, `totalPush` | Har tirsak takti 45° ga siljitilsa, itarish kuchi yig'indisi 2.41~2.61 bo'lib tekis bo'ladi | Fazaviy farq, yurish shakli |

## O'zingiz ochib ko'ring

```bash
python3 -m http.server 8000
# 브라우저에서 http://localhost:8000/ 또는 /playground.html
```

Manzil oxiriga `?n=3` qo'shsangiz, uchta oktopus bilan boshlanadi. `?curl=0.3`, `?lag=0`, `?power=2` kabi qiymatlarni oldindan ham belgilash mumkin.

## Tarkibi

1. ✅ Dvigatel + 3D o'yin maydoni (`playground.html`)
2. ✅ 7 ta sharh bobi (`ch01.html` ~ `ch07.html`) — vaziyat suhbati, yordamchi formulalari, diagrammalar, tajriba animatsiyasi, kundalik hayot va cheklovlar, Python kodi (`python/`), kodni yaratish prompti va AI hukmi bo'limi, 3 ta tekshiruv savoli, 15 soniyalik shorts, birga o'qish uchun laboratoriya sharhlari
3. ✅ Amaliy mashq maydoni (`practice/`) — robot qo'l ustaxonasi · akvarium boshqaruv xonasi · qidiruv robot bazasi, 9 ta vazifa
4. ✅ Videolar
   - `video/octopus_build.mp4` — 40 soniya vertikal, har kod qatorida oktopus yig'iladi (`video/render.html`)
   - `video/shorts/short_ch1~7.mp4` — bob bo'yicha 15 soniyalik shortslar (`video/short.html?ch=N`)
   - `video/ng_fruitfly.mp4` — Meva pashshasining NG to'plami (`video/short.html?ng=1`)
   - `video/cinematic_16x9.mp4` — gorizontal 30 soniyalik sinematik, uchta oktopus (`video/cinematic.html`)
5. ✅ O'quv materiallari
   - `worksheet/ch01~07.html` — chop etiladigan ish varaqlari (3 ta savol, tajriba yozuvi jadvali, AI natijasini tekshirish jadvali, o'qituvchi javoblari)
   - `python/notebooks/*.ipynb` — Colab'da o'rnatmasdan ishga tushadi (bob sahifasi ⑥ dagi havolalar)
   - `python/check_ai.py` — prompt bilan AI yaratgan kodni ishga tushirib, etalon qiymatlar bilan solishtiradi: `python check_ai.py ch05 ai.py`
6. ✅ Bilimlar indeksi va to'plami `data/ontology.json` (bibliografiya bilan), tavsiya etilgan o'quv havolalari `build/refs.py`, sahifa yig'ish `python3 build/build.py`

## Rasm

`img/`dagi muqova va 4 ta sahna rasmi GPT tasvir generatsiyasi bilan (chibi figura uslubida) yaratilgan (so'rov ro'yxati `img/jobs/gpt_jobs_r1.jsonl`, oktopus bot dizayn varag'i `img/refs/ref_octopusbot_sheet.png`). Laboratoriyaning umumiy yosh chegarasi qoidasiga amal qilindi.

![Muqova](img/cover_octopus.webp)

![Oktopus bot sakkiz tirsagini ketma-ket tashlab yurayotgan sahna](img/scene_04_eight_arms_march.webp)

## Havolalar

- Gutfreund, Y. et al. (1996). Organization of octopus arm movements. *J. Neuroscience*.
- Sumbre, G. et al. (2001). Control of octopus arm extension by a peripheral motor program. *Science*.
- Yekutieli, Y. et al. (2005). Dynamic model of the octopus arm. *J. Neurophysiology*.
- Hochner, B. (2012). An embodied view of octopus neurobiology. *Current Biology*.
- Levy, G. et al. (2015). Arm coordination in octopus crawling. *Current Biology*.
- Kier, W. M., & Smith, K. K. (1985). Tongues, tentacles and trunks. *Zool. J. Linnean Soc.*
- Webster, R. J., & Jones, B. A. (2010). Design and kinematic modeling of constant curvature continuum robots. *IJRR*.
- Olfati-Saber, R. et al. (2007). Consensus and cooperation in networked multi-agent systems. *Proc. IEEE*.
- Ijspeert, A. J. (2008). Central pattern generators for locomotion control. *Neural Networks*.
- three.js — https://threejs.org (MIT)

---

<a id="ru"></a>

# creature_math_09_octopus · Лаборатория математики осьминогов

> Осьминог из цифр и букв корейского алфавита сворачивает и разворачивает восемь щупалец, тянется одним щупальцем к добыче и договаривается с ними, чтобы идти в ногу. Это материал лаборатории, где можно менять значения и смотреть, какая математика стоит за каждой строкой кода.

Текст · Ahn Sangsun ((주)M-Robo 대표) · Ahn Sangsun

Серия «Математика живых существ», часть 9 · Часть 1 [медуза](https://github.com/adminmrobo/creature_math_01_jellyfish) · Часть 2 [слизь](https://github.com/adminmrobo/creature_math_02_slime) · Часть 3 [амёба](https://github.com/adminmrobo/creature_math_03_amoeba) · Часть 4 [вирус](https://github.com/adminmrobo/creature_math_04_virus)

![Обложка: обитатели лаборатории](img/cover_octopus.webp)

![Превью 3D-площадки](img/preview_one.webp)

## Языки

Эта серия доступна на корейском оригинале и на 6 иностранных языках.

- Как выбрать: в верхнем меню выберите поле 🌐 Язык или баннер 🌐 в правом нижнем углу. Выбранный язык запоминается в браузере.
- Автопереход: при первом входе на корейскую страницу, если язык браузера поддерживается, открывается его версия. Если вы открыли адрес перевода, он открывается сразу.
- Добавьте `?lang=en` (или другой код) в конец адреса, чтобы открыть сразу на нужном языке.
- Файлы языковых версий называются `имя.код_языка.html`.

<!-- i18n:langtable -->
| Языки | Имя файла | Открыть |
|---|---|---|
| 한국어 | `index.html` | [Открыть](https://adminmrobo.github.io/creature_math_09_octopus/index.html) |
| English | `index.en.html` | [Открыть](https://adminmrobo.github.io/creature_math_09_octopus/index.en.html) |
| 中文 | `index.zh.html` | [Открыть](https://adminmrobo.github.io/creature_math_09_octopus/index.zh.html) |
| 日本語 | `index.ja.html` | [Открыть](https://adminmrobo.github.io/creature_math_09_octopus/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Открыть](https://adminmrobo.github.io/creature_math_09_octopus/index.uz.html) |
| Русский | `index.ru.html` | [Открыть](https://adminmrobo.github.io/creature_math_09_octopus/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Открыть](https://adminmrobo.github.io/creature_math_09_octopus/index.vi.html) |
<!-- /i18n:langtable -->

## Что внутри

| Файлы | Что делает |
|---|---|
| `index.html` | Первый экран — обложка, три строки введения, оглавление карточками, подборка видео, ссылки на материалы для изучения, указатель знаний |
| `playground.html` | 3D-площадка — крутить мышью, менять число сегментов, кривизну, степень утончения/квадрат/куб, наведение, договаривание щупалец, сдвиг такта. График 1 и 3 осьминогов, график суммы сил толчка |
| `js/octopus-core.js` | Движок осьминога — только расчёты (отдельно от рисования, поэтому страницы разбора и видео используют одни и те же формулы) |
| `js/octopus-render.js` | Three.js ставит букву на каждую точку, добавляет обводку и свечение |
| `js/vendor/three/` | Three.js r187 (MIT) — включён в комплект, чтобы открываться без интернета |

Тело состоит из цифр 0–9 и корейских согласных и гласных, а присоски — это «ㅇ». Если приблизиться, вы это увидите.

![Вблизи](img/preview_zoom.webp)

## Математика внутри осьминога (7 глав разбора)

| Глава | Название в движке | Что делает | Математика |
|---|---|---|---|
| 1 | `chain` | Накапливаем угол каждого сегмента и соединяем короткие стрелки | Прямая кинематика (накопление углов) |
| 2 | `arcTip`, `shapeFrom` | κ = угол поворота ÷ длина, конец = (sin κL ÷ κ, (1 − cos κL) ÷ κ) | Кривизна, дуга |
| 3 | `waveKappa` | Место изгиба s = v·t течёт вдоль щупальца, и оно распрямляется | Бегущая волна |
| 4 | `radiusAt`, `stiffGain` | Жёсткость на изгиб ∝ r⁴ → закручивается только тонкий конец | Степенная функция, жёсткость на изгиб |
| 5 | `pStep` | Новый угол = угол + k × (цель − угол), при 0 < k < 2 устойчиво | Пропорциональное управление (обратная связь) |
| 6 | `talkStep` | Подстраиваемся под соседей на величину разницы, среднее сохраняется, ε ≤ 0.5 | Распределённое управление (согласование) |
| 7 | `gaitForce`, `totalPush` | Сдвиг такта на 45° для каждого щупальца даёт суммарную силу толчка 2.41–2.61, ровно | Фазовый сдвиг, походка |

## Открыть самостоятельно

```bash
python3 -m http.server 8000
# 브라우저에서 http://localhost:8000/ 또는 /playground.html
```

Добавьте `?n=3` к адресу, чтобы начать с трёх осьминогов. Можно заранее задать значения, например `?curl=0.3`, `?lag=0`, `?power=2`.

## Состав

1. ✅ Движок + 3D-площадка (`playground.html`)
2. ✅ 7 глав разбора (`ch01.html` ~ `ch07.html`) — диалог ситуации, формулы ассистента, схемы, анимации опытов, бытовой пример и ограничения, код на Python (`python/`), промпты для написания кода и разбор ответов ИИ, 3 вопроса для проверки, 15-секундные ролики, связанные статьи лаборатории
3. ✅ Практикум (`practice/`) — мастерская роботов-рук · управление аквариумом · база исследовательских роботов, 9 миссий
4. ✅ Видео
   - `video/octopus_build.mp4` — 40 секунд, вертикально, осьминог собирается строка за строкой кода (`video/render.html`)
   - `video/shorts/short_ch1~7.mp4` — 15-секундные ролики по главам (`video/short.html?ch=N`)
   - `video/ng_fruitfly.mp4` — сборник NG дрозофилы (`video/short.html?ng=1`)
   - `video/cinematic_16x9.mp4` — 30-секундный горизонтальный кинематограф, три осьминога (`video/cinematic.html`)
5. ✅ Материалы для занятий
   - `worksheet/ch01~07.html` — печатные рабочие листы (3 вопроса, журнал опыта, таблица проверки ответа ИИ, ответы для учителя)
   - `python/notebooks/*.ipynb` — запускаются в Colab без установки (ссылки на стр. ⑥ глав)
   - `python/check_ai.py` — запускает код, написанный ИИ по промпту, и сверяет с эталоном: `python check_ai.py ch05 ai.py`
6. ✅ Указатель знаний и набор `data/ontology.json` (с библиографией), ссылки на материалы `build/refs.py`, сборка страниц `python3 build/build.py`

## Рисунок

Обложка и 4 сцены в `img/` сделаны генерацией GPT Image (стиль чиби-фигурок) (список запросов `img/jobs/gpt_jobs_r1.jsonl`, лист настроек бота-осьминога `img/refs/ref_octopusbot_sheet.png`). Соблюдён общий уровень откровенности лаборатории.

![Обложка](img/cover_octopus.webp)

![Бот-осьминог шагает, поочерёдно ставя восемь щупалец](img/scene_04_eight_arms_march.webp)

## Ссылки

- Gutfreund, Y. et al. (1996). Organization of octopus arm movements. *J. Neuroscience*.
- Sumbre, G. et al. (2001). Control of octopus arm extension by a peripheral motor program. *Science*.
- Yekutieli, Y. et al. (2005). Dynamic model of the octopus arm. *J. Neurophysiology*.
- Hochner, B. (2012). An embodied view of octopus neurobiology. *Current Biology*.
- Levy, G. et al. (2015). Arm coordination in octopus crawling. *Current Biology*.
- Kier, W. M., & Smith, K. K. (1985). Tongues, tentacles and trunks. *Zool. J. Linnean Soc.*
- Webster, R. J., & Jones, B. A. (2010). Design and kinematic modeling of constant curvature continuum robots. *IJRR*.
- Olfati-Saber, R. et al. (2007). Consensus and cooperation in networked multi-agent systems. *Proc. IEEE*.
- Ijspeert, A. J. (2008). Central pattern generators for locomotion control. *Neural Networks*.
- three.js — https://threejs.org (MIT)

---

<a id="vi"></a>

# creature_math_09_octopus · Phòng nghiên cứu toán bạch tuộc

> Bạch tuộc làm từ chữ số và chữ cái tiếng Hàn cuộn rồi duỗi tám tay, vươn một tay về phía mồi, rồi các tay bàn bạc để bước đều. Đây là nội dung nghiên cứu cho phép bạn đổi giá trị và xem từng dòng mã chứa toán học nào (độ cong và điều khiển phân tán).

Viết bởi Ahn Sangsun (Giám đốc điều hành M-Robo) · Ahn Sangsun

Loạt toán sinh học 9 tập · Tập 1 [Sứa](https://github.com/adminmrobo/creature_math_01_jellyfish) · Tập 2 [Slime](https://github.com/adminmrobo/creature_math_02_slime) · Tập 3 [Amip](https://github.com/adminmrobo/creature_math_03_amoeba) · Tập 4 [Virus](https://github.com/adminmrobo/creature_math_04_virus)

![Bìa phòng nghiên cứu](img/cover_octopus.webp)

![Xem trước sân chơi 3D](img/preview_one.webp)

## Ngôn ngữ

Loạt này có bản gốc tiếng Hàn và 6 bản ngoại ngữ.

- Cách chọn: Chọn trong hộp 🌐 Ngôn ngữ ở menu trên cùng hoặc biểu ngữ 🌐 ở góc dưới bên phải. Ngôn ngữ đã chọn sẽ được ghi nhớ trên trình duyệt.
- Tự động chuyển: Khi vào trang tiếng Hàn lần đầu, nếu ngôn ngữ trình duyệt là ngôn ngữ được hỗ trợ thì chuyển sang bản ngôn ngữ đó. Nếu bạn mở bằng địa chỉ bản dịch thì giữ nguyên.
- Thêm `?lang=en` vào cuối địa chỉ để mở ngay bằng ngôn ngữ đó.
- Tệp bản ngôn ngữ có dạng `tên.mã_ngôn_ngữ.html`.

<!-- i18n:langtable -->
| Ngôn ngữ | Tên tệp | Xem ngay |
|---|---|---|
| 한국어 | `index.html` | [Xem ngay](https://adminmrobo.github.io/creature_math_09_octopus/index.html) |
| English | `index.en.html` | [Xem ngay](https://adminmrobo.github.io/creature_math_09_octopus/index.en.html) |
| 中文 | `index.zh.html` | [Xem ngay](https://adminmrobo.github.io/creature_math_09_octopus/index.zh.html) |
| 日本語 | `index.ja.html` | [Xem ngay](https://adminmrobo.github.io/creature_math_09_octopus/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Xem ngay](https://adminmrobo.github.io/creature_math_09_octopus/index.uz.html) |
| Русский | `index.ru.html` | [Xem ngay](https://adminmrobo.github.io/creature_math_09_octopus/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Xem ngay](https://adminmrobo.github.io/creature_math_09_octopus/index.vi.html) |
<!-- /i18n:langtable -->

## Có gì trong đây

| Tệp | Chức năng |
|---|---|
| `index.html` | Trang đầu — bìa, giới thiệu 3 dòng, mục lục thẻ tranh, tổng hợp video, liên kết học tập tham khảo, chỉ mục tri thức |
| `playground.html` | Sân chơi 3D — xoay bằng chuột, đổi số đốt, độ cong, độ thu nhỏ độ dày, bình phương/lũy thừa bốn, nhắm, tay bàn bạc, làm chậm nhịp. Có biểu đồ 1 và 3 con, tổng lực đẩy |
| `js/octopus-core.js` | Động cơ bạch tuộc — chỉ lo tính toán (tách khỏi phần vẽ để trang giải thích và video dùng cùng một công thức) |
| `js/octopus-render.js` | Dùng Three.js để đặt từng chữ tại mỗi điểm, thêm viền sáng và quầng sáng |
| `js/vendor/three/` | Three.js r187 (MIT) — đi kèm để mở được cả khi không có internet |

Cơ thể được tạo nên từ các chữ số 0~9 cùng các phụ âm và nguyên âm, còn giác hút là 'ㅇ'. Lại gần xem là sẽ thấy.

![Xem gần](img/preview_zoom.webp)

## Toán trong bạch tuộc (7 chương trên trang giải thích)

| Chương | Tên trong động cơ | Chức năng | Toán học |
|---|---|---|---|
| 1 | `chain` | Cộng dồn góc từng đốt để nối các mũi tên ngắn | Động học thuận (cộng dồn góc) |
| 2 | `arcTip`, `shapeFrom` | Độ cong κ = góc gập ÷ độ dài, đầu mút = (sin κL ÷ κ, (1 − cos κL) ÷ κ) | Độ cong, cung tròn |
| 3 | `waveKappa` | Chỗ uốn trôi dọc theo tay với s = v·t và duỗi ra | Sóng tiến |
| 4 | `radiusAt`, `stiffGain` | Độ cứng uốn ∝ r⁴ → chỉ phần đầu (chỗ mảnh) cuộn | Lũy thừa, độ cứng uốn |
| 5 | `pStep` | Góc mới = góc + k × (mục tiêu − góc), ổn định khi 0 < k < 2 | Điều khiển tỉ lệ (phản hồi) |
| 6 | `talkStep` | Khớp với chênh lệch với tay bên cạnh, trung bình giữ nguyên, ε ≤ 0.5 | Điều khiển phân tán (đồng thuận) |
| 7 | `gaitForce`, `totalPush` | Làm chậm nhịp từng tay 45 độ để tổng lực đẩy đều ở mức 2.41~2.61 | Lệch pha, dáng bước |

## Tự mở và thử

```bash
python3 -m http.server 8000
# 브라우저에서 http://localhost:8000/ 또는 /playground.html
```

Thêm `?n=3` vào sau địa chỉ để bắt đầu với ba con bạch tuộc. Có thể đặt sẵn giá trị như `?curl=0.3`, `?lag=0`, `?power=2`.

## Thành phần

1. ✅ Động cơ + sân chơi 3D (`playground.html`)
2. ✅ 7 chương giải thích (`ch01.html` ~ `ch07.html`) — hội thoại theo tình huống, công thức của trợ lý, sơ đồ, hoạt hình thí nghiệm, đời sống·giới hạn, mã Python (`python/`), prompt để tạo mã và góc phán đoán AI, 3 câu hỏi kiểm tra, shorts 15 giây, bài đọc thêm của phòng nghiên cứu
3. ✅ Phòng luyện tập (`practice/`) — xưởng tay robot · phòng quản lý thủy cung · căn cứ robot thám hiểm, 9 nhiệm vụ
4. ✅ Video
   - `video/octopus_build.mp4` — 40 giây dọc, bạch tuộc hoàn thiện dần theo từng dòng mã (`video/render.html`)
   - `video/shorts/short_ch1~7.mp4` — shorts 15 giây theo chương (`video/short.html?ch=N`)
   - `video/ng_fruitfly.mp4` — video tổng hợp NG của ruồi giấm (`video/short.html?ng=1`)
   - `video/cinematic_16x9.mp4` — cinematic ngang 30 giây, ba con bạch tuộc (`video/cinematic.html`)
5. ✅ Tài liệu lớp học
   - `worksheet/ch01~07.html` — phiếu hoạt động in được (3 câu hỏi, bảng ghi thí nghiệm, bảng kiểm tra kết quả AI, đáp án cho giáo viên)
   - `python/notebooks/*.ipynb` — chạy trên Colab không cần cài đặt (liên kết ở mục ⑥ của trang chương)
   - `python/check_ai.py` — chạy mã AI tạo từ prompt và đối chiếu với giá trị chuẩn: `python check_ai.py ch05 ai.py`
6. ✅ Chỉ mục tri thức·gói `data/ontology.json` (có thư mục tham khảo), liên kết học tập `build/refs.py`, build trang `python3 build/build.py`

## Hình

Bìa và 4 cảnh trong `img/` được tạo bằng GPT Image (phong cách figure chibi) (danh sách yêu cầu `img/jobs/gpt_jobs_r1.jsonl`, bảng thiết lập bot bạch tuộc `img/refs/ref_octopusbot_sheet.png`). Tuân theo tiêu chuẩn mức độ chung của phòng nghiên cứu.

![Bìa](img/cover_octopus.webp)

![Cảnh bot bạch tuộc đặt lần lượt tám tay để bước đi](img/scene_04_eight_arms_march.webp)

## Tham khảo

- Gutfreund, Y. et al. (1996). Organization of octopus arm movements. *J. Neuroscience*.
- Sumbre, G. et al. (2001). Control of octopus arm extension by a peripheral motor program. *Science*.
- Yekutieli, Y. et al. (2005). Dynamic model of the octopus arm. *J. Neurophysiology*.
- Hochner, B. (2012). An embodied view of octopus neurobiology. *Current Biology*.
- Levy, G. et al. (2015). Arm coordination in octopus crawling. *Current Biology*.
- Kier, W. M., & Smith, K. K. (1985). Tongues, tentacles and trunks. *Zool. J. Linnean Soc.*
- Webster, R. J., & Jones, B. A. (2010). Design and kinematic modeling of constant curvature continuum robots. *IJRR*.
- Olfati-Saber, R. et al. (2007). Consensus and cooperation in networked multi-agent systems. *Proc. IEEE*.
- Ijspeert, A. J. (2008). Central pattern generators for locomotion control. *Neural Networks*.
- three.js — https://threejs.org (MIT)
