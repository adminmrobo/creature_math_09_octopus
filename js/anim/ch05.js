// 5장 실험: 비례 제어 — 오차의 k배만큼씩 고쳐 먹이 쪽으로 팔 돌리기
import { panel, loop, C, label } from '../chapter.js';
import { pStep, arcTip } from '../octopus-core.js';
import { frame, drawArm, head, grid, spark, draggable } from './common.js';
export function mount(root) {
  const p = panel(root, { w: 880, h: 420, sliders: [
    { key: 'k', label: '고치는 몫 k', min: 0.05, max: 2.3, step: 0.05, value: 0.2 },
  ], toggles: [] });
  const g = p.g, F = frame(220, 230, 150);
  const food = [{ x: 0.6, y: 1.039 }];   // 60도 방향
  let ang, steps, hist, acc;
  const reset = () => { ang = 0; steps = 0; hist = [60]; acc = 0; };
  reset(); p.st.onReset = reset;
  const target = () => Math.atan2(food[0].y, food[0].x) * 180 / Math.PI;
  draggable(p.cv, 880, 420, food, F, () => { steps = 0; hist = [Math.abs(target() - ang)]; });
  loop(p, dt => {
    acc += dt;
    if (acc >= 0.35) { acc = 0; ang = pStep(ang, target(), p.val.k); steps++; hist.push(Math.abs(target() - ang)); if (hist.length > 40) hist.shift(); if (Math.abs(ang) > 720) ang = Math.sign(ang) * 720; }
  }, () => {
    grid(g, F, 880, 420, 0.5);
    const tg = target(), a = ang * Math.PI / 180, pts = [];
    for (let i = 0; i <= 40; i++) { const [x, y] = arcTip(0.25, 1.25 * i / 40); pts.push([x * Math.cos(a) - y * Math.sin(a), x * Math.sin(a) + y * Math.cos(a)]); }
    g.strokeStyle = 'rgba(123,224,168,.5)'; g.setLineDash([5, 5]); g.beginPath(); g.moveTo(F.X(0), F.Y(0)); g.lineTo(F.X(food[0].x * 1.6), F.Y(food[0].y * 1.6)); g.stroke(); g.setLineDash([]);
    g.fillStyle = C.green; g.beginPath(); g.arc(F.X(food[0].x), F.Y(food[0].y), 11, 0, 7); g.fill();
    label(g, '먹이 (끌어 옮기기)', F.X(food[0].x) + 14, F.Y(food[0].y) - 10, C.green, 13);
    head(g, F, 0, 0, 36);
    drawArm(g, F, pts, { w0: 18, w1: 6 });
    const err = tg - ang;
    spark(g, 520, 40, 330, 170, [{ data: hist, col: C.coral }], { min: 0, max: Math.max(60, ...hist), title: '남은 오차(도)  · 한 칸 = 한 번 고침' });
    label(g, `오차가 매번 (1 − k) = ${(1 - p.val.k).toFixed(2)}배`, 520, 250, Math.abs(1 - p.val.k) < 1 ? C.amber : C.coral, 16);
    label(g, Math.abs(1 - p.val.k) < 1 ? (p.val.k > 1 ? '목표를 넘었다 돌아왔다 하며 줄어듦' : '한쪽에서 차츰 다가감') : '오차가 커짐 — 팔이 덜덜 떨며 멀어짐', 520, 276, C.text, 13);
    p.read.textContent = `${steps}번 고침 · 팔 각도 ${ang.toFixed(1)}도 · 목표 ${tg.toFixed(1)}도 · 남은 오차 ${err.toFixed(2)}도\n새 각도 = 각도 + ${p.val.k.toFixed(2)} × (목표 − 각도)`;
  });
}
