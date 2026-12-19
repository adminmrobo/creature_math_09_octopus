// 6장 실험: 분산 제어 — 여덟 팔이 양옆 팔과만 이야기해 갈 방향을 맞춘다
import { panel, loop, C, label } from '../chapter.js';
import { talkStep } from '../octopus-core.js';
import { frame } from './common.js';
export function mount(root) {
  const p = panel(root, { w: 880, h: 420, sliders: [
    { key: 'eps', label: '이웃과 맞추는 정도 ε', min: 0, max: 0.6, step: 0.01, value: 0.25 },
  ], toggles: [{ key: 'hold', label: '1번 팔이 먹이를 계속 느낌 (80도를 붙듦)', value: false }] });
  const g = p.g, F = frame(220, 210, 1);
  let h, rounds, acc;
  const reset = () => { h = [80, 0, 0, 0, 0, 0, 0, 0]; rounds = 0; acc = 0; };
  reset(); p.st.onReset = reset;
  loop(p, dt => {
    acc += dt;
    if (acc >= 0.4) { acc = 0; h = talkStep(h, p.val.eps, p.val.hold ? [80] : []); rounds++; }
  }, () => {
    g.fillStyle = C.bg; g.fillRect(0, 0, 880, 420);
    // 위에서 본 문어: 팔 8개가 고리로 이어짐 (이웃끼리만 선)
    const R = 140;
    g.strokeStyle = 'rgba(255,255,255,.2)'; g.lineWidth = 2; g.beginPath();
    for (let i = 0; i <= 8; i++) { const a = (i % 8) * Math.PI / 4 - Math.PI / 2; const x = F.X(Math.cos(a) * R), y = F.Y(-Math.sin(a) * R); i ? g.lineTo(x, y) : g.moveTo(x, y); } g.stroke(); g.lineWidth = 1;
    g.fillStyle = '#ff8a6b'; g.beginPath(); g.arc(F.X(0), F.Y(0), 40, 0, 7); g.fill();
    label(g, '뇌', F.X(0), F.Y(0) + 6, C.bg, 16, 'center');
    for (let i = 0; i < 8; i++) {
      const a = i * Math.PI / 4 - Math.PI / 2, x = F.X(Math.cos(a) * R), y = F.Y(-Math.sin(a) * R);
      g.fillStyle = i === 0 ? C.green : '#ff8a6b'; g.beginPath(); g.arc(x, y, 22, 0, 7); g.fill();
      // 화살표: 이 팔이 가자고 하는 방향 (위쪽 = 0도, 시계 반대로 +)
      const d = (90 - h[i]) * Math.PI / 180;
      g.strokeStyle = C.white; g.lineWidth = 3; g.beginPath(); g.moveTo(x, y); g.lineTo(x + Math.cos(d) * 30 * (d ? 1 : 1), y - Math.sin(d) * 30); g.stroke(); g.lineWidth = 1;
      label(g, `${i + 1}`, x, y + 5, C.bg, 13, 'center');
      label(g, `${h[i].toFixed(0)}°`, x + Math.cos(a) * 42, y - Math.sin(a) * -42 + 4, C.text, 12, 'center');
    }
    // 오른쪽: 막대그래프
    const bx = 470, by = 50, bw = 380, bh = 240, mx = 90;
    g.fillStyle = 'rgba(255,255,255,.05)'; g.fillRect(bx, by, bw, bh);
    const Y = v => by + bh - (v + 10) / (mx + 10) * bh;
    const avg = h.reduce((s, x) => s + x, 0) / 8;
    g.strokeStyle = C.amber; g.setLineDash([5, 5]); g.beginPath(); g.moveTo(bx, Y(avg)); g.lineTo(bx + bw, Y(avg)); g.stroke(); g.setLineDash([]);
    h.forEach((v, i) => { const x = bx + 12 + i * 46; g.fillStyle = i === 0 ? C.green : C.coral; g.fillRect(x, Math.min(Y(v), Y(0)), 32, Math.abs(Y(v) - Y(0)) || 1); label(g, `${i + 1}번`, x + 16, by + bh + 18, C.sub, 12, 'center'); });
    label(g, `주황 점선 = 평균 ${avg.toFixed(1)}도`, bx + 6, by + 18, C.amber, 13);
    const spread = Math.max(...h) - Math.min(...h);
    label(g, `${rounds}번 이야기함 · 차이 ${spread.toFixed(2)}도`, bx, 340, C.text, 16);
    label(g, '팔은 양옆 팔과만 선으로 이어져 있습니다', 470, 400, C.sub, 12);
    p.read.textContent = `${rounds}번째 · 평균 ${avg.toFixed(2)}도 · 차이(최대 − 최소) ${spread.toFixed(2)}도\n새 값 = 내 값 + ${p.val.eps.toFixed(2)} × (왼쪽 − 나 + 오른쪽 − 나)` + (p.val.eps > 0.5 ? '  ← ε가 0.5를 넘으면 값이 거꾸로 튐' : '');
  });
}
