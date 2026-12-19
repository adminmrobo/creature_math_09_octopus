# 2장 곡률 — 얼마나 휘었나 = 길이 1만큼 갈 때 방향이 바뀌는 양. 곡률 κ가 일정하면 반지름 1/κ인 원의 일부가 된다.
# 실행: python ch02_curvature.py  →  ch02_curvature.png
import numpy as np
import matplotlib.pyplot as plt

def arc_tip(kappa, L=1.0):
    if abs(kappa) < 1e-12: return L, 0.0
    return np.sin(kappa * L) / kappa, (1 - np.cos(kappa * L)) / kappa

k = np.radians(9) / 0.1                       # 마디 0.1마다 9도
print(f"곡률 κ = 9도 ÷ 0.1 = {k:.4f} (라디안/길이), 반지름 1/κ = {1/k:.3f}")
tx, ty = arc_tip(k)
print(f"곡률이 일정한 팔(길이 1)의 끝: ({tx:.3f}, {ty:.3f})")
for kk in (np.pi, 2 * np.pi):
    tx2, ty2 = arc_tip(kk)
    print(f"κ = {kk:.3f}: 반지름 {1/kk:.3f}, 끝 ({tx2:.3f}, {ty2:.3f})")
print(f"(실수) 도 단위 90을 그대로 쓰면 κ = 90 → 반지름 {1/90:.4f}: 팔이 작은 점 안에서 14바퀴 돌아버림 ({90/(2*np.pi):.1f}바퀴)")

# 마디 수를 늘리면 1장의 마디 팔이 원호에 가까워진다
for n in (5, 10, 100):
    th = np.cumsum(np.full(n, k / n))          # 길이 1/n 마디마다 κ/n 씩 꺾기
    x, y = np.sum(np.cos(th)) / n, np.sum(np.sin(th)) / n
    print(f"마디 {n}개로 이으면 끝 ({x:.4f}, {y:.4f}), 원호와의 차이 {np.hypot(x - tx, y - ty):.4f}")

fig, ax = plt.subplots(figsize=(6, 5), dpi=110)
s = np.linspace(0, 1, 200)
for kk, c in ((np.pi / 2, "#e2577f"), (np.pi, "#e0952f"), (2 * np.pi, "#2f7fb8"), (0.5, "#5b6878")):
    ax.plot(np.sin(kk * s) / kk, (1 - np.cos(kk * s)) / kk, color=c, lw=2.5, label=f"kappa = {kk:.2f}, R = {1/kk:.2f}")
ax.set_aspect("equal"); ax.grid(alpha=.3); ax.legend(fontsize=8)
ax.set_title("Same length 1, different curvature")
plt.tight_layout(); plt.savefig("ch02_curvature.png")
