# 1장 마디 잇기 — 팔을 짧은 마디로 나누고, 각도를 차례로 '더해 가며' 마디를 이어 끝 위치를 구한다.
# 실행: python ch01_segments.py  →  ch01_segments.png
import numpy as np
import matplotlib.pyplot as plt

def arm(n=10, L=1.0, bend_deg=9.0, accumulate=True):
    ds = L / n
    x, y, th = [0.0], [0.0], 0.0
    for k in range(n):
        if accumulate:
            th += np.radians(bend_deg)          # 앞 마디의 방향 + 이 마디에서 꺾은 만큼
        else:
            th = np.radians(bend_deg)           # (실수) 마디마다 같은 방향
        x.append(x[-1] + ds * np.cos(th)); y.append(y[-1] + ds * np.sin(th))
    return np.array(x), np.array(y), np.degrees(th)

for b in (0, 9):
    x, y, th = arm(bend_deg=b)
    print(f"마디 10개, 마디마다 {b}도: 끝 방향 {th:.0f}도, 끝 위치 ({x[-1]:.3f}, {y[-1]:.3f})")
x, y, _ = arm(bend_deg=9)
print(f"첫 마디 끝 ({x[1]:.4f}, {y[1]:.4f}), 둘째 마디 끝 ({x[2]:.4f}, {y[2]:.4f})")
xw, yw, thw = arm(bend_deg=9, accumulate=False)
print(f"(실수) 각도를 더하지 않으면: 끝 위치 ({xw[-1]:.3f}, {yw[-1]:.3f}) — 휘지 않고 9도 기운 막대")
x20, y20, _ = arm(n=20, bend_deg=4.5)
print(f"마디 20개, 마디마다 4.5도: 끝 위치 ({x20[-1]:.3f}, {y20[-1]:.3f})")

fig, ax = plt.subplots(figsize=(6, 5), dpi=110)
for (xx, yy), c, lab in (((x, y), "#e2577f", "add angles (correct)"), ((xw, yw), "#5b6878", "same angle each (mistake)"), ((x20, y20), "#2f7fb8", "20 segments x 4.5 deg")):
    ax.plot(xx, yy, "-o", color=c, ms=3, label=lab)
ax.set_aspect("equal"); ax.grid(alpha=.3); ax.legend(fontsize=8)
ax.set_title("Octopus arm as chained segments (10 x 9 deg = 90 deg)")
ax.set_xlabel("x"); ax.set_ylabel("y")
plt.tight_layout(); plt.savefig("ch01_segments.png")
