# 6장 분산 제어 — 여덟 팔이 양옆 팔과만 이야기해 갈 방향을 맞춘다. 새 값 = 내 값 + ε × (이웃과의 차이 합).
# 합(평균)은 그대로이고 차이만 줄어든다.
# 실행: python ch06_consensus.py  →  ch06_consensus.png
import numpy as np
import matplotlib.pyplot as plt

h0 = np.array([80, 0, 0, 0, 0, 0, 0, 0], float)  # 1번 팔만 먹이를 느낌(80도), 나머지는 0도
eps = 0.25
def step(h, e=eps):
    return h + e * (np.roll(h, 1) - h + np.roll(h, -1) - h)   # 양옆 이웃 (원형으로 이어짐)

h, hist = h0.copy(), [h0.copy()]
for _ in range(40):
    h = step(h); hist.append(h.copy())
hist = np.array(hist)
print(f"처음 평균 {h0.mean():.1f}도, 처음 차이(최대 − 최소) {np.ptp(h0):.0f}도")
print("1번 뒤:", " ".join(f"{x:.0f}" for x in hist[1]))
print(f"10번 뒤 평균 {hist[10].mean():.1f}도, 차이 {np.ptp(hist[10]):.2f}도")
n1 = next(i for i, x in enumerate(hist) if np.ptp(x) < 1)
print(f"차이가 1도 아래로: {n1}번")
lam = 1 - 2 * eps * (1 - np.cos(2 * np.pi / 8))
print(f"가장 느리게 줄어드는 몫: 1 − 2ε(1 − cos 45°) = {lam:.4f}")
hb = step(h0, 0.6)
print(f"(실수) ε = 0.6이면 1번 뒤 1번 팔 {hb[0]:.0f}도 → 거꾸로 튐, 이웃 {hb[1]:.0f}도")
print(f"중앙 뇌가 모든 마디를 정하면 한 번에 8 × 24 = {8*24}개 각도, 팔끼리 이야기하면 팔마다 2개")

fig, ax = plt.subplots(figsize=(7, 4.2), dpi=110)
cols = plt.cm.viridis(np.linspace(0, 1, 8))
for i in range(8): ax.plot(hist[:, i], color=cols[i], label=f"arm {i+1}")
ax.axhline(h0.mean(), color="k", ls=":", lw=1, label="average 10")
ax.set_xlabel("round"); ax.set_ylabel("heading (deg)"); ax.legend(fontsize=7, ncol=3)
ax.set_title("Each arm talks only to its two neighbours")
plt.tight_layout(); plt.savefig("ch06_consensus.png")
