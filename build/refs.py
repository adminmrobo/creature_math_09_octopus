# -*- coding: utf-8 -*-
# 참고 학습: 장마다 같이 읽으면 좋은 연구실 해설 (adminmrobo.github.io 본문 + ahnboat.xyz 연구실 서가)
# 서가 주소는 ahnboat_lab_cover_status의 data/catalog.json(랙 번호)과 data/routes.json(영어 이름표)으로 만든 것. 기준 2026-12-19.
# ahnboat.xyz 블로그 글(posts)은 여행·핀테크 글이라 수학과 맞는 글이 없어 서가 주소만 씁니다.
G = "https://adminmrobo.github.io/"
SHELF = {
    "calc": "https://ahnboat.xyz/#/lab-server/rack05/mathematics/calculus",
    "space": "https://ahnboat.xyz/#/lab-server/rack05/mathematics/coordinate-space",
    "math": "https://ahnboat.xyz/#/lab-server/rack05/mathematics/math-for-ai",
    "curved": "https://ahnboat.xyz/#/lab-server/rack05/coordinate-space/space",
    "topo": "https://ahnboat.xyz/#/lab-server/rack05/mathematics/topology",
    "opt": "https://ahnboat.xyz/#/lab-server/rack05/optimization-methods/applied-math",
    "draw": "https://ahnboat.xyz/#/lab-server/rack03/character-design/hall1-a-basics",
    "agent": "https://ahnboat.xyz/#/lab-server/rack04/llm-basics/ai-agents",
    "robot": "https://ahnboat.xyz/#/lab-server/rack08/robotics-rl/ai-robotics",
    "graph": "https://ahnboat.xyz/#/lab-server/rack05/mathematics/graph-theory",
    "chain": "https://ahnboat.xyz/#/lab-server/rack06/blockchain/blockchain-finance",
    "brain": "https://ahnboat.xyz/#/lab-server/rack02/deep-learning-models/deep-learning-a-to-z",
    "fly": "https://ahnboat.xyz/#/lab-server/rack02/neuroscience/fruit-fly-special",
}
REFS = {
 1: [("같은 ∇, 다른 현장 — 로봇 팔이 닿는 곳", G + "nabla_field_lab/", "마디 각도를 바꾸면 팔 끝이 어디로 가는지", "calc"),
     ("나는 어디에 있는가? — 좌표계로 본 매핑", G + "hello_space_lab/", "마디마다 자기 좌표를 들고 다니는 이유", "space"),
     ("수리 도감 03장 벡터 연산 — 더하기·내적·길이·각도", G + "math_basic_for_ai_dictionary/03_vector_ops.html", "짧은 화살표를 이어 더하는 법", "math")],
 2: [("주판봇의 초파리 추적 대작전 ① 공변미분 — 진짜로 꺾인 만큼만 재기", G + "covariant_chase_lab/", "'얼마나 꺾였나'를 재는 또 다른 눈", "calc"),
     ("굽은 지구 구조 작전 — 무인도 세 곳의 조난 신호와 최단 거리", G + "curved_space_lab/", "곡률이 있는 땅에서 길이 어떻게 휘는지", "curved"),
     ("위상수학 교실 부록 · 휘어짐을 모두 더하면 — 가우스–보네", G + "topology_ai_lab/appendix_gauss_bonnet.html", "곡률을 끝까지 더하면 꺾인 각도가 된다", "topo")],
 3: [("수리 도감 11장 미적분 기초 — 극한·미분·적분", G + "math_basic_for_ai_dictionary/11_calculus.html", "속도×시간 = 간 거리, 그리고 곡률을 더하면 각도", "math"),
     ("∇ 특별편 · ∇ 네 형제 — 언덕·샘·소용돌이·주변과의 차이", G + "vector_calculus_lab/01_differential.html", "자리마다 다른 값이 시간에 따라 흘러가는 모습", "calc")],
 4: [("수리 도감 01장 수학 기초 — 변수·식·함수", G + "math_basic_for_ai_dictionary/01_math_basics.html", "거듭제곱(r⁴)이 얼마나 빨리 커지는지", "math"),
     ("구조 먼저 그리기 부록 · 평평한 천과 둥근 몸 — 주름이 생기는 수학", G + "adminmrobo-structure_first_drawing_lab/appendix_curvature_folds.html", "얇은 것은 잘 휘고 두꺼운 것은 버틴다", "draw"),
     ("좌표축 위의 그릇 ① 수학 편 — 기울기·굽음·휨으로 읽는 3D 오차 지도", G + "optimization_3d_map/1_math_map.html", "굽음(곡률)을 숫자 하나로 읽기", "opt")],
 5: [("주판봇의 초파리 추적 대작전 ③ — 지금은 어디, 다음은 어디로", G + "kalman_mpc_lab/", "남은 차이를 보고 고쳐 가는 칼만·모델 예측 제어", "agent"),
     ("잘 못들었습니다… 로봇의 강화학습 및 베이지안 추론", G + "Reinforcement-Learning-lab_project_01/", "되먹임으로 배우는 로봇", "robot")],
 6: [("그래프 이론 연구실 01 그래프 기초 — 점과 선으로 관계 적기", G + "graph_theory_lab/01_graph_fundamentals.html", "여덟 팔의 고리를 점과 선으로 보기", "graph"),
     ("그래프 이론 연구실 09 스펙트럼 그래프 이론", G + "graph_theory_lab/09_spectral_graph_theory.html", "합의가 얼마나 빨리 맞춰지는지 정하는 그래프의 숫자", "graph"),
     ("블록체인 3장 · 작업증명과 지분증명", G + "blockchain_finance_ch03/3-01_pow-vs-pos.html", "대장 없이 모두가 같은 장부에 합의하는 다른 방법", "chain")],
 7: [("신경망 구조 도감 · 초파리 로봇 대전", G + "neural_network_atlas/", "몸 곳곳에 퍼진 신경과 중앙 뇌의 역할 나누기", "brain"),
     ("딥러닝 A to Z · 초파리 특별편", G + "AI_Model_Review_Fruit_fly_special/", "작은 뇌가 박자를 만드는 방법", "fly"),
     ("하루의 실험실 EP.10 : 정답 대신 꿀 한 방울 — 강화학습 다섯 장면", G + "haru_3d_reinforcement_learning_01_lab/", "걸음새를 보상으로 다듬는 또 다른 길", "robot")],
}
