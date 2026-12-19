// 2장 실험: 곡률 — 곡률이 일정한 팔은 반지름 1/κ인 원의 일부
import { panel, loop, C, label } from '../chapter.js';
import { arcTip, chain } from '../octopus-core.js';
import { frame, drawArm, head, grid } from './common.js';
export function mount(root) {
  const p = panel(root, { w: 880, h: 420, sliders: [
    { key: 'k', label: '곡률 κ (라디안 ÷ 길이)', min: -7, max: 7, step: 0.01, value: 1.57 },
    { key: 'L', label: '팔 길이 L', min: 0.3, max: 1.5, step: 0.01, value: 1 },
  ], toggles: [{ key: 'circle', label: '반지름 1/κ인 원 겹쳐 보기', value: true }, { key: 'seg', label: '1장의 마디 팔(10개) 겹쳐 보기', value: false }] });
  const g = p.g, F = frame(300, 250, 230);
  loop(p, () => {}, () => {
    const k = p.val.k, L = p.val.L, n = 120, pts = [];
    for (let i = 0; i <= n; i++) { const [x, y] = arcTip(k, L * i / n); pts.push([x, y]); }
    grid(g, F, 880, 420, 0.25);
    if (p.val.circle && Math.abs(k) > 0.05) {
      const R = 1 / k;
      g.strokeStyle = 'rgba(127,211,255,.55)'; g.setLineDash([6, 5]); g.beginPath(); g.arc(F.X(0), F.Y(R), Math.abs(R) * F.S, 0, 7); g.stroke(); g.setLineDash([]);
      g.strokeStyle = C.cyan; g.beginPath(); g.moveTo(F.X(0), F.Y(R)); g.lineTo(F.X(0), F.Y(0)); g.stroke();
      g.fillStyle = C.cyan; g.beginPath(); g.arc(F.X(0), F.Y(R), 4, 0, 7); g.fill();
      label(g, `반지름 1/κ = ${Math.abs(R).toFixed(3)}`, F.X(0) + 8, F.Y(R / 2), C.cyan, 13);
    }
    if (p.val.seg) drawArm(g, F, chain(10, L, k * L / 10 * 180 / Math.PI), { w0: 6, w1: 3, col: 'rgba(242,177,85,.8)', joints: true, suckers: false, glow: false });
    head(g, F, 0, 0, 36);
    drawArm(g, F, pts, { w0: 20, w1: 7 });
    // 움직이는 점: 길이 1만큼 갈 때 방향이 κ만큼 돈다
    const u = (p.st.t * 0.25) % 1, [mx, my] = arcTip(k, L * u), th = k * L * u;
    g.strokeStyle = C.amber; g.lineWidth = 3; g.beginPath(); g.moveTo(F.X(mx), F.Y(my)); g.lineTo(F.X(mx + 0.18 * Math.cos(th)), F.Y(my + 0.18 * Math.sin(th))); g.stroke(); g.lineWidth = 1;
    g.fillStyle = C.amber; g.beginPath(); g.arc(F.X(mx), F.Y(my), 6, 0, 7); g.fill();
    const [tx, ty] = arcTip(k, L), turn = k * L * 180 / Math.PI;
    label(g, `주황 화살표: 길이 ${(L * u).toFixed(2)} 왔고 방향은 ${(th * 180 / Math.PI).toFixed(0)}도 돌았음`, 520, 390, C.amber, 13);
    label(g, `끝 (${tx.toFixed(3)}, ${ty.toFixed(3)})`, 600, 60, C.coral, 18);
    label(g, `전체로 돈 각도 κ × L = ${turn.toFixed(0)}도`, 600, 88, C.text, 14);
    p.read.textContent = `곡률 κ = ${k.toFixed(2)} → 반지름 ${Math.abs(k) > 1e-3 ? (1 / Math.abs(k)).toFixed(3) : '∞ (곧은 팔)'}, 돈 각도 ${turn.toFixed(0)}도\n끝 위치 (${tx.toFixed(3)}, ${ty.toFixed(3)})  ·  κ = π/2 ≈ 1.57이면 끝 (0.637, 0.637)`;
  });
}
