# 3장 굽힘 파도 — 문어는 팔을 뻗을 때 '굽은 곳' 하나를 밑동에서 끝으로 밀어 보낸다. 굽은 곳의 자리 = 빠르기 × 시간.
# 실행: python ch03_wave.py  →  ch03_wave.png
import numpy as np
import matplotlib.pyplot as plt

L, v, w, k0 = 1.0, 0.5, 0.12, 6.0              # 팔 길이, 굽은 곳 빠르기(1초에), 굽은 곳 폭, 굽은 곳 세기
curl = 2 * np.pi                               # 처음엔 돌돌 말려 있음(곡률 2π)

def kappa(s, t):
    front = v * t
    rolled = np.where(s > front, curl, 0.0)                      # 굽은 곳이 지나간 뒤는 곧게 펴짐
    bump = k0 * np.exp(-((s - front) / w) ** 2)                  # 굽은 곳 하나 (종 모양)
    return rolled + bump

def shape(t, n=200):
    s = np.linspace(0, L, n); ds = s[1] - s[0]
    th = np.cumsum(kappa(s, t)) * ds
    return np.cumsum(np.cos(th)) * ds, np.cumsum(np.sin(th)) * ds

print(f"굽은 곳의 자리 s = v × t, v = {v}: t = 0.6초 → s = {v*0.6:.2f}")
print(f"끝까지 가는 시간 = 길이 ÷ 빠르기 = {L}/{v} = {L/v:.1f}초")
print(f"t = 0.6초: s = 0.1 곡률 {kappa(np.array([0.1]), 0.6)[0]:.2f}(펴짐), s = 0.3 곡률 {kappa(np.array([0.3]), 0.6)[0]:.2f}(굽은 곳), s = 0.8 곡률 {kappa(np.array([0.8]), 0.6)[0]:.2f}(아직 말림)")
x, y = shape(L / v + 0.3)
print(f"다 펴진 뒤 끝 위치 ({x[-1]:.3f}, {y[-1]:.3f})")
print(f"조절할 값: 마디마다 각도 200개 대신 '빠르기 하나' (v = {v})")

fig, ax = plt.subplots(figsize=(7, 4.6), dpi=110)
for t, c in zip((0, 0.5, 1.0, 1.5, 2.3), ("#c7a6ff", "#8a6fd1", "#2f7fb8", "#e0952f", "#e2577f")):
    x, y = shape(t); ax.plot(x, y, color=c, lw=2.5, label=f"t = {t} s (bend at s = {min(v*t, 1):.2f})")
ax.set_aspect("equal"); ax.grid(alpha=.3); ax.legend(fontsize=8)
ax.set_title("A bend travels from base to tip: the arm unrolls")
plt.tight_layout(); plt.savefig("ch03_wave.png")
