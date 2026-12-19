// 장 페이지 공통 동작: 복사 버튼, 퀴즈, 실험 패널 틀
export function initPage() {
  document.querySelectorAll('.prompt .copy').forEach(b => b.addEventListener('click', async () => {
    const txt = b.closest('.prompt').querySelector('pre').innerText;
    try { await navigator.clipboard.writeText(txt); b.textContent = '복사했어요'; }
    catch { b.textContent = '길게 눌러 복사하세요'; }
    setTimeout(() => (b.textContent = '프롬프트 복사'), 1600);
  }));
  document.querySelectorAll('.quiz').forEach(q => {
    const fb = q.querySelector('.fb');
    q.querySelectorAll('button.opt').forEach(o => o.addEventListener('click', () => {
      q.querySelectorAll('button.opt').forEach(x => x.classList.remove('right', 'wrong'));
      const ok = o.dataset.ok === '1';
      o.classList.add(ok ? 'right' : 'wrong');
      fb.textContent = ok ? q.dataset.right : q.dataset.wrong;
    }));
  });
}

// 실험 패널: 캔버스 + 슬라이더 + 켜고 끄기 + 읽기 줄 + 재생 버튼
export function panel(root, { w = 880, h = 420, sliders = [], toggles = [] }) {
  root.classList.add('panel');
  root.innerHTML = '';
  const stage = document.createElement('div'); stage.className = 'stage';
  const cv = document.createElement('canvas'); cv.width = w; cv.height = h;
  cv.setAttribute('role', 'img'); cv.setAttribute('aria-label', root.dataset.alt || '실험 애니메이션');
  stage.appendChild(cv); root.appendChild(stage);
  const swipe = document.createElement('div'); swipe.className = 'swipe'; swipe.textContent = T('← 화면을 옆으로 밀면 나머지가 보입니다 →'); root.appendChild(swipe);
  const ctl = document.createElement('div'); ctl.className = 'ctl'; root.appendChild(ctl);
  const val = {};
  for (const s of sliders) {
    const wrap = document.createElement('div');
    const id = 's' + Math.random().toString(36).slice(2);
    wrap.innerHTML = `<label for="${id}">${T(s.label)}<span class="v"></span></label><input id="${id}" type="range" min="${s.min}" max="${s.max}" step="${s.step}" value="${s.value}">`;
    const inp = wrap.querySelector('input'), out = wrap.querySelector('.v');
    const upd = () => { val[s.key] = +inp.value; out.textContent = (s.fmt ? s.fmt(+inp.value) : (+inp.value).toFixed(s.dp ?? 2)); s.on && s.on(+inp.value); };
    inp.addEventListener('input', upd); upd();
    ctl.appendChild(wrap);
  }
  for (const t of toggles) {
    const wrap = document.createElement('label'); wrap.className = 'tog';
    wrap.innerHTML = `<input type="checkbox" ${t.value ? 'checked' : ''}> ${T(t.label)}`;
    const inp = wrap.querySelector('input');
    const upd = () => { val[t.key] = inp.checked; t.on && t.on(inp.checked); };
    inp.addEventListener('change', upd); upd();
    ctl.appendChild(wrap);
  }
  const read = document.createElement('div'); read.className = 'read'; root.appendChild(read);
  const bar = document.createElement('div'); bar.className = 'bar'; root.appendChild(bar);
  const play = document.createElement('button'); play.className = 'btn'; bar.appendChild(play);
  const reset = document.createElement('button'); reset.className = 'btn'; reset.textContent = '처음으로'; bar.appendChild(reset);
  const hint = document.createElement('span'); hint.textContent = root.dataset.hint || ''; bar.appendChild(hint);
  const reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;
  const st = { running: !reduce, t: 0, onReset: null };
  play.textContent = st.running ? '⏸ 멈춤' : '▶ 움직이기';
  play.onclick = () => { st.running = !st.running; play.textContent = st.running ? '⏸ 멈춤' : '▶ 움직이기'; };
  reset.onclick = () => { st.t = 0; st.onReset && st.onReset(); };
  const g = cv.getContext('2d');
  const fit = () => { const k = cv.getBoundingClientRect().width / w; g.__fs = k && k < 0.8 ? 1.3 : 1; };   // 작게 보이면 글자를 1.3배로
  fit(); addEventListener('resize', fit);
  return { cv, g, val, read, st, w, h };
}

// 화면에 보일 때만 돌리는 고정 간격(1/30초) 반복
export function loop(p, step, draw) {
  if (window.__MANUAL) { window.__MANUAL.push({ p, step, draw }); draw(); return; }   // 영상 만들 때: 한 장면씩 직접 넘김
  let visible = true, last = performance.now(), acc = 0;
  new IntersectionObserver(es => { visible = es[0].isIntersecting; }).observe(p.cv);
  const DT = 1 / 30;
  function f(now) {
    const real = Math.min(0.1, (now - last) / 1000); last = now;
    if (visible) {
      if (p.st.running) { acc += real; while (acc >= DT) { p.st.t += DT; step(DT); acc -= DT; } }
      draw();
    }
    requestAnimationFrame(f);
  }
  draw(); requestAnimationFrame(f);
}

export const C = { bg: '#0b1d2b', grid: 'rgba(255,255,255,.08)', text: '#cfe0ee', sub: '#8ea6b8', cyan: '#7fd3ff', amber: '#f2b155', coral: '#ff7a9c', lilac: '#c7a6ff', white: '#ffffff', green: '#7be0a8' };
export function label(g, txt, x, y, col = C.text, size = 14, align = 'left') {
  size *= g.__fs || 1; txt = T(txt);
  g.fillStyle = col; g.font = `${size}px 'Noto Sans KR','Apple SD Gothic Neo','Malgun Gothic',sans-serif`; g.textAlign = align; g.fillText(txt, x, y);
}

// ── 영어판(영상용): window.__LANG = 'en' 이면 화면 글자를 영어로 ─────────────
const EN = { '← 화면을 옆으로 밀면 나머지가 보입니다 →': '← swipe to see the rest →', '▶ 움직이기': '▶ Play' };
const RULES = [];
export function T(s) {
  if (window.__LANG !== 'en' || typeof s !== 'string') return s;
  if (EN[s]) return EN[s];
  for (const [re, f] of RULES) if (re.test(s)) return s.replace(re, f);
  return s;
}
