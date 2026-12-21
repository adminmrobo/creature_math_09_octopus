# -*- coding: utf-8 -*-
"""첫 화면 '설계도' 절: 연구실 식구가 서명한 블루프린트 구조도 + 부품 번호와 맞춘 수학 원리 카드(움직이는 아이콘).

시리즈 공통 틀입니다. 편마다 다른 것은 build/blueprint_conf.py 한 파일뿐입니다.
- CONF: 생물 이름·도면 번호·설계자/검토자/계산 담당(chapters.py CAST 열쇠)·부품 목록
  부품 하나 = (이름, 수식 한 줄, 쉬운 말 한 줄, 아이콘 이름, 도면 위 지시점 (x, y))  ← k번째 부품은 k장으로 이어짐
- drawing(): 생물 그림 SVG 조각(960×600 도면 안, 대략 x 230~720 · y 90~560)
이름표 자리는 지시점이 왼쪽(x < 430)이면 왼쪽 줄, 오른쪽이면 오른쪽 줄에 위에서부터 자동으로 놓입니다.

python3 build/blueprint.py  또는 build.py 끝에서 blueprint.inject(ROOT) — index.html의 <!--BP-->…<!--/BP--> 사이를 바꿉니다.
움직임은 SVG 안의 <animate>(SMIL)로 넣고, '움직임 줄이기' 설정이면 스크립트가 모두 멈춥니다.
"""
import html, importlib.util, math, os, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
E = html.escape
INK, LINE, AMB, COR, LIL, GRN, CYN, BG = "#ffffff", "#cfe6ff", "#f2b155", "#ff8fab", "#d6c2ff", "#8ef0b8", "#9fe0ff", "#0d3b66"

def rep(dur="2.4s", begin=None):
    return f'dur="{dur}"' + (f' begin="{begin}"' if begin else "") + ' repeatCount="indefinite"'

def arrow(x1, y1, x2, y2, c=AMB, w=2.2):
    a = math.atan2(y2 - y1, x2 - x1); h = 7
    p1 = (x2 - h * math.cos(a - .45), y2 - h * math.sin(a - .45)); p2 = (x2 - h * math.cos(a + .45), y2 - h * math.sin(a + .45))
    return (f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{c}" stroke-width="{w}"/>'
            f'<path d="M{x2:.1f} {y2:.1f} L{p1[0]:.1f} {p1[1]:.1f} L{p2[0]:.1f} {p2[1]:.1f}z" fill="{c}"/>')

def dim(x1, y1, x2, y2, text, side=1, size=14):
    """치수선: 양 끝 화살촉 + 가운데 글자(바탕 띠 위)."""
    a = math.atan2(y2 - y1, x2 - x1); mx, my = (x1 + x2) / 2, (y1 + y2) / 2
    def tip(x, y, d):
        return f'M{x:.1f} {y:.1f} l{d * 9 * math.cos(a) - 4 * math.sin(a):.1f} {d * 9 * math.sin(a) + 4 * math.cos(a):.1f} l{8 * math.sin(a):.1f} {-8 * math.cos(a):.1f}z'
    vert = abs(x2 - x1) < 1
    tw = len(text) * size * .62 + 10
    if vert:
        tx = mx + 8 * side; anchor = "start" if side > 0 else "end"
        box = f'<rect x="{tx - (0 if side > 0 else tw) - 3:.0f}" y="{my - size + 1:.0f}" width="{tw:.0f}" height="{size + 6}" rx="4" fill="{BG}" stroke="none"/>'
        txt = f'<text x="{tx:.0f}" y="{my + 4:.0f}" text-anchor="{anchor}" stroke="none">{E(text)}</text>'
    else:
        box = f'<rect x="{mx - tw / 2:.0f}" y="{my + 4:.0f}" width="{tw:.0f}" height="{size + 6}" rx="4" fill="{BG}" stroke="none"/>'
        txt = f'<text x="{mx:.0f}" y="{my + size + 5:.0f}" text-anchor="middle" stroke="none">{E(text)}</text>'
    return (f'<g stroke="{LINE}" fill="{LINE}" font-size="{size}"><line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}"/>'
            f'<path d="{tip(x1, y1, 1)} {tip(x2, y2, -1)}" stroke="none"/>{box}{txt}</g>')

# ── 아이콘(96×64, 어두운 바탕 위 움직이는 그림) ─────────────────────────────
def ic_sphere():
    s = '<ellipse cx="48" cy="34" rx="30" ry="24" fill="none" stroke="#9fe0ff" stroke-width="1.2" opacity=".5"/>'
    for ry, y in ((5, 20), (8, 32), (6, 44)):
        s += f'<ellipse cx="48" cy="{y}" rx="{math.sqrt(max(0, 1 - ((y - 34) / 24) ** 2)) * 30:.1f}" ry="{ry}" fill="none" stroke="#9fe0ff" stroke-dasharray="1 4" stroke-linecap="round" stroke-width="2"/>'
    return s + f'<circle r="3.5" fill="{AMB}"><animateMotion {rep("3s")} path="M78 32 A30 8 0 1 1 18 32 A30 8 0 1 1 78 32"/></circle>'

def ic_spring():
    zz = "M48 6 " + " ".join(f"l{(-10 if i % 2 else 10)} 4" for i in range(8)) + " l0 6"
    return (f'<g><path d="{zz}" fill="none" stroke="{CYN}" stroke-width="2"/><rect x="34" y="44" width="28" height="8" rx="2" fill="{AMB}"/>'
            f'<animateTransform attributeName="transform" type="scale" values="1 1;1 .7;1 1.12;1 .94;1 1" {rep("2.4s")}/></g><line x1="20" y1="6" x2="76" y2="6" stroke="#fff" stroke-width="2"/>')

def ic_squash():
    return (f'<ellipse cx="48" cy="44" rx="18" ry="18" fill="{CYN}" opacity=".8"><animate attributeName="rx" values="18;26;18" {rep("2s")}/>'
            f'<animate attributeName="ry" values="18;9;18" {rep("2s")}/><animate attributeName="cy" values="44;53;44" {rep("2s")}/></ellipse>'
            f'<line x1="14" y1="62" x2="82" y2="62" stroke="#fff"/><text x="48" y="14" font-size="9" fill="{AMB}" text-anchor="middle">양 = 1</text>')

def ic_bounce():
    path = "M10 56 Q18 6 26 56 Q32 24 38 56 Q42 38 46 56 Q49 47 52 56"
    return (f'<path d="{path}" fill="none" stroke="#fff" stroke-opacity=".35" stroke-dasharray="2 3"/><line x1="6" y1="58" x2="90" y2="58" stroke="#fff"/>'
            f'<circle r="5" fill="{AMB}"><animateMotion {rep("2.4s")} path="{path}"/></circle>'
            f'<text x="72" y="30" font-size="9" fill="{CYN}" text-anchor="middle">× 0.36</text>')

def ic_wave():
    d = " ".join(f"{6 + i * 3},{32 - 14 * math.sin(i * .5):.1f}" for i in range(29))
    return (f'<g><polyline points="{d}" fill="none" stroke="{CYN}" stroke-width="2.5"/><animateTransform attributeName="transform" type="translate" values="0 0;-12.6 0" {rep("1s")}/></g>'
            f'<rect x="0" y="0" width="8" height="64" fill="{BG}"/><rect x="88" y="0" width="8" height="64" fill="{BG}"/>' + arrow(30, 56, 66, 56, AMB, 1.6))

def ic_metaball():
    return (f'<defs><filter id="icGoo"><feGaussianBlur stdDeviation="4"/><feColorMatrix values="1 0 0 0 0 0 1 0 0 0 0 0 1 0 0 0 0 0 18 -7"/></filter></defs>'
            f'<g filter="url(#icGoo)" fill="{CYN}"><circle cx="30" cy="34" r="13"><animate attributeName="cx" values="22;40;22" {rep("3s")}/></circle>'
            f'<circle cx="66" cy="34" r="11"><animate attributeName="cx" values="74;56;74" {rep("3s")}/></circle></g>')

def ic_bisect():
    s = f'<line x1="8" y1="40" x2="88" y2="40" stroke="#fff" opacity=".4"/><circle cx="62" cy="40" r="3" fill="{GRN}"/>'
    s += f'<rect y="34" height="12" rx="3" fill="{AMB}" opacity=".55"><animate attributeName="x" values="10;10;38;52;58;10" keyTimes="0;.15;.35;.55;.75;1" {rep("4s")}/>'
    s += f'<animate attributeName="width" values="76;76;48;20;7;76" keyTimes="0;.15;.35;.55;.75;1" {rep("4s")}/></rect>'
    return s + f'<text x="48" y="20" font-size="9" fill="{CYN}" text-anchor="middle">반씩 좁히기</text>'

def ic_field():
    s = ""
    for k, r in enumerate((26, 18, 11)):
        s += f'<circle cx="48" cy="34" r="{r}" fill="none" stroke="{CYN if k else AMB}" stroke-width="{2.4 if k == 1 else 1.2}" stroke-dasharray="{"" if k == 1 else "3 3"}"/>'
    return s + f'<circle cx="48" cy="34" r="3" fill="#fff"/><circle r="3" fill="{AMB}"><animateMotion {rep("3s")} path="M48 34 L86 34 L48 34"/></circle><text x="48" y="62" font-size="8" fill="{LINE}" text-anchor="middle">f = 1 테두리</text>'

def ic_noise():
    import random
    rnd = random.Random(3); ys = [rnd.uniform(14, 50) for _ in range(6)]
    pts = []
    for i in range(81):
        x = i / 80 * 5; k = int(x); t = x - k; s = 3 * t * t - 2 * t ** 3
        pts.append(f"{8 + i:.0f},{ys[k] + (ys[min(k + 1, 5)] - ys[k]) * s:.1f}")
    dots = "".join(f'<circle cx="{8 + k * 16}" cy="{y:.1f}" r="2.6" fill="{AMB}"/>' for k, y in enumerate(ys))
    return (f'<polyline points="{" ".join(pts)}" fill="none" stroke="{CYN}" stroke-width="2"/>{dots}'
            f'<line y1="6" y2="58" stroke="#fff" stroke-width="1.2"><animate attributeName="x1" values="8;88" {rep("3s")}/><animate attributeName="x2" values="8;88" {rep("3s")}/></line>')

def ic_gradient():
    s = "".join(f'<circle cx="74" cy="20" r="{r}" fill="{AMB}" opacity="{o}"/>' for r, o in ((22, .12), (14, .22), (7, .5)))
    return s + f'<g>{arrow(20, 52, 58, 32, GRN, 2.4)}<animateTransform attributeName="transform" type="translate" values="0 0;6 -3;0 0" {rep("1.6s")}/></g><circle cx="20" cy="52" r="4" fill="{CYN}"/>'

def ic_split():
    return (f'<defs><filter id="icGoo2"><feGaussianBlur stdDeviation="3.5"/><feColorMatrix values="1 0 0 0 0 0 1 0 0 0 0 0 1 0 0 0 0 0 18 -7"/></filter></defs>'
            f'<g filter="url(#icGoo2)" fill="{CYN}"><circle cy="32" r="14"><animate attributeName="cx" values="44;30;44" {rep("3s")}/></circle><circle cy="32" r="14"><animate attributeName="cx" values="52;66;52" {rep("3s")}/></circle></g>'
            f'<line x1="48" y1="8" x2="48" y2="58" stroke="{AMB}" stroke-dasharray="3 3"/>')

def ic_cuberoot():
    return (f'<circle cx="30" cy="34" r="20" fill="none" stroke="{CYN}" stroke-width="2"/><text x="30" y="38" font-size="10" fill="#fff" text-anchor="middle">r</text>'
            f'<circle cx="70" cy="22" r="15.9" fill="none" stroke="{AMB}" stroke-width="2"><animate attributeName="opacity" values=".3;1;.3" {rep("2s")}/></circle>'
            f'<circle cx="70" cy="50" r="0" fill="none"/><text x="70" y="26" font-size="9" fill="#fff" text-anchor="middle">0.794r</text><text x="70" y="58" font-size="9" fill="{LINE}" text-anchor="middle">부피 ½</text>')

def ic_double():
    s = ""
    for lvl, n in enumerate((1, 2, 4, 8)):
        for i in range(n):
            x = 48 + (i - (n - 1) / 2) * (80 / max(n, 1) if n > 1 else 0) * (1 if n < 8 else 1)
            s += f'<circle cx="{x:.1f}" cy="{10 + lvl * 15}" r="{4.2 - lvl * .6:.1f}" fill="{AMB if lvl == 3 else CYN}" opacity="0"><animate attributeName="opacity" values="0;0;1;1;0" keyTimes="0;{lvl * .2:.2f};{lvl * .2 + .05:.2f};.9;1" {rep("4s")}/></circle>'
    return s

def ic_icosa():
    pts = [(48 + 24 * math.cos(math.radians(90 + 60 * k)), 34 - 24 * math.sin(math.radians(90 + 60 * k))) for k in range(6)]
    s = f'<g><polygon points="{" ".join(f"{x:.1f},{y:.1f}" for x, y in pts)}" fill="none" stroke="{CYN}" stroke-width="2"/>'
    tri = [(48 + 12 * math.cos(math.radians(90 + 120 * k)), 34 - 12 * math.sin(math.radians(90 + 120 * k))) for k in range(3)]
    s += f'<polygon points="{" ".join(f"{x:.1f},{y:.1f}" for x, y in tri)}" fill="{AMB}" fill-opacity=".25" stroke="{AMB}" stroke-width="1.5"/>'
    for i, (x, y) in enumerate(pts):
        t1, t2 = tri[(i // 2) % 3], tri[((i + 1) // 2) % 3]
        s += f'<line x1="{x:.1f}" y1="{y:.1f}" x2="{t1[0]:.1f}" y2="{t1[1]:.1f}" stroke="{CYN}" stroke-width="1"/>'
        if t2 != t1: s += f'<line x1="{x:.1f}" y1="{y:.1f}" x2="{t2[0]:.1f}" y2="{t2[1]:.1f}" stroke="{CYN}" stroke-width="1"/>'
    return s + f'<animateTransform attributeName="transform" type="rotate" values="0 48 34;60 48 34" {rep("4s")}/></g><text x="86" y="60" font-size="8" fill="{LINE}" text-anchor="end">20면</text>'

def ic_geodesic():
    A, B, C = (48, 6), (18, 58), (78, 58); n = 4; s = ""
    P = lambda i, j: (A[0] + (B[0] - A[0]) * i / n + (C[0] - B[0]) * j / n, A[1] + (B[1] - A[1]) * i / n + (C[1] - B[1]) * j / n)
    for i in range(1, n + 1):
        a, b = P(i, 0), P(i, i); s += f'<line x1="{a[0]:.1f}" y1="{a[1]:.1f}" x2="{b[0]:.1f}" y2="{b[1]:.1f}" stroke="{CYN}" stroke-width="1"/>'
        a, b = P(n, n - i), P(n - i, 0); s += f'<line x1="{P(i, i)[0]:.1f}" y1="{P(i, i)[1]:.1f}" x2="{P(n, i)[0]:.1f}" y2="{P(n, i)[1]:.1f}" stroke="{CYN}" stroke-width="1"/>'
        s += f'<line x1="{P(i, 0)[0]:.1f}" y1="{P(i, 0)[1]:.1f}" x2="{P(n, n - i)[0]:.1f}" y2="{P(n, n - i)[1]:.1f}" stroke="{CYN}" stroke-width="1"/>'
    s += f'<polygon points="48,6 18,58 78,58" fill="none" stroke="#fff" stroke-width="1.6"/>'
    return s + f'<circle r="3" fill="{AMB}"><animateMotion {rep("3s")} path="M48 6 L18 58 L78 58 Z"/></circle><text x="90" y="16" font-size="8" fill="{LINE}" text-anchor="end">n=4</text>'

def ic_golden():
    s = '<g>'
    for i in range(34):
        r = 3.6 * math.sqrt(i + .5); a = math.radians(137.5 * i)
        s += f'<circle cx="{48 + r * math.cos(a):.1f}" cy="{32 + r * math.sin(a):.1f}" r="2" fill="{AMB if i % 8 == 0 else CYN}"/>'
    return s + f'<animateTransform attributeName="transform" type="rotate" values="0 48 32;360 48 32" {rep("12s")}/></g><text x="92" y="60" font-size="8" fill="{LINE}" text-anchor="end">137.5°</text>'

def ic_walk():
    import random
    rnd = random.Random(7); x, y = 48, 32; pts = [(x, y)]
    for _ in range(26):
        a = rnd.uniform(0, 2 * math.pi); x = min(88, max(8, x + 6 * math.cos(a))); y = min(56, max(8, y + 6 * math.sin(a))); pts.append((x, y))
    d = "M" + " L".join(f"{a:.1f} {b:.1f}" for a, b in pts)
    return (f'<circle cx="48" cy="32" r="20" fill="none" stroke="#fff" stroke-opacity=".3" stroke-dasharray="3 3"/><path d="{d}" fill="none" stroke="{CYN}" stroke-width="1.4" opacity=".7"/>'
            f'<circle r="3.4" fill="{AMB}"><animateMotion {rep("5s")} path="{d}"/></circle><text x="90" y="60" font-size="8" fill="{LINE}" text-anchor="end">√n</text>')

def ic_logistic():
    pts = " ".join(f"{8 + i:.0f},{56 - 46 / (1 + math.exp(-(i - 40) / 8)):.1f}" for i in range(81))
    return (f'<line x1="8" y1="10" x2="88" y2="10" stroke="{COR}" stroke-dasharray="3 3"/><text x="88" y="8" font-size="8" fill="{COR}" text-anchor="end">K</text>'
            f'<polyline points="{pts}" fill="none" stroke="{CYN}" stroke-width="2"/><circle r="3.4" fill="{AMB}"><animateMotion {rep("3s")} path="M{pts.replace(" ", " L")}"/></circle>')

def ic_diffuse():
    s = "".join(f'<circle cx="48" cy="32" fill="none" stroke="{AMB if k == 0 else CYN}" stroke-width="2"><animate attributeName="r" values="2;30" {rep("3s", f"-{k}s")}/>'
                f'<animate attributeName="opacity" values="1;0" {rep("3s", f"-{k}s")}/></circle>' for k in range(3))
    return s + f'<circle cx="48" cy="32" r="3" fill="#fff"/><text x="90" y="60" font-size="8" fill="{LINE}" text-anchor="end">c = 2√(rD)</text>'

def ic_phase():
    return (f'<circle cx="32" cy="32" r="22" fill="none" stroke="{CYN}" stroke-width="2"/><circle cx="32" cy="10" r="3" fill="{AMB}"/>'
            f'<line x1="32" y1="32" x2="32" y2="14" stroke="#fff" stroke-width="2.4"><animateTransform attributeName="transform" type="rotate" values="0 32 32;360 32 32" {rep("2s")}/></line>'
            f'<circle cx="76" cy="32" r="10" fill="{AMB}"><animate attributeName="opacity" values="1;.05;.05;1" keyTimes="0;.15;.92;1" {rep("2s")}/></circle>')

def ic_flash():
    pts = " ".join(f"{8 + i:.0f},{56 - 44 * ((1 + math.cos(i / 80 * 4 * math.pi)) / 2) ** 8:.1f}" for i in range(81))
    return (f'<polyline points="{pts}" fill="none" stroke="{AMB}" stroke-width="2"/>'
            f'<line y1="8" y2="58" stroke="#fff" stroke-width="1.2"><animate attributeName="x1" values="8;88" {rep("3s")}/><animate attributeName="x2" values="8;88" {rep("3s")}/></line>')

def ic_couple():
    def bulb(x, dur):
        return f'<circle cx="{x}" cy="30" r="9" fill="{AMB}"><animate attributeName="opacity" values="1;.1;.1;1" keyTimes="0;.18;.9;1" dur="{dur}" repeatCount="indefinite"/></circle>'
    return (bulb(22, "1.9s") + bulb(74, "2.1s") + f'<path d="M34 30 Q48 18 62 30" fill="none" stroke="{CYN}" stroke-width="1.6" stroke-dasharray="3 3"><animate attributeName="stroke-dashoffset" values="0;-12" {rep("1s")}/></path>'
            f'<text x="48" y="56" font-size="9" fill="{LINE}" text-anchor="middle">K × sin(차이)</text>')

def ic_euler():
    pts = " ".join(f"{8 + i:.0f},{54 - 44 * (1 - math.exp(-i / 26)):.1f}" for i in range(81))
    steps = "M8 54 " + " ".join(f"H{8 + 16 * (k + 1)} V{54 - 44 * (1 - math.exp(-16 * (k + 1) / 26)):.1f}" for k in range(5))
    return (f'<polyline points="{pts}" fill="none" stroke="{CYN}" stroke-width="1.4" opacity=".6"/>'
            f'<path d="{steps}" fill="none" stroke="{AMB}" stroke-width="2" stroke-dasharray="200" stroke-dashoffset="200"><animate attributeName="stroke-dashoffset" values="200;0;0" keyTimes="0;.7;1" {rep("3s")}/></path>')

def ic_order():
    s = f'<circle cx="48" cy="32" r="24" fill="none" stroke="#fff" stroke-opacity=".3"/>'
    for k, a in enumerate((-40, -10, 15, 35, 60)):
        r = math.radians(a)
        s += f'<line x1="48" y1="32" x2="{48 + 24 * math.cos(r):.1f}" y2="{32 - 24 * math.sin(r):.1f}" stroke="{CYN}" stroke-width="1.2"/>'
    return s + f'<g>{arrow(48, 32, 48 + 19, 32 - 6, AMB, 2.6)}<animateTransform attributeName="transform" type="scale" values="1;1.06;1" {rep("2s")}/></g><text x="92" y="60" font-size="8" fill="{AMB}" text-anchor="end">r</text>'

def ic_threshold():
    pts = " ".join(f"{8 + i:.0f},{56 - (40 * math.sqrt(max(0, 1 - 30 / max(i, 1)))):.1f}" for i in range(1, 81))
    return (f'<line x1="38" y1="8" x2="38" y2="58" stroke="{COR}" stroke-dasharray="3 3"/><text x="38" y="8" font-size="8" fill="{COR}" text-anchor="middle">Kc</text>'
            f'<polyline points="{pts}" fill="none" stroke="{CYN}" stroke-width="2"/><circle r="3.4" fill="{AMB}"><animateMotion {rep("3s")} path="M9 56 L{pts.replace(" ", " L")}"/></circle>')

def ic_decay():
    pts = " ".join(f"{8 + i:.0f},{56 - 44 * math.exp(-i / 22):.1f}" for i in range(81))
    return (f'<polyline points="{pts}" fill="none" stroke="{CYN}" stroke-width="2"/><line x1="23" y1="12" x2="23" y2="58" stroke="{AMB}" stroke-dasharray="2 3"/>'
            f'<text x="26" y="24" font-size="8" fill="{AMB}">반</text><circle r="3.4" fill="{AMB}"><animateMotion {rep("3s")} path="M{pts.replace(" ", " L")}"/></circle>')

def ic_antenna():
    return (f'<circle cx="30" cy="40" r="7" fill="{CYN}"/><circle cx="42" cy="40" r="5" fill="{CYN}"/>'
            f'<g stroke="{LIL}" stroke-width="2" fill="none"><path d="M46 37 Q58 22 66 18"/><path d="M46 43 Q58 56 66 60"/></g>'
            f'<circle cx="80" cy="18" r="10" fill="{AMB}" opacity=".35"/><circle cx="66" cy="18" r="3" fill="{AMB}"/><circle cx="66" cy="60" r="3" fill="#fff" opacity=".5"/>'
            f'<g><path d="M14 40 h-6" stroke="#fff"/><animateTransform attributeName="transform" type="rotate" values="0 30 40;-14 30 40;0 30 40" {rep("2s")}/></g>')

def ic_fork():
    return (f'<path d="M8 36 H40 L84 14 M40 36 L84 56" fill="none" stroke="#fff" stroke-opacity=".4" stroke-width="2"/>'
            f'<path d="M40 36 L84 14" stroke="{AMB}" stroke-width="5" opacity=".7"/><path d="M40 36 L84 56" stroke="{AMB}" stroke-width="2" opacity=".5"/>'
            f'<circle r="3.2" fill="#fff"><animateMotion {rep("2s")} path="M8 36 H40 L84 14"/></circle><circle r="3.2" fill="#fff"><animateMotion {rep("2s", "-1s")} path="M8 36 H40 L84 56"/></circle>'
            f'<text x="62" y="12" font-size="8" fill="{AMB}">0.8</text><text x="62" y="62" font-size="8" fill="{LINE}">0.2</text>')

def ic_feedback():
    return (f'<path d="M10 32 Q48 18 86 32" fill="none" stroke="{AMB}" stroke-width="4"><animate attributeName="stroke-width" values="1.5;5;5" {rep("4s")}/></path>'
            f'<path d="M10 32 Q48 64 86 32" fill="none" stroke="{CYN}" stroke-width="3"><animate attributeName="stroke-width" values="3;1;1" {rep("4s")}/></path>'
            f'<circle cx="10" cy="32" r="4" fill="#fff"/><circle cx="86" cy="32" r="4" fill="{GRN}"/><circle r="2.6" fill="#fff"><animateMotion {rep("1.6s")} path="M10 32 Q48 18 86 32"/></circle>')

def ic_series():
    s = ""
    for k in range(8):
        h = 40 * (1 - .9 ** (k + 1)) / (1 - .9) / 10 * 1.0
        s += f'<rect x="{10 + k * 10}" y="{56 - h * 4.2:.1f}" width="7" height="{h * 4.2:.1f}" fill="{CYN}" opacity="0"><animate attributeName="opacity" values="0;0;1;1" keyTimes="0;{k / 10:.2f};{k / 10 + .05:.2f};1" {rep("4s")}/></rect>'
    return s + f'<line x1="8" y1="14" x2="90" y2="14" stroke="{AMB}" stroke-dasharray="3 3"/><text x="90" y="11" font-size="8" fill="{AMB}" text-anchor="end">Δ ÷ ρ</text>'

def ic_route():
    P = [(14, 40), (26, 14), (48, 10), (70, 18), (84, 38), (68, 56), (44, 52), (28, 58)]
    d = "M" + " L".join(f"{x} {y}" for x, y in P) + " Z"
    return (f'<path d="M14 40 L70 18 L28 58 L84 38 L26 14 L68 56 L48 10 L44 52 Z" fill="none" stroke="#fff" stroke-opacity=".18"/>'
            f'<path d="{d}" fill="none" stroke="{AMB}" stroke-width="2" stroke-dasharray="240" stroke-dashoffset="240"><animate attributeName="stroke-dashoffset" values="240;0;0" keyTimes="0;.7;1" {rep("3.5s")}/></path>'
            + "".join(f'<circle cx="{x}" cy="{y}" r="3" fill="{CYN}"/>' for x, y in P) + f'<rect x="10" y="36" width="8" height="8" fill="{GRN}"/>')

def bird(x, y, a, c=CYN, s=1.0):
    return (f'<g transform="translate({x} {y}) rotate({a}) scale({s})"><path d="M8 0 L-6 -5 L-3 0 L-6 5 Z" fill="{c}"/></g>')

def ic_neighbor():
    s = f'<path d="M48 32 L{48 - 26 * math.cos(math.radians(45)):.1f} {32 - 26 * math.sin(math.radians(45)):.1f} A26 26 0 1 1 {48 - 26 * math.cos(math.radians(45)):.1f} {32 + 26 * math.sin(math.radians(45)):.1f} Z" fill="{CYN}" fill-opacity=".18" stroke="{CYN}"><animate attributeName="fill-opacity" values=".1;.3;.1" {rep("2s")}/></path>'
    return s + bird(48, 32, 0, AMB, 1.2) + bird(66, 20, 0) + bird(62, 46, 10) + bird(30, 26, -10) + bird(20, 34, 0, "#ffffff55")

def ic_separate():
    return (bird(48, 32, -90, AMB, 1.2) + f'<g>{bird(62, 32, -90)}<animateTransform attributeName="transform" type="translate" values="-8 0;6 0;-8 0" {rep("2s")}/></g>'
            f'<g>{bird(34, 32, -90)}<animateTransform attributeName="transform" type="translate" values="8 0;-6 0;8 0" {rep("2s")}/></g>' + arrow(58, 50, 76, 50, COR, 1.6) + arrow(38, 50, 20, 50, COR, 1.6))

def ic_align():
    s = bird(26, 18, -20) + bird(70, 18, 10) + bird(26, 48, 5) + bird(70, 48, -5)
    return s + f'<g transform="translate(48 34)"><g><path d="M10 0 L-7 -6 L-3 0 L-7 6 Z" fill="{AMB}"/><animateTransform attributeName="transform" type="rotate" values="70;0;0;70" keyTimes="0;.5;.9;1" {rep("3s")}/></g></g>'

def ic_cohesion():
    s = bird(16, 14, 30) + bird(82, 18, 150) + bird(20, 54, -30) + bird(80, 52, -150)
    return s + f'<path d="M44 32 h8 M48 28 v8" stroke="{GRN}" stroke-width="2"/><g>{bird(24, 32, 0, AMB, 1.2)}<animateTransform attributeName="transform" type="translate" values="0 0;20 0;0 0" {rep("3s")}/></g>'

def ic_vecsum():
    return (arrow(16, 50, 40, 50, COR, 2) + arrow(40, 50, 58, 30, CYN, 2) + arrow(58, 30, 76, 20, GRN, 2)
            + f'<g>{arrow(16, 50, 76, 20, AMB, 2.8)}<animate attributeName="opacity" values="0;0;1;1" keyTimes="0;.4;.6;1" {rep("3s")}/></g>')

def ic_seven():
    import random
    rnd = random.Random(11); s = ""
    pts = sorted([(rnd.uniform(8, 88), rnd.uniform(8, 56)) for _ in range(14)], key=lambda p: (p[0] - 48) ** 2 + (p[1] - 32) ** 2)
    for i, (x, y) in enumerate(pts):
        if i < 7:
            s += f'<line x1="48" y1="32" x2="{x:.1f}" y2="{y:.1f}" stroke="{AMB}" stroke-width="1"><animate attributeName="opacity" values="0;1;1;0" keyTimes="0;{i * .08:.2f};.9;1" {rep("3s")}/></line>'
        s += f'<circle cx="{x:.1f}" cy="{y:.1f}" r="2.6" fill="{AMB if i < 7 else CYN}"/>'
    return s + f'<circle cx="48" cy="32" r="4" fill="#fff"/>'

def ic_sine():
    pts = " ".join(f"{8 + i:.0f},{32 - 18 * math.sin(i / 80 * 4 * math.pi):.1f}" for i in range(81))
    return (f'<polyline points="{pts}" fill="none" stroke="{CYN}" stroke-width="2.4"/>' + dim(8, 58, 48, 58, "λ", 1, 9).replace('font-size="9"', 'font-size="9"')
            + f'<circle r="3.4" fill="{AMB}"><animateMotion {rep("3s")} path="M{pts.replace(" ", " L")}"/></circle>')

def ic_joints():
    xs, ys, a = [12], [44], 0
    for k in range(7):
        a = math.radians(40 * math.sin(k * .9)); xs.append(xs[-1] + 11 * math.cos(a)); ys.append(ys[-1] - 11 * math.sin(a) - 1.5)
    d = " ".join(f"{x:.1f},{y:.1f}" for x, y in zip(xs, ys))
    return (f'<g><polyline points="{d}" fill="none" stroke="{CYN}" stroke-width="3" stroke-linecap="round"/>' + "".join(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="2.8" fill="{AMB}"/>' for x, y in zip(xs, ys))
            + f'<animateTransform attributeName="transform" type="rotate" values="-10 12 44;8 12 44;-10 12 44" {rep("3s")}/></g>')

def ic_arclen():
    pts = [(8 + i * 10, 34 - 18 * math.sin(i / 8 * 2 * math.pi)) for i in range(9)]
    d = " ".join(f"{x:.1f},{y:.1f}" for x, y in pts)
    curve = " ".join(f"{8 + i:.0f},{34 - 18 * math.sin(i / 80 * 2 * math.pi):.1f}" for i in range(81))
    return (f'<polyline points="{curve}" fill="none" stroke="#fff" stroke-opacity=".35" stroke-width="1.4"/><polyline points="{d}" fill="none" stroke="{AMB}" stroke-width="2"/>'
            f'<path d="M18 23.3 H28 V16" fill="none" stroke="{CYN}" stroke-dasharray="2 2"/><text x="92" y="60" font-size="8" fill="{LINE}" text-anchor="end">Σ√(Δx²+Δy²)</text>')

def ic_friction():
    return (f'<g transform="rotate(-30 48 34)"><rect x="22" y="28" width="52" height="12" rx="6" fill="{CYN}"/>'
            + arrow(48, 34, 66, 34, GRN, 1.6) + arrow(48, 34, 48, 6, COR, 3.2) + '</g>'
            f'<text x="8" y="60" font-size="8" fill="{COR}">옆 r배</text><text x="90" y="60" font-size="8" fill="{GRN}" text-anchor="end">앞 1</text>')

def ic_maxcurve():
    r = 10
    v = lambda t: math.cos(t) * (r - 1) * math.sin(t) ** 2 / (math.cos(t) ** 2 + r * math.sin(t) ** 2)
    m = max(v(i / 80 * math.pi / 2) for i in range(81))
    pts = " ".join(f"{8 + i:.0f},{56 - 44 * v(i / 80 * math.pi / 2) / m:.1f}" for i in range(81))
    return (f'<polyline points="{pts}" fill="none" stroke="{CYN}" stroke-width="2"/><line x1="{8 + 35.3 / 90 * 80:.1f}" y1="10" x2="{8 + 35.3 / 90 * 80:.1f}" y2="58" stroke="{AMB}" stroke-dasharray="2 3"/>'
            f'<text x="{12 + 35.3 / 90 * 80:.1f}" y="10" font-size="8" fill="{AMB}">35°</text><circle r="3.4" fill="{AMB}"><animateMotion {rep("3s")} path="M{pts.replace(" ", " L")}"/></circle>')

def ic_curv():
    return (f'<circle cx="48" cy="44" r="22" fill="none" stroke="#fff" stroke-opacity=".3" stroke-dasharray="3 3"/>'
            f'<path d="M26 44 A22 22 0 0 1 70 44" fill="none" stroke="{CYN}" stroke-width="3"><animate attributeName="d" values="M26 44 A22 22 0 0 1 70 44;M20 44 A60 60 0 0 1 76 44;M26 44 A22 22 0 0 1 70 44" {rep("3s")}/></path>'
            f'<line x1="48" y1="44" x2="48" y2="22" stroke="{AMB}"/><text x="52" y="38" font-size="8" fill="{AMB}">R = 1/κ</text>')

def ic_stiff():
    return (f'<path d="M8 28 L88 34 L88 38 L8 52 Z" fill="{CYN}" opacity=".85"/>'
            f'<g><path d="M70 34 Q84 30 88 20" fill="none" stroke="{AMB}" stroke-width="2.4"/><animate attributeName="opacity" values=".2;1;.2" {rep("2s")}/></g>'
            f'<text x="10" y="22" font-size="9" fill="#fff">굵게</text><text x="90" y="60" font-size="9" fill="{AMB}" text-anchor="end">∝ r⁴</text>')

def ic_pcontrol():
    s = f'<line x1="8" y1="14" x2="88" y2="14" stroke="{GRN}" stroke-dasharray="3 3"/>'
    y = 56
    for k in range(7):
        ny = 14 + (y - 14) * .55
        s += f'<line x1="{12 + k * 11}" y1="{y:.1f}" x2="{12 + k * 11}" y2="{ny:.1f}" stroke="{AMB}" stroke-width="2"><animate attributeName="opacity" values="0;0;1;1" keyTimes="0;{k / 9:.2f};{k / 9 + .05:.2f};1" {rep("3.5s")}/></line>'
        y = ny
    return s + f'<text x="88" y="60" font-size="8" fill="{LINE}" text-anchor="end">오차 × (1−k)</text>'

def ic_consensus():
    s = ""
    for i in range(8):
        a = 2 * math.pi * i / 8; x, y = 48 + 22 * math.cos(a), 32 + 22 * math.sin(a)
        b = 2 * math.pi * (i + 1) / 8; s += f'<line x1="{x:.1f}" y1="{y:.1f}" x2="{48 + 22 * math.cos(b):.1f}" y2="{32 + 22 * math.sin(b):.1f}" stroke="{CYN}" stroke-opacity=".5"/>'
        s += f'<circle cx="{x:.1f}" cy="{y:.1f}" r="4" fill="{AMB}"><animate attributeName="r" values="{2 + i % 4 * 1.4:.1f};4;4" {rep("3s")}/></circle>'
    return s

def ic_stagger():
    s = ""
    for i in range(8):
        s += f'<rect x="{10 + i * 10}" y="20" width="6" height="30" rx="3" fill="{CYN}"><animate attributeName="height" values="8;30;8" {rep("2s", f"-{i * .25:.2f}s")}/><animate attributeName="y" values="42;20;42" {rep("2s", f"-{i * .25:.2f}s")}/></rect>'
    return s + f'<text x="48" y="62" font-size="8" fill="{LINE}" text-anchor="middle">45°씩 늦게</text>'

ICONS = {k[3:]: v for k, v in dict(globals()).items() if k.startswith("ic_")}

# ── 도면 짜기 ──────────────────────────────────────────────────────
def josa(name, a="이", b="가"):
    c = name[-1]
    return a if "가" <= c <= "힣" and (ord(c) - 0xAC00) % 28 else b

def label_slots(parts):
    """지시점 x < 430이면 왼쪽 줄(x 175), 아니면 오른쪽 줄(x 770). 같은 줄 안에서는 지시점 y 순서대로 위→아래."""
    left = sorted([i for i, p in enumerate(parts) if p[4][0] < 430], key=lambda i: parts[i][4][1])
    right = sorted([i for i, p in enumerate(parts) if p[4][0] >= 430], key=lambda i: parts[i][4][1])
    pos = {}
    for ids, x, y0, y1 in ((left, 175, 120, 540), (right, 770, 90, 440)):
        n = len(ids)
        for k, i in enumerate(ids):
            pos[i] = (x, round(y0 + (y1 - y0) * (k / (n - 1) if n > 1 else .5)))
    return [pos[i] for i in range(len(parts))]

def person(cast, key):
    v = cast[key]; return v[0], v[1]

def title_block(c, cast):
    x, y, w, h = 610, 474, 330, 112
    d, r, hp = person(cast, c["designer"]), person(cast, c["reviewer"]), person(cast, c["helper"])
    s = f'<g font-size="13" fill="{LINE}"><rect x="{x}" y="{y}" width="{w}" height="{h}" fill="#0a2f52" stroke="{INK}" stroke-width="1.6"/>'
    s += f'<line x1="{x}" y1="{y + 34}" x2="{x + w}" y2="{y + 34}" stroke="{INK}"/><line x1="{x}" y1="{y + 74}" x2="{x + w}" y2="{y + 74}" stroke="{INK}"/><line x1="{x + 165}" y1="{y + 34}" x2="{x + 165}" y2="{y + h}" stroke="{INK}"/>'
    s += f'<text x="{x + 10}" y="{y + 23}" font-size="16" fill="#fff" font-weight="700">{E(c["creature"])} {E(c["code"])} · {E(c["view"])}</text>'
    s += f'<clipPath id="bpC1"><circle cx="{x + 24}" cy="{y + 54}" r="15"/></clipPath><image href="{d[1]}" x="{x + 9}" y="{y + 39}" width="30" height="30" clip-path="url(#bpC1)"/>'
    s += f'<text x="{x + 46}" y="{y + 50}">설계</text><text x="{x + 46}" y="{y + 68}" font-size="17" fill="#fff" font-style="italic" font-family="cursive">{E(d[0])}</text>'
    s += f'<clipPath id="bpC2"><circle cx="{x + 189}" cy="{y + 54}" r="15"/></clipPath><image href="{r[1]}" x="{x + 174}" y="{y + 39}" width="30" height="30" clip-path="url(#bpC2)"/>'
    s += f'<text x="{x + 211}" y="{y + 50}">검토</text><text x="{x + 211}" y="{y + 68}" font-size="17" fill="#fff" font-style="italic" font-family="cursive">{E(r[0])}</text>'
    s += f'<text x="{x + 10}" y="{y + 98}">척도 {E(c["scale"])}</text><text x="{x + 175}" y="{y + 92}">계산 {E(hp[0])}</text><text x="{x + 175}" y="{y + 106}">{E(c["date"])} · 부품 {len(c["parts"])}</text></g>'
    return s

DEFS = ('<defs><pattern id="bpS" width="20" height="20" patternUnits="userSpaceOnUse"><path d="M20 0H0V20" fill="none" stroke="#ffffff" stroke-opacity=".06"/></pattern>'
        '<pattern id="bpL" width="100" height="100" patternUnits="userSpaceOnUse"><rect width="100" height="100" fill="url(#bpS)"/><path d="M100 0H0V100" fill="none" stroke="#ffffff" stroke-opacity=".13"/></pattern>'
        '<radialGradient id="bpGlow"><stop offset="0" stop-color="#ffffff" stop-opacity=".9"/><stop offset=".35" stop-color="#9fe0ff" stop-opacity=".5"/><stop offset="1" stop-color="#9fe0ff" stop-opacity="0"/></radialGradient>'
        '<radialGradient id="bpWarm"><stop offset="0" stop-color="#fff6c8" stop-opacity="1"/><stop offset=".4" stop-color="#f2b155" stop-opacity=".7"/><stop offset="1" stop-color="#f2b155" stop-opacity="0"/></radialGradient>'
        '<filter id="bpGoo"><feGaussianBlur stdDeviation="9"/><feColorMatrix values="1 0 0 0 0 0 1 0 0 0 0 0 1 0 0 0 0 0 22 -9"/></filter></defs>')

def blueprint(c, cast, drawing):
    s = f'<rect width="960" height="600" fill="{BG}"/><rect width="960" height="600" fill="url(#bpL)"/><rect x="10" y="10" width="940" height="580" fill="none" stroke="{INK}" stroke-width="2"/><rect x="16" y="16" width="928" height="568" fill="none" stroke="{INK}" stroke-opacity=".4"/>'
    s += f'<text x="30" y="44" font-size="20" fill="#fff" font-weight="700">{E(c["creature"])} 설계도</text><text x="30" y="64" font-size="13" fill="{LINE}">도면 번호 {E(c["code"])} · {E(c["view"])}</text>'
    s += drawing()
    slots = c.get("labels") or label_slots(c["parts"])
    for k, (part, (lx, ly)) in enumerate(zip(c["parts"], slots), 1):
        name, (px, py) = part[0], part[4]
        s += (f'<a href="#part-{k}"><line x1="{px}" y1="{py}" x2="{lx}" y2="{ly}" stroke="{AMB}" stroke-width="1.4"/><circle cx="{px}" cy="{py}" r="4" fill="{AMB}"/>'
              f'<circle cx="{lx}" cy="{ly}" r="15" fill="{BG}" stroke="{AMB}" stroke-width="2"/><text x="{lx}" y="{ly + 5}" font-size="15" fill="#fff" text-anchor="middle" font-weight="700">{k}</text>'
              f'<text x="{lx + (21 if lx > 420 else -21)}" y="{ly + 5}" font-size="15" fill="#fff" text-anchor="{"start" if lx > 420 else "end"}">{E(name)}</text></a>')
    s += title_block(c, cast)
    return f'<svg class="bp-draw" viewBox="0 0 960 600" role="img" aria-label="{E(c["creature"])} 설계도: 부품 {len(c["parts"])}개와 치수, 설계자 서명란">{DEFS}{s}</svg>'

def cards(c):
    out = []
    for k, (name, formula, easy, icon, _pt) in enumerate(c["parts"], 1):
        out.append(f'''<a class="bp-card" id="part-{k}" href="ch{k:02d}.html"><svg viewBox="0 0 96 64" aria-hidden="true"><rect width="96" height="64" rx="8" fill="{BG}"/>{ICONS[icon]()}</svg>
<div><span class="bp-no">{k}</span><b>{E(name)}</b><code>{E(formula)}</code><small>{E(easy)} · {k}장 →</small></div></a>''')
    return "\n".join(out)

def section(c, cast, drawing):
    d = person(cast, c["designer"])
    return f'''<!--BP-->
  <h2 id="blueprint">{E(c["creature"])} 설계도 — {E(d[0])}{josa(d[0])} 그렸습니다</h2>
  <div class="bp-sign"><img src="{d[1]}" alt="{E(d[0])}" width="40" height="40"><p>{E(c["note"])}</p></div>
  <div class="bp-wrap">{blueprint(c, cast, drawing)}</div>
  <p class="bp-swipe">← 폰에서는 도면을 옆으로 밀어 보세요 →</p>
  <h3 class="bp-h">부품별 수학 원리</h3>
  <div class="bp-cards">
{cards(c)}
  </div>
<!--/BP-->'''

CSS = '''<!--BPCSS--><style>
  .bp-sign { display:flex; gap:10px; align-items:center; margin:-2px 0 10px; } .bp-sign img { width:40px; height:40px; border-radius:50%; border:2px solid var(--line); object-fit:cover; }
  .bp-sign p { margin:0; font-size:13.5px; color:var(--sub); line-height:1.5; }
  .bp-wrap { overflow-x:auto; border-radius:14px; border:1px solid #0d3b66; background:#0d3b66; }
  .bp-draw { display:block; width:100%; min-width:900px; height:auto; font-family:'Noto Sans KR','Apple SD Gothic Neo','Malgun Gothic',sans-serif; }
  .bp-draw a:hover circle { fill:#f2b155; }
  .bp-swipe { display:none; font-size:12px; color:var(--sub); text-align:center; margin:6px 0 0; }
  @media (max-width:700px){ .bp-swipe { display:block; } }
  .bp-h { font-size:16px; margin:20px 0 10px; }
  .bp-cards { display:grid; grid-template-columns:repeat(4,minmax(0,1fr)); gap:12px; }
  @media (max-width:760px){ .bp-cards { grid-template-columns:repeat(2,minmax(0,1fr)); } }
  .bp-card { display:flex; flex-direction:column; gap:8px; border:1px solid var(--line); border-radius:12px; padding:10px; color:inherit; text-decoration:none; background:#fff; scroll-margin-top:20px; }
  .bp-card:target { border-color:#f2b155; box-shadow:0 0 0 3px #fdeedb; }
  .bp-card svg { width:100%; height:auto; display:block; border-radius:8px; }
  .bp-card div { display:flex; flex-direction:column; gap:3px; }
  .bp-no { align-self:flex-start; background:#0d3b66; color:#fff; border-radius:999px; font-size:11px; font-weight:700; padding:1px 8px; }
  .bp-card b { font-size:14px; } .bp-card code { font-size:11.5px; color:#2f6f9f; background:#eef5fb; border-radius:6px; padding:3px 6px; white-space:normal; }
  .bp-card small { font-size:12px; color:var(--sub); line-height:1.45; }
</style><!--/BPCSS-->'''

JS = '''<!--BPJS--><script>if (matchMedia('(prefers-reduced-motion: reduce)').matches) document.querySelectorAll('.bp-draw, .bp-card svg').forEach(s => s.pauseAnimations && s.pauseAnimations());
document.querySelectorAll('.bp-wrap').forEach(w => { w.scrollLeft = (w.scrollWidth - w.clientWidth) / 2; });  // 폰: 도면 가운데(생물 그림)부터 보이게</script><!--/BPJS-->'''

def _load(name, path):
    spec = importlib.util.spec_from_file_location(name, path); m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m

def inject(root=ROOT):
    here = os.path.join(root, "build")
    if here not in sys.path: sys.path.insert(0, here)
    conf = _load("blueprint_conf", os.path.join(here, "blueprint_conf.py"))
    cast = _load("chapters_for_bp", os.path.join(here, "chapters.py")).CAST
    p = os.path.join(root, "index.html"); s = open(p, encoding="utf-8").read()
    if "<!--BP-->" not in s:   # 처음 한 번: 목차 바로 앞에 자리를 만든다
        s = s.replace("<!--TOC-->", "<!--BP--><!--/BP-->\n<!--TOC-->", 1) if "<!--TOC-->" in s else s.replace('<h2 id="toc"', '<!--BP--><!--/BP-->\n\n  <h2 id="toc"', 1)
    s = re.sub(r"<!--BP-->.*?<!--/BP-->", lambda m: section(conf.CONF, cast, conf.drawing), s, flags=re.S)
    s = re.sub(r"<!--BPCSS-->.*?<!--/BPCSS-->\n?", "", s, flags=re.S)
    s = re.sub(r"<!--BPJS-->.*?<!--/BPJS-->\n?", "", s, flags=re.S)
    s = s.replace("</head>", CSS + "\n</head>", 1).replace("</body>", JS + "\n</body>", 1)
    open(p, "w", encoding="utf-8").write(s)
    print("index.html 설계도 + 부품", len(conf.CONF["parts"]))

if __name__ == "__main__":
    inject()
