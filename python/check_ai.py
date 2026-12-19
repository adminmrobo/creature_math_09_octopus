# -*- coding: utf-8 -*-
"""AI가 만든 코드 검사기 — 장 페이지의 프롬프트로 AI가 만든 코드를 실행해, 출력 숫자가 기준값과 맞는지 확인합니다.

사용법:
    python check_ai.py ch05 ai_control.py

- AI 코드를 따로 만든 빈 폴더에서 실행하고(최대 120초), 화면에 찍힌 숫자를 모읍니다.
- 기준값(이 저장소의 python/ch0N_*.py가 낸 값)이 출력에 있는지 허용 오차 안에서 찾습니다.
- '흔한 실수 신호'에 해당하는 숫자가 보이면 따로 알려 줍니다.
- 결과는 판정을 돕는 참고입니다. 출력 형식이 다르면 숫자를 못 찾을 수 있으니, 이상하면 출력을 직접 읽어 보세요.
"""
import os, re, shutil, subprocess, sys, tempfile

# 장별 기준값: (설명, 값, 허용 오차)
EXPECT = {
    "ch01": [("9도 끝 x", 0.585, 0.001), ("9도 끝 y", 0.685, 0.001), ("첫 마디 끝 x", 0.0988, 0.0002), ("둘째 마디 끝 y", 0.0465, 0.0002), ("마디 20개 끝 x", 0.611, 0.001)],
    "ch02": [("곡률 κ", 1.5708, 0.0005), ("반지름 / 끝 좌표", 0.637, 0.001), ("κ=π 반지름", 0.318, 0.001), ("마디 5개 차이", 0.1416, 0.0005), ("마디 100개 차이", 0.0071, 0.0003)],
    "ch03": [("굽은 곳 자리", 0.30, 0.005), ("끝까지 가는 시간", 2.0, 0.01), ("s=0.1 곡률", 0.37, 0.01), ("s=0.3 곡률", 6.00, 0.01), ("다 펴진 끝 x", 1.005, 0.003)],
    "ch04": [("r=0.65의 1/r⁴", 5.6, 0.05), ("r=0.3의 1/r⁴", 123.5, 0.1), ("네제곱 돈 각도(도)", 595, 2), ("제곱 돈 각도(도)", 115, 2), ("굵기 같음 돈 각도(도)", 34, 1)],
    "ch05": [("k=0.2 1번 뒤", 12.0, 0.05), ("k=0.2 10번 뒤", 53.56, 0.01), ("남은 오차", 6.44, 0.01), ("k=2.1 10번 뒤", -95.62, 0.01), ("0.8¹⁰", 0.107, 0.001), ("1%까지 횟수", 20.6, 0.05)],
    "ch06": [("처음 평균", 10.0, 0.01), ("처음 차이", 80, 0.01), ("10번 뒤 차이", 8.21, 0.01), ("1도 아래 횟수", 24, 0), ("느린 몫", 0.8536, 0.0002), ("ε=0.6 1번 팔", -16, 0.01)],
    "ch07": [("45도 합 최소", 2.414, 0.002), ("45도 합 최대", 2.613, 0.002), ("0도 합 최대", 8.0, 0.002), ("360 ÷ 8", 45, 0), ("미는 시간(초)", 1.0, 0.01)],
}
# 흔한 실수 신호: (설명, 판정 함수(숫자 목록) → 참이면 경고)
near = lambda xs, v, t: any(abs(x - v) <= t for x in xs)
FLAGS = {
    "ch01": [("끝이 (0.988, 0.156) → 각도를 누적하지 않았을 수 있음", lambda xs: near(xs, 0.988, 0.001) and near(xs, 0.156, 0.001) and not near(xs, 0.685, 0.001))],
    "ch02": [("κ가 90 → 도를 라디안으로 바꾸지 않았을 수 있음", lambda xs: near(xs, 90, 0.01) and not near(xs, 1.5708, 0.0005))],
    "ch03": [("다 펴진 끝이 (1, 0)에서 멀다 → 굽은 곳 조건이 뒤집혔을 수 있음", lambda xs: not near(xs, 1.005, 0.01))],
    "ch04": [("돈 각도가 115도뿐 → 네제곱 대신 제곱(r²)을 썼을 수 있음", lambda xs: near(xs, 115, 2) and not near(xs, 595, 2))],
    "ch05": [("1번 뒤 −12도 → 오차를 '각도 − 목표'로 써서 부호가 뒤집혔을 수 있음", lambda xs: near(xs, -12.0, 0.05) and not near(xs, 12.0, 0.05))],
    "ch06": [("1번 뒤 8번 팔이 20이 아닐 수 있음 → 고리로 잇지 않았거나 차례로 바꿨을 수 있음 (10번 뒤 차이 8.21이 없음)", lambda xs: not near(xs, 8.21, 0.01))],
    "ch07": [("합 최소·최대가 0 근처뿐 → 음수 힘까지 더했을 수 있음", lambda xs: not near(xs, 2.414, 0.002) and near(xs, 0.0, 0.001))],
}

def numbers(text):
    return [float(m) for m in re.findall(r"-?\d+(?:\.\d+)?", text.replace(",", ""))]

def main():
    if len(sys.argv) != 3 or sys.argv[1] not in EXPECT:
        print(__doc__); print("장 이름:", ", ".join(EXPECT)); sys.exit(1)
    ch, code = sys.argv[1], os.path.abspath(sys.argv[2])
    d = tempfile.mkdtemp(); shutil.copy(code, d)
    try:
        r = subprocess.run([sys.executable, os.path.basename(code)], cwd=d, capture_output=True, text=True, timeout=120)
    except subprocess.TimeoutExpired:
        print("✗ 120초 안에 끝나지 않았습니다. 그래프 창(plt.show)을 띄우는 코드라면 닫거나 저장만 하게 바꿔 보세요."); sys.exit(2)
    out = r.stdout
    print("── AI 코드 출력 ──────────────"); print(out.strip() or "(출력 없음)")
    if r.returncode:
        print("── 오류 ──"); print(r.stderr.strip()[-800:])
    xs = numbers(out)
    print("── 기준값 대조 ──────────────")
    ok = 0
    for label, val, tol in EXPECT[ch]:
        hit = any(abs(x - val) <= tol + 1e-12 for x in xs)
        ok += hit
        print(f"{'✓' if hit else '✗'} {label}: 기준 {val}" + ("" if hit else "  ← 출력에서 찾지 못함"))
    for label, f in FLAGS.get(ch, []):
        if f(xs): print("⚠", label)
    print(f"── {ok}/{len(EXPECT[ch])} 일치 ──")
    print("숫자가 다르면 장 페이지의 'AI 판단 코너'에서 무엇을 빼먹었는지 찾아보세요.")

if __name__ == "__main__":
    main()
