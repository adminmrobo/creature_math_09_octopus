# -*- coding: utf-8 -*-
"""문어 봇 설계도 설정(공통 틀 build/blueprint.py가 읽음). 부품 k번 = k장."""
import math
from blueprint import INK, LINE, AMB, COR, LIL, GRN, CYN, BG, arrow, dim, rep

CONF = dict(
    creature="문어 봇", code="OC-09", view="정면도", scale="1 : 5 (놀이용 값)", date="2026-12-21",
    designer="fly", reviewer="doctor", helper="bot",
    note="초파리가 날아다니며 앞에서 보고 그린 정면도입니다. 값은 놀이터와 같습니다. 부품 번호를 누르면 아래 원리 카드로, 카드를 누르면 그 장으로 갑니다.",
    parts=[
        ("팔 마디 잇기", "다음 이음매 = 지금 + 길이 × (cos θ, sin θ)", "꺾은 각도를 더해 팔 끝을 구함", "joints", (300, 400)),
        ("곡률 게이지", "κ = 각도 ÷ 길이,  R = 1 ÷ κ", "얼마나 휘었는지를 숫자 하나로", "curv", (560, 470)),
        ("굽힘 파도", "굽은 곳의 자리 s* = v × t", "굽은 곳을 밑동에서 끝으로 보냄", "wave", (380, 470)),
        ("가늘어지는 팔", "강성 ∝ r⁴,  r(s) = 1 − 0.7s", "끝이 가늘수록 훨씬 잘 휨", "stiff", (470, 310)),
        ("비례 조종기", "새 각도 = 각도 + k × (목표 − 각도)", "남은 오차의 k배씩 고침", "pcontrol", (660, 380)),
        ("팔끼리 의논", "새 값 = 값 + ε × (이웃과의 차이 합)", "양옆 팔하고만 말해 방향을 맞춤", "consensus", (660, 170)),
        ("8박자 늦추기", "힘ᵢ = sin(2πt ÷ 박자 − i × 45°)", "언제나 3~4개 팔이 밂", "stagger", (420, 262)),
    ],
)

def arm_path(bx, by, base_ang, curl, n=12, L=20):
    """마디 n개 팔: 밑동 방향 base_ang(도, 90 = 아래)에서 시작해 끝으로 갈수록 크게 꺾이고(curl), 마디도 짧아짐."""
    x, y, a = bx, by, math.radians(base_ang); pts = [(x, y)]
    for k in range(n):
        a += math.radians(curl) * 3 * (k / n) ** 2; seg = L * (1 - .05 * k)
        x += seg * math.cos(a); y += seg * math.sin(a); pts.append((x, y))
    return pts

CX, CY = 420, 200
BASES = [(CX - 84 + k * 24, CY + 62) for k in range(8)]
SPREAD = [56, 38, 22, 8, 8, 22, 38, 56]
def arm(i, f=1.0):
    side = -1 if i < 4 else 1
    return arm_path(*BASES[i], 90 - side * SPREAD[i], -side * (8 + 5 * f))

_j, _w, _t = arm(0), arm(6), arm(5)
CONF["parts"][0] = CONF["parts"][0][:4] + ((round(_j[6][0]), round(_j[6][1])),)
CONF["parts"][2] = CONF["parts"][2][:4] + ((round(_w[8][0]), round(_w[8][1])),)
CONF["parts"][3] = CONF["parts"][3][:4] + ((round(_t[4][0]), round(_t[4][1])),)

def drawing():
    cx, cy = CX, CY
    mantle = (f'<path d="M{cx - 95} {cy + 55} C{cx - 110} {cy - 70} {cx + 110} {cy - 70} {cx + 95} {cy + 55} Q{cx} {cy + 75} {cx - 95} {cy + 55} Z" fill="rgba(159,224,255,.10)" stroke="{INK}" stroke-width="2.4"/>'
              + "".join(f'<circle cx="{cx + dx}" cy="{cy + 25}" r="10" fill="none" stroke="#fff" stroke-width="2.4"/><rect x="{cx + dx - 6}" y="{cy + 23}" width="12" height="4" fill="#fff"/>' for dx in (-38, 38))
              + "".join(f'<circle cx="{cx + dx}" cy="{cy - 20}" r="3" fill="{CYN}" opacity=".6"/>' for dx in (-40, -14, 14, 40)))
    arms = ""
    for i in range(8):
        c1, c2 = arm(i, 0), arm(i, 1)
        d1 = "M" + " L".join(f"{x:.1f} {y:.1f}" for x, y in c1); d2 = "M" + " L".join(f"{x:.1f} {y:.1f}" for x, y in c2)
        begin = f"-{i * 3 / 8:.3f}s"   # 3초 박자를 8로 나눠 45°씩 늦춤
        for w, col, op in ((12, "rgba(159,224,255,.18)", ""), (2, INK, "")):
            arms += (f'<path d="{d1}" fill="none" stroke="{col}" stroke-width="{w}" stroke-linecap="round"><animate attributeName="d" values="{d1};{d2};{d1}" {rep("3s", begin)}/></path>')
    # 마디 잇기 도해: 맨 왼쪽 팔의 이음매
    jp = arm(0, 0)
    joints = f'<g>' + "".join(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{4.5 - k * .25:.1f}" fill="{AMB}"/>' for k, (x, y) in enumerate(jp)) + f'<animate attributeName="opacity" values="1;.35;1" {rep("3s")}/></g>'
    # 굽힘 파도: 오른쪽 아래 팔을 따라 움직이는 빛
    wp = arm(6, 0)
    wave = f'<circle r="7" fill="{GRN}" opacity=".85"><animateMotion {rep("2s")} path="M{" L".join(f"{x:.1f} {y:.1f}" for x, y in wp)}"/></circle>'
    # 곡률 게이지: 원호와 반지름
    curv = (f'<circle cx="560" cy="520" r="50" fill="none" stroke="#fff" stroke-opacity=".25" stroke-dasharray="3 4"/>'
            f'<path d="M510 520 A50 50 0 0 1 560 470" fill="none" stroke="{CYN}" stroke-width="3"/><line x1="560" y1="520" x2="525" y2="485" stroke="{AMB}"/><text x="548" y="540" font-size="12" fill="{AMB}">R = 1 ÷ κ</text>')
    # 가늘어지는 팔: 굵기 표시
    tp = arm(5, 0); taper = "".join(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{6 * (1 - .7 * k / 12):.1f}" fill="none" stroke="{LIL}" stroke-width="1.4"/>' for k, (x, y) in enumerate(tp) if k % 3 == 0)
    # 비례 조종기(오른쪽 가운데)
    pc = f'<rect x="600" y="330" width="120" height="100" rx="8" fill="none" stroke="{LINE}" stroke-dasharray="4 4"/><line x1="606" y1="350" x2="714" y2="350" stroke="{GRN}" stroke-dasharray="3 3"/>'
    y = 420
    for k in range(7):
        ny = 350 + (y - 350) * .55
        pc += f'<line x1="{614 + k * 15}" y1="{y:.1f}" x2="{614 + k * 15}" y2="{ny:.1f}" stroke="{AMB}" stroke-width="2.4"><animate attributeName="opacity" values="0;0;1;1" keyTimes="0;{k / 9:.2f};{k / 9 + .05:.2f};1" {rep("3.5s")}/></line>'
        y = ny
    pc += f'<text x="714" y="344" font-size="12" fill="{GRN}" text-anchor="end">목표</text>'
    # 팔끼리 의논(오른쪽 위): 고리 8개
    ring = f'<rect x="600" y="110" width="120" height="120" rx="8" fill="none" stroke="{LINE}" stroke-dasharray="4 4"/>'
    for i in range(8):
        a = 2 * math.pi * i / 8; x, y = 660 + 40 * math.cos(a), 170 + 40 * math.sin(a); b = 2 * math.pi * (i + 1) / 8
        ring += f'<line x1="{x:.1f}" y1="{y:.1f}" x2="{660 + 40 * math.cos(b):.1f}" y2="{170 + 40 * math.sin(b):.1f}" stroke="{CYN}" stroke-opacity=".6"/>'
        ring += f'<circle cx="{x:.1f}" cy="{y:.1f}" r="6" fill="{AMB}"><animate attributeName="r" values="{2 + i % 4 * 2};6;6" {rep("3s")}/></circle>'
    beat = ""
    dims = dim(cx - 95, 128, cx + 95, 128, "머리 폭 1.00", 1, 13)
    return arms + mantle + joints + wave + curv + taper + pc + ring + beat + dims
