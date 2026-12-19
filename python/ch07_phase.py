# 7장 여덟 팔의 박자 — 팔마다 박자를 360 ÷ 8 = 45도씩 늦추면, 미는 팔의 수와 힘의 합이 늘 고르다.
# 실행: python ch07_phase.py  →  ch07_phase.png
import numpy as np
import matplotlib.pyplot as plt

N, T = 8, 2.0                                     # 팔 8개, 한 박자 2초
def forces(t, lag_deg):
    ph = np.radians(lag_deg) * np.arange(N)
    return np.sin(2 * np.pi * t / T - ph)

t = np.linspace(0, 4, 801)
for lag in (45, 0):
    F = np.array([forces(x, lag) for x in t])
    push = np.clip(F, 0, None).sum(1)             # 미는 힘(양수)만 더함
    count = (F > 1e-9).sum(1)
    print(f"늦춤 {lag}도: 미는 힘 합 최소 {push.min():.3f}, 최대 {push.max():.3f}, 미는 팔 수 {count.min()}~{count.max()}개")
print(f"360 ÷ 8 = {360/N:.0f}도, 앞뒤 흔들림(모든 팔 힘의 합) 최대 {np.abs(np.array([forces(x,45) for x in t]).sum(1)).max():.6f}")
print(f"한 박자 동안 팔 하나가 미는 시간 = {T/2:.1f}초 (반 박자)")

fig, (a1, a2) = plt.subplots(1, 2, figsize=(10, 4), dpi=110)
for ax, lag in ((a1, 45), (a2, 0)):
    F = np.array([forces(x, lag) for x in t])
    ax.plot(t, np.clip(F, 0, None).sum(1), color="#e2577f", lw=2.5, label="total push")
    ax.plot(t, F[:, 0], color="#5b6878", lw=1, label="arm 1")
    ax.set_ylim(-1.2, 8.5); ax.set_xlabel("time (s)"); ax.legend(fontsize=8)
a1.set_title("45 deg apart: push stays smooth"); a2.set_title("All together: push, stop, push")
plt.tight_layout(); plt.savefig("ch07_phase.png")
