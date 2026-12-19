// 1장 실험: 마디 잇기 — 각도를 더해 가며 마디를 하나씩 붙이기
import { panel, loop, C, label } from '../chapter.js';
import { chain } from '../octopus-core.js';
import { frame, drawArm, head, grid } from './common.js';
export function mount(root) {
  const p = panel(root, { w: 880, h: 420, sliders: [
    { key: 'bend', label: '마디마다 꺾는 각도 (도)', min: 0, max: 36, step: 1, value: 9, dp: 0 },
    { key: 'n', label: '마디 수', min: 2, max: 30, step: 1, value: 10, dp: 0 },
  ], toggles: [{ key: 'wrong', label: '각도를 더하지 않기 (AI가 자주 하는 실수)', value: false }] });
  const g = p.g, F = frame(250, 330, 300);
  loop(p, () => {}, () => {
    const n = p.val.n | 0, show = Math.min(n, Math.floor((p.st.t * 4) % (n + 6)));   // 마디를 하나씩 붙여 보임
    const all = chain(n, 1, p.val.bend, !p.val.wrong), pts = all.slice(0, (p.st.running ? show : n) + 1);
    grid(g, F, 880, 420, 0.25);
    g.strokeStyle = 'rgba(255,255,255,.25)'; g.setLineDash([5, 5]); g.beginPath(); g.moveTo(F.X(0), F.Y(0)); g.lineTo(F.X(1), F.Y(0)); g.stroke(); g.setLineDash([]);
    head(g, F, 0, 0, 36);
    drawArm(g, F, pts, { w0: 20, w1: 8, joints: true });
    // 마지막으로 붙은 마디의 누적 각도
    const k = pts.length - 1;
    if (k > 0) {
      const [x, y] = pts[k], th = p.val.wrong ? p.val.bend : p.val.bend * k;
      label(g, `${k}번째 마디 방향 = ${p.val.wrong ? '' : p.val.bend + ' × ' + k + ' = '}${th}도`, F.X(x) + 12, F.Y(y) - 10, C.amber, 14);
    }
    const tip = all[n], tipDeg = p.val.wrong ? p.val.bend : p.val.bend * n;
    label(g, '흰 점 = 마디 이음매, 점선 = 곧게 편 팔 (길이 1)', 560, 400, C.sub, 12);
    label(g, `끝 (${tip[0].toFixed(3)}, ${tip[1].toFixed(3)})`, 620, 60, C.coral, 18);
    label(g, `끝 방향 ${tipDeg}도`, 620, 88, C.text, 14);
    p.read.textContent = `마디 ${n}개 × 길이 ${(1 / n).toFixed(3)}, 마디마다 ${p.val.bend}도 → 끝 방향 ${tipDeg}도\n`
      + `끝 위치 (${tip[0].toFixed(3)}, ${tip[1].toFixed(3)})` + (p.val.wrong ? '  ← 각도를 더하지 않아 휘지 않고 기운 막대가 됨' : '');
  });
}
