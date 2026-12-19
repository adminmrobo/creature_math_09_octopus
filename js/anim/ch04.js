// 4장 실험: 가는 끝이 더 휜다 — 곡률 ∝ 1 / r⁴
import { panel, loop, C, label } from '../chapter.js';
import { stiffGain, radiusAt, shapeFrom } from '../octopus-core.js';
import { frame, head, grid } from './common.js';
export function mount(root) {
  const p = panel(root, { w: 880, h: 420, sliders: [
    { key: 'taper', label: '끝이 가늘어지는 정도 (끝 굵기 = 1 − 이 값)', min: 0, max: 0.8, step: 0.01, value: 0.7 },
    { key: 'k', label: '밑동 곡률 (근육이 미는 힘)', min: 0, max: 1.5, step: 0.01, value: 0.6 },
  ], toggles: [{ key: 'sq', label: '네제곱 대신 제곱 (AI가 자주 하는 실수)', value: false }] });
  const g = p.g, F = frame(200, 300, 300), n = 160;
  loop(p, () => {}, () => {
    const pw = p.val.sq ? 2 : 4, breath = p.st.running ? 0.75 + 0.25 * Math.sin(p.st.t * 1.4) : 1;
    const kap = []; for (let i = 0; i < n; i++) kap.push(Math.min(60, p.val.k * breath * stiffGain((i + 0.5) / n, p.val.taper, pw)));
    const pts = shapeFrom(kap, 1);
    grid(g, F, 880, 420, 0.25);
    head(g, F, 0, 0, 36);
    // 굵기를 그대로 보이는 관
    g.save(); g.shadowColor = '#ff8a6b'; g.shadowBlur = 12; g.lineCap = 'round';
    for (let i = 0; i < n; i++) { const s = i / n; g.strokeStyle = '#ff8a6b'; g.lineWidth = 26 * radiusAt(s, p.val.taper); g.beginPath(); g.moveTo(F.X(pts[i][0]), F.Y(pts[i][1])); g.lineTo(F.X(pts[i + 1][0]), F.Y(pts[i + 1][1])); g.stroke(); }
    g.restore();
    // 오른쪽: 위치별 휘기 쉬운 정도 막대
    const bx = 560, by = 40, bw = 290, bh = 200, top = Math.log10(1 / Math.pow(0.2, 4));
    g.fillStyle = 'rgba(255,255,255,.05)'; g.fillRect(bx, by, bw, bh);
    for (const s of [0, 0.25, 0.5, 0.75, 1]) {
      const gn = stiffGain(s, p.val.taper, pw), h = Math.max(2, Math.log10(gn) / top * (bh - 30));
      const x = bx + 18 + s * (bw - 60);
      g.fillStyle = s === 1 ? C.coral : C.amber; g.fillRect(x, by + bh - h, 26, h);
      label(g, gn < 10 ? gn.toFixed(1) : gn.toFixed(0), x + 13, by + bh - h - 6, C.text, 12, 'center');
      label(g, `s=${s}`, x + 13, by + bh + 16, C.sub, 11, 'center');
    }
    label(g, `휘기 쉬운 정도 = 1 ÷ 굵기${pw === 4 ? '⁴' : '²'} (세로는 로그 눈금)`, bx, by - 10, C.sub, 12);
    let turn = 0; kap.forEach(k => turn += k / n);
    const rt = radiusAt(1, p.val.taper);
    label(g, `끝까지 돈 각도 ${(turn * 180 / Math.PI).toFixed(0)}도 (${(turn / 2 / Math.PI).toFixed(2)}바퀴)`, 560, 300, C.coral, 16);
    p.read.textContent = `끝 굵기 ${rt.toFixed(2)} → 끝은 밑동보다 1 ÷ ${rt.toFixed(2)}${pw === 4 ? '⁴' : '²'} = ${(1 / Math.pow(rt, pw)).toFixed(1)}배 잘 휨\n`
      + `끝까지 돈 각도 ${(turn * 180 / Math.PI).toFixed(0)}도` + (pw === 2 ? '  ← 제곱이면 끝이 덜 말림 (네제곱이면 595도)' : '');
  });
}
