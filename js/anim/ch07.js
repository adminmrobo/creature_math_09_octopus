// 7장 실험: 여덟 팔의 박자 — 팔마다 45도씩 늦추면 미는 힘이 고르다
import { panel, loop, C, label } from '../chapter.js';
import { gaitForce, totalPush, MEAN_PUSH } from '../octopus-core.js';
import { frame, spark } from './common.js';
export function mount(root) {
  const p = panel(root, { w: 880, h: 420, sliders: [
    { key: 'lag', label: '팔마다 박자 늦춤 (도)', min: 0, max: 90, step: 1, value: 45, dp: 0 },
    { key: 'beat', label: '한 박자 (초)', min: 0.8, max: 4, step: 0.1, value: 2, dp: 1 },
  ], toggles: [] });
  const g = p.g, F = frame(220, 210, 1);
  let x = 0, hist = [];
  p.st.onReset = () => { x = 0; hist = []; };
  loop(p, dt => {
    const tp = totalPush(p.st.t, p.val.lag, p.val.beat);
    x += tp.push / MEAN_PUSH * 30 * dt; if (x > 200) x -= 400;
    hist.push(tp.push); if (hist.length > 240) hist.shift();
  }, () => {
    g.fillStyle = C.bg; g.fillRect(0, 0, 880, 420);
    const tp = totalPush(p.st.t, p.val.lag, p.val.beat), cx = 220 + x * 0.6 * 0, cy = 200;
    // 위에서 본 문어: 미는 팔은 분홍, 쉬는 팔은 회색
    for (let i = 0; i < 8; i++) {
      const f = gaitForce(p.st.t, i, p.val.lag, p.val.beat), base = i * Math.PI / 4 + Math.PI / 8, a = base + 0.28 * f;
      const L = 120 - (f < 0 ? 18 * -f : 0);
      g.strokeStyle = f > 0 ? C.coral : 'rgba(200,210,220,.45)'; g.lineWidth = f > 0 ? 14 : 10; g.lineCap = 'round';
      g.beginPath(); g.moveTo(cx, cy); g.quadraticCurveTo(cx + Math.cos(a - 0.3) * L * 0.6, cy + Math.sin(a - 0.3) * L * 0.6, cx + Math.cos(a) * L, cy + Math.sin(a) * L); g.stroke();
      label(g, `${i + 1}`, cx + Math.cos(base) * 140, cy + Math.sin(base) * 140 + 5, C.sub, 12, 'center');
    }
    g.lineCap = 'butt'; g.lineWidth = 1;
    const bob = (tp.push / MEAN_PUSH - 1) * 8;
    g.fillStyle = '#ff8a6b'; g.beginPath(); g.arc(cx, cy, 38 + bob, 0, 7); g.fill();
    // 속도 막대: 미는 힘 합에 비례
    g.fillStyle = C.amber; g.fillRect(40, 380, tp.push / 8 * 340, 12);
    g.strokeStyle = 'rgba(255,255,255,.3)'; g.strokeRect(40, 380, 340, 12);
    label(g, `나아가는 빠르기 ∝ 미는 힘 합 ${tp.push.toFixed(2)}`, 40, 372, C.text, 13);
    spark(g, 470, 40, 380, 200, [{ data: hist, col: C.coral }], { min: 0, max: 8, title: '미는 힘의 합 (최근 8초)', marks: [[MEAN_PUSH, C.amber]] });
    label(g, `지금 미는 팔 ${tp.count}개 (분홍)`, 470, 280, C.coral, 18);
    label(g, `360 ÷ 8 = 45도씩 늦추면 늘 3~4개가 밉니다`, 470, 308, C.text, 13);
    const mn = hist.length ? Math.min(...hist) : 0, mxv = hist.length ? Math.max(...hist) : 0;
    p.read.textContent = `늦춤 ${p.val.lag}도 · 지금 미는 팔 ${tp.count}개 · 미는 힘 합 ${tp.push.toFixed(3)}\n최근 최소 ${mn.toFixed(2)}, 최대 ${mxv.toFixed(2)}` + (p.val.lag === 0 ? '  ← 모두 같은 박자: 밀었다(8) 멈췄다(0) 울컥울컥' : '');
  });
}
