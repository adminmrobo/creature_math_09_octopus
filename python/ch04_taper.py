# 4장 가는 끝이 더 휜다 — 둥근 막대가 휘기 어려운 정도(굽힘 강성)는 굵기(반지름)의 네제곱에 비례한다.
# 같은 힘이면 곡률 κ ∝ 1 / r⁴ → 끝으로 갈수록 가늘어지는 문어 팔은 끝이 돌돌 말린다.
# 실행: python ch04_taper.py  →  ch04_taper.png
import numpy as np
import matplotlib.pyplot as plt

def radius(s, taper=0.7): return 1 - taper * s          # 밑동 1 → 끝 0.3

for r in (0.65, 0.5, 0.3):
    print(f"반지름 {r} (밑동의 {r}배): 휘기 쉬움 1/r⁴ = {1/r**4:.1f}배,  (실수) 1/r² 이면 {1/r**2:.1f}배")
s = np.linspace(0, 1, 400); ds = s[1] - s[0]
k_base = 0.6                                              # 밑동 곡률
for name, gain in (("네제곱", 1 / radius(s) ** 4), ("제곱(실수)", 1 / radius(s) ** 2), ("굵기 같음", np.ones_like(s))):
    th = np.cumsum(k_base * gain) * ds
    x, y = np.cumsum(np.cos(th)) * ds, np.cumsum(np.sin(th)) * ds
    print(f"{name}: 끝까지 꺾인 각도 {np.degrees(th[-1]):.0f}도 ({th[-1]/(2*np.pi):.2f}바퀴), 끝 위치 ({x[-1]:.3f}, {y[-1]:.3f})")

fig, (a1, a2) = plt.subplots(1, 2, figsize=(10, 4.2), dpi=110)
for name, p, c in (("1/r^4 (real)", 4, "#e2577f"), ("1/r^2 (mistake)", 2, "#e0952f"), ("same thickness", 0, "#5b6878")):
    gain = 1 / radius(s) ** p
    a1.plot(s, k_base * gain, color=c, label=name)
    th = np.cumsum(k_base * gain) * ds
    a2.plot(np.cumsum(np.cos(th)) * ds, np.cumsum(np.sin(th)) * ds, color=c, lw=2.5, label=name)
a1.set_yscale("log"); a1.set_xlabel("position along arm s (0 = base, 1 = tip)"); a1.set_ylabel("curvature (log)"); a1.legend(fontsize=8)
a1.set_title("Thin tip bends 123x more")
a2.set_aspect("equal"); a2.legend(fontsize=8); a2.set_title("Same push, tapered arm curls at the tip")
plt.tight_layout(); plt.savefig("ch04_taper.png")
