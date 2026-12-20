# creature_math_09_octopus · 문어 수학 연구실

> 숫자와 한글 자모로 만든 문어가 여덟 팔을 말았다 펴고, 먹이를 향해 한 팔을 뻗고, 팔끼리 의논해 박자를 맞춰 걷습니다. 코드 한 줄마다 어떤 수학(곡률과 분산 제어)이 들어 있는지 값을 직접 바꿔 보며 확인하는 연구실 콘텐츠입니다.

글 · 안상선 ((주)M-Robo 대표) · Ahn Sangsun

생물 수학 시리즈 9편 · 1편 [해파리](https://github.com/adminmrobo/creature_math_01_jellyfish) · 2편 [슬라임](https://github.com/adminmrobo/creature_math_02_slime) · 3편 [아메바](https://github.com/adminmrobo/creature_math_03_amoeba) · 4편 [바이러스](https://github.com/adminmrobo/creature_math_04_virus)

![연구실 식구 표지](img/cover_octopus.webp)

![3D 놀이터 미리 보기](img/preview_one.webp)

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
