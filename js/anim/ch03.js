// 3장 실험: 굽힘 파도 — 굽은 곳 하나가 밑동에서 끝으로 달려가며 말린 팔을 편다
import { panel, loop, C, label } from '../chapter.js';
import { waveKappa, shapeFrom } from '../octopus-core.js';
import { frame, drawArm, head, grid } from './common.js';
export function mount(root) {
  const p = panel(root, { w: 880, h: 420, sliders: [
    { key: 'v', label: '굽은 곳의 빠르기 v (1초에 팔 길이의 몇 배)', min: 0.1, max: 1.5, step: 0.05, value: 0.5 },
  ], toggles: [{ key: 'all', label: '모든 마디를 한꺼번에 펴기 (비교)', value: false }, { key: 'trace', label: '팔 끝이 지나간 길 보기', value: true }] });
  const g = p.g, F = frame(170, 300, 330), n = 120, curl = 2 * Math.PI;
  let trail = [];
  p.st.onReset = () => { trail = []; };
  loop(p, () => {}, () => {
    const v = p.val.v, dur = 1 / v, T = dur + 1.2, t = p.st.t % T;
    if (t < 1 / 30 + 1e-6) trail = [];
    const kap = [];
    for (let i = 0; i < n; i++) {
      const s = (i + 0.5) / n;
      kap.push(p.val.all ? curl * Math.max(0, 1 - t / dur) : waveKappa(s, t, v, curl));
    }
    const pts = shapeFrom(kap, 1);
    trail.push(pts[n]); if (trail.length > 400) trail.shift();
    grid(g, F, 880, 420, 0.25);
    g.fillStyle = C.green; g.beginPath(); g.arc(F.X(1), F.Y(0), 9, 0, 7); g.fill();
    label(g, '먹이', F.X(1) - 14, F.Y(0) + 28, C.green, 13);
    if (p.val.trace) { g.strokeStyle = 'rgba(242,177,85,.7)'; g.lineWidth = 2; g.beginPath(); trail.forEach((q, i) => i ? g.lineTo(F.X(q[0]), F.Y(q[1])) : g.moveTo(F.X(q[0]), F.Y(q[1]))); g.stroke(); g.lineWidth = 1; }
    head(g, F, 0, 0, 36);
    drawArm(g, F, pts, { w0: 20, w1: 7 });
    const front = Math.min(1, v * t);
    if (!p.val.all && front < 1) { const q = pts[Math.round(front * n)]; g.strokeStyle = C.amber; g.lineWidth = 3; g.beginPath(); g.arc(F.X(q[0]), F.Y(q[1]), 16, 0, 7); g.stroke(); g.lineWidth = 1; label(g, `굽은 곳 s = ${front.toFixed(2)}`, F.X(q[0]) + 20, F.Y(q[1]) - 18, C.amber, 14); }
    // 아래 띠: 팔을 따라 곡률 (밑동 → 끝)
    const bx = 470, by = 40, bw = 380, bh = 70;
    g.fillStyle = 'rgba(255,255,255,.05)'; g.fillRect(bx, by, bw, bh);
    g.strokeStyle = C.coral; g.lineWidth = 2; g.beginPath();
    kap.forEach((k, i) => { const x = bx + i / (n - 1) * bw, y = by + bh - Math.min(1, k / 9) * bh; i ? g.lineTo(x, y) : g.moveTo(x, y); }); g.stroke(); g.lineWidth = 1;
    label(g, '팔을 따라 곡률 (왼쪽 밑동 → 오른쪽 끝)', bx + 6, by + bh + 18, C.sub, 12);
    label(g, `t = ${t.toFixed(2)}초`, bx, 160, C.text, 18);
    p.read.textContent = p.val.all
      ? `한꺼번에 펴기: 모든 마디가 함께 펴지면 끝이 큰 원을 그리며 휘둘러집니다(주황 길). 정할 값이 마디마다 하나씩 ${n}개.\nt = ${t.toFixed(2)}초`
      : `굽은 곳의 자리 s = v × t = ${v.toFixed(2)} × ${Math.min(t, dur).toFixed(2)} = ${front.toFixed(2)}  ·  끝까지 ${dur.toFixed(2)}초 (길이 1 ÷ ${v.toFixed(2)})\n정할 값은 빠르기 v 하나뿐입니다.`;
  });
}
