// 장 실험 공통: 수학 좌표 ↔ 화면 좌표, 문어 팔 그리기, 작은 그래프
import { C, label } from '../chapter.js';

// 화면 좌표 (px) ↔ 수학 좌표: 가운데 (cx, cy), 1 = S 픽셀
export function frame(cx, cy, S) { return { X: x => cx + x * S, Y: y => cy - y * S, ix: px => (px - cx) / S, iy: py => (cy - py) / S, S }; }

// 팔 그리기: 점 목록(수학 좌표)을 밑동은 굵고 끝은 가는 관으로, 빨판(ㅇ)과 마디 점을 함께
export function drawArm(g, F, pts, { w0 = 22, w1 = 6, col = '#ff8a6b', joints = false, suckers = true, glow = true } = {}) {
  const n = pts.length - 1;
  if (glow) { g.save(); g.shadowColor = col; g.shadowBlur = 14; }
  g.lineCap = 'round';
  for (let k = 0; k < n; k++) {
    const s = k / Math.max(1, n - 1);
    g.strokeStyle = col; g.lineWidth = w0 + (w1 - w0) * s;
    g.beginPath(); g.moveTo(F.X(pts[k][0]), F.Y(pts[k][1])); g.lineTo(F.X(pts[k + 1][0]), F.Y(pts[k + 1][1])); g.stroke();
  }
  if (glow) g.restore();
  if (suckers) {
    g.strokeStyle = 'rgba(255,236,226,.85)'; g.lineWidth = 1.5;
    const step = Math.max(1, Math.round(n / 14));
    for (let k = 1; k < n; k += step) {
      const s = k / n, r = Math.max(2, (w0 + (w1 - w0) * s) * 0.22);
      g.beginPath(); g.arc(F.X(pts[k][0]), F.Y(pts[k][1]), r, 0, 7); g.stroke();
    }
  }
  if (joints) {
    g.fillStyle = C.white;
    for (const q of pts) { g.beginPath(); g.arc(F.X(q[0]), F.Y(q[1]), 3.5, 0, 7); g.fill(); }
  }
  g.lineWidth = 1; g.lineCap = 'butt';
}

// 문어 머리 (옆에서 본 모습): 팔 밑동 자리 (x, y)의 왼쪽 위에 그림. R = 머리 크기(px)
export function head(g, F, x, y, R = 34, col = '#ff8a6b') {
  const X = F.X(x) - R * 0.75, Y = F.Y(y) - R * 0.55;
  g.save(); g.shadowColor = col; g.shadowBlur = 16; g.fillStyle = col;
  g.beginPath(); g.ellipse(X - R * 0.25, Y - R * 0.35, R * 0.8, R * 1.05, -0.6, 0, 7); g.fill(); g.restore();
  g.fillStyle = '#fff4c2'; g.beginPath(); g.arc(X + R * 0.3, Y + R * 0.05, R * 0.24, 0, 7); g.fill();
  g.fillStyle = '#1b2430'; g.fillRect(X + R * 0.18, Y + R * 0.01, R * 0.26, R * 0.09);
}

// 바둑판 눈금
export function grid(g, F, W, H, step = 0.25) {
  g.fillStyle = C.bg; g.fillRect(0, 0, W, H);
  g.strokeStyle = C.grid; g.beginPath();
  for (let x = Math.ceil(F.ix(0) / step) * step; F.X(x) < W; x += step) { g.moveTo(F.X(x), 0); g.lineTo(F.X(x), H); }
  for (let y = Math.ceil(F.iy(H) / step) * step; F.Y(y) > 0; y += step) { g.moveTo(0, F.Y(y)); g.lineTo(W, F.Y(y)); }
  g.stroke();
}

// 작은 선그래프 상자
export function spark(g, x, y, w, h, series, { min = 0, max = 1, title = '', marks = [] } = {}) {
  g.fillStyle = 'rgba(255,255,255,.05)'; g.fillRect(x, y, w, h);
  g.strokeStyle = 'rgba(255,255,255,.18)'; g.strokeRect(x, y, w, h);
  const Y = v => y + h - (v - min) / (max - min) * h;
  for (const [v, col] of marks) { g.strokeStyle = col; g.setLineDash([4, 4]); g.beginPath(); g.moveTo(x, Y(v)); g.lineTo(x + w, Y(v)); g.stroke(); g.setLineDash([]); }
  for (const { data, col, lw = 2 } of series) {
    if (!data.length) continue;
    g.strokeStyle = col; g.lineWidth = lw; g.beginPath();
    data.forEach((v, i) => { const px = x + i / Math.max(1, data.length - 1) * w, py = Math.max(y, Math.min(y + h, Y(v))); i ? g.lineTo(px, py) : g.moveTo(px, py); });
    g.stroke(); g.lineWidth = 1;
  }
  if (title) label(g, title, x + 6, y + 16, C.sub, 12);
}

// 끌 수 있는 점들
export function draggable(cv, W, H, pts, fr, onMove) {
  let hold = -1;
  const pos = e => { const r = cv.getBoundingClientRect(); return [(e.clientX - r.left) * W / r.width, (e.clientY - r.top) * H / r.height]; };
  cv.style.touchAction = 'none';
  cv.addEventListener('pointerdown', e => {
    const [px, py] = pos(e); let best = 1e9;
    pts.forEach((p, i) => { const d = Math.hypot(fr.X(p.x) - px, fr.Y(p.y) - py); if (d < best && d < 44) { best = d; hold = i; } });
    if (hold < 0 && onMove) onMove(-1, fr.ix(px), fr.iy(py));
    if (hold >= 0) cv.setPointerCapture(e.pointerId);
  });
  cv.addEventListener('pointermove', e => { if (hold < 0) return; const [px, py] = pos(e); pts[hold].x = fr.ix(px); pts[hold].y = fr.iy(py); onMove && onMove(hold, pts[hold].x, pts[hold].y); });
  cv.addEventListener('pointerup', () => { hold = -1; });
}
