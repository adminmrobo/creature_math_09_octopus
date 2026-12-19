# 5장 비례 제어 — 목표와의 차이(오차)의 k배만큼씩 고친다. 오차는 매번 (1 − k)배가 된다.
# 실행: python ch05_control.py  →  ch05_control.png
import numpy as np
import matplotlib.pyplot as plt

target, start = 60.0, 0.0                       # 팔 밑동 각도: 0도에서 60도(먹이 방향)로
def run(k, n=30):
    a, out = start, [start]
    for _ in range(n):
        a = a + k * (target - a)
        out.append(a)
    return np.array(out)

for k in (0.2, 0.5, 1.0, 1.8, 2.1):
    a = run(k)
    print(f"k = {k}: 1번 뒤 {a[1]:.1f}도, 10번 뒤 {a[10]:.2f}도, 남은 오차 {abs(target - a[10]):.2f}도 (곱해지는 수 1 − k = {1-k:+.1f})")
print(f"k = 0.2일 때 10번 뒤 남은 오차 비율 0.8¹⁰ = {0.8**10:.3f}")
n = np.log(0.01) / np.log(0.8)
print(f"오차를 1%까지 줄이려면 n = log 0.01 ÷ log 0.8 = {n:.1f} → {int(np.ceil(n))}번")

fig, ax = plt.subplots(figsize=(7, 4.2), dpi=110)
for k, c in ((0.2, "#2f7fb8"), (0.5, "#2e9d6a"), (1.0, "#5b6878"), (1.8, "#e0952f"), (2.1, "#e2577f")):
    ax.plot(run(k, 20), "-o", ms=3, color=c, label=f"k = {k}")
ax.axhline(target, color="k", ls=":", lw=1)
ax.set_ylim(-60, 180); ax.set_xlabel("step"); ax.set_ylabel("arm angle (deg)"); ax.legend(fontsize=8)
ax.set_title("Fix k x error each step: too small = slow, too big = shakes")
plt.tight_layout(); plt.savefig("ch05_control.png")
