# 첫 화면 목차 카드: 장마다 미니 인포그래픽 + 그 장을 이끄는 조수 얼굴
import math
from html import escape as E
from chapters import CAST, CHAPTERS

GUIDE = {1: "sia", 2: "haru", 3: "moa", 4: "haru", 5: "sia", 6: "moa", 7: "haru"}   # 장 대화에서 박사와 묻고 답하는 조수
O, OD, A, G, B, S = "#ff8a6b", "#b8452c", "#e0952f", "#2e9d6a", "#2f7fb8", "#5b6878"


def t(x, y, s, size=12, col=OD, anchor="middle", w="700"):
    return f'<text x="{x}" y="{y}" font-size="{size}" fill="{col}" text-anchor="{anchor}" font-weight="{w}">{s}</text>'


def arm(pts, w0=9, w1=3, col=O):
    out = []
    n = len(pts) - 1
    for k in range(n):
        w = w0 + (w1 - w0) * k / max(1, n - 1)
        out.append(f'<line x1="{pts[k][0]:.1f}" y1="{pts[k][1]:.1f}" x2="{pts[k+1][0]:.1f}" y2="{pts[k+1][1]:.1f}" stroke="{col}" stroke-width="{w:.1f}" stroke-linecap="round"/>')
    return "".join(out)


def curve(kap, L, x0, y0, sc, th0=0.0):
    n = len(kap); ds = L / n; th = th0; x, y = x0, y0; pts = [(x, y)]
    for k in kap:
        th += k * ds; x += ds * math.cos(th) * sc; y -= ds * math.sin(th) * sc; pts.append((x, y))
    return pts


def art(n):
    if n == 1:   # 마디 잇기: 9도씩 꺾인 마디 열 개
        pts = curve([math.radians(9) / 0.1] * 10, 1, 60, 92, 90)
        return (arm(pts, 8, 4) + "".join(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="2.6" fill="#1b2430"/>' for x, y in pts)
                + f'<line x1="60" y1="92" x2="160" y2="92" stroke="{S}" stroke-dasharray="3 3"/>' + t(185, 40, "9° × 10 = 90°", 12, A) + t(120, 112, "방향 = 앞 마디 방향 + 꺾은 각도"))
    if n == 2:   # 곡률: 같은 길이, 다른 곡률
        out = ""
        for k, col in ((0.5, S), (math.pi / 2, O), (math.pi, A), (2 * math.pi, B)):
            out += arm(curve([k] * 40, 1, 70, 92, 70), 4, 4, col)
        return out + t(178, 46, "R = 1 ÷ κ", 13, OD) + t(120, 112, "곡률 κ가 클수록 원이 작아짐")
    if n == 3:   # 굽힘 파도: 펴진 밑동 + 굽은 곳 + 말린 끝
        kap = [0 if s < 0.45 else 2 * math.pi for s in [(i + .5) / 60 for i in range(60)]]
        kap = [k + 6 * math.exp(-(((i + .5) / 60 - 0.45) / 0.12) ** 2) for i, k in enumerate(kap)]
        pts = curve(kap, 1, 40, 86, 120)
        q = pts[27]
        return (arm(pts, 9, 4) + f'<circle cx="{q[0]:.1f}" cy="{q[1]:.1f}" r="11" fill="none" stroke="{A}" stroke-width="2.5"/>'
                + f'<circle cx="200" cy="86" r="6" fill="{G}"/>' + t(120, 112, "굽은 곳의 자리 = 빠르기 × 시간"))
    if n == 4:   # 굵기의 네제곱: 끝만 말림
        kap = [0.6 / (1 - 0.7 * ((i + .5) / 80)) ** 4 for i in range(80)]
        pts = curve(kap, 1, 34, 86, 150)
        out = "".join(f'<line x1="{pts[k][0]:.1f}" y1="{pts[k][1]:.1f}" x2="{pts[k+1][0]:.1f}" y2="{pts[k+1][1]:.1f}" stroke="{O}" stroke-width="{14 * (1 - 0.7 * k / 80):.1f}" stroke-linecap="round"/>' for k in range(80))
        return out + t(196, 34, "1 ÷ 0.3⁴", 12, A) + t(196, 50, "= 123배", 12, A) + t(120, 112, "가는 끝은 120배 넘게 잘 휨")
    if n == 5:   # 비례 제어: 오차가 0.8배씩
        xs = [30 + i * 18 for i in range(11)]
        ys = [92 - 64 * (1 - 0.8 ** i) for i in range(11)]
        return (f'<line x1="28" y1="28" x2="220" y2="28" stroke="{G}" stroke-dasharray="4 3"/>' + t(216, 22, "목표", 11, G, "end")
                + f'<polyline points="{" ".join(f"{x},{y:.1f}" for x, y in zip(xs, ys))}" fill="none" stroke="{O}" stroke-width="3"/>'
                + "".join(f'<circle cx="{x}" cy="{y:.1f}" r="3" fill="{OD}"/>' for x, y in zip(xs, ys))
                + t(120, 112, "새 값 = 값 + k × (목표 − 값)"))
    if n == 6:   # 분산 제어: 고리로 이어진 여덟 팔
        cx, cy, R = 120, 54, 36
        pts = [(cx + R * math.cos(i * math.pi / 4 - math.pi / 2), cy + R * math.sin(i * math.pi / 4 - math.pi / 2)) for i in range(8)]
        return (f'<polygon points="{" ".join(f"{x:.1f},{y:.1f}" for x, y in pts)}" fill="none" stroke="{G}" stroke-width="2.5"/>'
                + "".join(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="8" fill="{G if i == 0 else O}"/>' for i, (x, y) in enumerate(pts))
                + f'<circle cx="{cx}" cy="{cy}" r="12" fill="#fff" stroke="{S}"/>' + t(120, 112, "이웃 둘과만 맞춰도 평균으로 모임"))
    if n == 7:   # 박자 늦추기: 고른 힘 대 울컥울컥
        flat = " ".join(f"{20 + i * 2},{58 - 4 * math.sin(i * 0.8):.1f}" for i in range(46))
        bumpy = " ".join(f"{124 + i * 2},{92 - 70 * max(0, math.sin(i * 0.27)):.1f}" for i in range(48))
        return (f'<polyline points="{flat}" fill="none" stroke="{O}" stroke-width="3"/><polyline points="{bumpy}" fill="none" stroke="{S}" stroke-width="2"/>'
                + t(64, 40, "45°씩", 12, OD) + t(176, 18, "같은 박자", 11, S) + t(120, 112, "360 ÷ 8 = 45도씩 늦추기"))


def cards():
    out = []
    for c in CHAPTERS:
        q, _, concept = c["title"].partition(" — ")
        g = GUIDE[c["num"]]
        faces = "".join(f'<img src="{CAST[k][1]}" alt="{CAST[k][0]}" title="{CAST[k][0]}" width="26" height="26">' for k in ("doctor", g, "bot", "fly"))
        out.append(
            f'<a class="toc-card" href="{c["slug"]}.html">'
            f'<div class="art"><svg viewBox="0 0 240 120" role="img" aria-label="{E(concept)} 미리보기 그림">{art(c["num"])}</svg><span class="no">{c["num"]}</span></div>'
            f'<div class="body"><div class="q">{E(q)}</div><div class="concept">{E(concept)}</div>'
            f'<div class="who"><img class="guide" src="{CAST[g][1]}" alt="" width="40" height="40"><span><b>{CAST[g][0]}</b>와 함께</span><span class="faces">{faces}</span></div></div></a>')
    return "\n    ".join(out)
