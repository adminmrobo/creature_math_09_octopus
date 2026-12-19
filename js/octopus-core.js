// octopus-core.js — 문어 엔진 (계산만 하고 그리지는 않는다)
// creature_math_09_octopus · 글 안상선 ((주)M-Robo)
//
// 이 파일 하나에 문어를 움직이는 수학이 모두 들어 있다.
//   1장 마디 잇기      : chain()        — 마디마다 꺾은 각도를 '더해 가며' 이어 팔 끝 위치를 구함
//   2장 곡률          : arcTip()       — 곡률 κ가 일정하면 반지름 1/κ인 원호. κ = 꺾인 각도 ÷ 길이
//   3장 굽힘 파도      : waveKappa()    — 굽은 곳 하나가 밑동에서 끝으로 s = v × t 로 달려가며 팔을 폄
//   4장 가는 끝        : stiffGain()    — 휘기 어려운 정도는 굵기의 네제곱 → 곡률 ∝ 1 / r⁴
//   5장 비례 제어      : pStep()        — 오차의 k배만큼 고치기. 오차는 매번 (1 − k)배
//   6장 분산 제어      : talkStep()     — 팔마다 양옆 팔과만 차이를 줄임. 평균은 그대로
//   7장 박자 늦추기    : gaitForce()    — 팔마다 박자를 45도씩 늦춰 미는 힘을 고르게

export const DEFAULTS = {
  size: 1.0,         // 머리(외투막) 크기
  armLen: 2.6,       // 팔 길이 (머리 크기의 몇 배)
  segs: 24,          // 1장: 팔 하나의 마디 수
  curl: 0.16,        // 2장: 쉴 때 팔 밑동의 곡률 (끝으로 갈수록 4장 규칙대로 커짐)
  bendSpeed: 0.6,    // 3장: 굽힘 파도 빠르기 (1초에 팔 길이의 몇 배)
  taper: 0.65,       // 4장: 끝 굵기 = 밑동 × (1 − taper)
  power: 4,          // 4장: 굵기의 몇 제곱 (4가 맞음. 2는 AI가 자주 하는 실수)
  gain: 0.12,        // 5장: 비례 제어 세기 k (1/30초마다 오차의 몇 배를 고칠까)
  talk: 0.25,        // 6장: 이웃 팔과 맞추는 정도 ε
  lag: 45,           // 7장: 팔마다 박자 늦춤 (도)
  beat: 2.0,         // 7장: 한 박자 (초)
  speed: 0.5,        // 기어가는 빠르기 (1초에 머리 크기의 몇 배)
  detail: 1.0,       // 표면 글자 밀도
  fresnel: 2.0, film: 0.25, glow: 0.55,
};

export const ARMS = 8;
// 글자 모양 번호 (그리기 쪽 글자판과 같은 순서)
// 0~9: 숫자(머리), 10~23: 자음 ㄱ~ㅎ(팔 살갗, 17 = ㅇ 은 빨판), 24~31: 모음 ㅏ~ㅠ(눈)
export const GLYPHS = '0123456789ㄱㄴㄷㄹㅁㅂㅅㅇㅈㅊㅋㅌㅍㅎㅏㅑㅓㅕㅗㅛㅜㅠ';
export const SUCKER = 17;
export const KIND = { SKIN: 0, SUCKER: 1, EYE: 2, FOOD: 3, FLOOR: 4 };

export function rng(seed) {                        // 같은 씨앗이면 늘 같은 난수 (영상 재현용)
  let a = seed >>> 0;
  return () => {
    a = (a + 0x6D2B79F5) >>> 0;
    let t = a;
    t = Math.imul(t ^ (t >>> 15), t | 1);
    t ^= t + Math.imul(t ^ (t >>> 7), t | 61);
    return ((t ^ (t >>> 14)) >>> 0) / 4294967296;
  };
}
export function hash(a, b = 0, c = 0) {            // 정수 세 개 → 0 이상 1 미만의 수 (늘 같은 값)
  let h = Math.imul(a ^ 0x9e3779b9, 0x85ebca6b) ^ Math.imul(b + 0x632be5ab, 0xc2b2ae35) ^ Math.imul(c + 0x27d4eb2f, 0x165667b1);
  h ^= h >>> 15; h = Math.imul(h, 0x2c1b3c6d); h ^= h >>> 12; h = Math.imul(h, 0x297a2d39); h ^= h >>> 15;
  return (h >>> 0) / 4294967296;
}
const wrap = a => Math.atan2(Math.sin(a), Math.cos(a));            // 각도를 −π ~ π 로
export const smooth = t => t * t * (3 - 2 * t);
export function noise1(x, seed = 0) {                               // 부드러운 1차원 노이즈 (0~1)
  const i = Math.floor(x), f = x - i;
  const a = hash(i, seed), b = hash(i + 1, seed);
  return a + (b - a) * smooth(f);
}

// ── 1장. 마디 잇기: 방향 = 앞 마디 방향 + 이 마디에서 꺾은 각도 ──────────────
// 각도를 더하지 않고 마디마다 같은 각도로 두면 팔이 휘지 않고 기운 막대가 된다.
export function chain(n, L, bendDeg, accumulate = true) {
  const ds = L / n, pts = [[0, 0]];
  let th = 0, x = 0, y = 0;
  for (let k = 0; k < n; k++) {
    th = accumulate ? th + bendDeg * Math.PI / 180 : bendDeg * Math.PI / 180;
    x += ds * Math.cos(th); y += ds * Math.sin(th); pts.push([x, y]);
  }
  return pts;
}
// 곡률 목록(마디마다)으로 팔 모양 만들기 — 2·3·4장 공통
export function shapeFrom(kap, L, th0 = 0) {
  const n = kap.length, ds = L / n, pts = [[0, 0]];
  let th = th0, x = 0, y = 0;
  for (let k = 0; k < n; k++) { th += kap[k] * ds; x += ds * Math.cos(th); y += ds * Math.sin(th); pts.push([x, y]); }
  return pts;
}

// ── 2장. 곡률: κ = 꺾인 각도(라디안) ÷ 길이. 일정하면 반지름 1/κ인 원호 ─────────
export function arcTip(k, L = 1) {
  if (Math.abs(k) < 1e-12) return [L, 0];
  return [Math.sin(k * L) / k, (1 - Math.cos(k * L)) / k];
}

// ── 3장. 굽힘 파도: 굽은 곳의 자리 = v × t. 지나간 뒤는 펴지고, 앞은 아직 말려 있음 ──
export function waveKappa(s, t, v, curl, k0 = 6, w = 0.12) {
  const front = v * t;
  return (s > front ? curl : 0) + k0 * Math.exp(-(((s - front) / w) ** 2));
}

// ── 4장. 가는 끝이 더 휜다: 굽힘 강성 ∝ r⁴ → 같은 힘이면 곡률 ∝ 1 / r⁴ ───────────
export const radiusAt = (s, taper) => 1 - taper * s;                   // 밑동 1 → 끝 1 − taper
export const stiffGain = (s, taper, p = 4) => 1 / Math.pow(radiusAt(s, taper), p);

// ── 5장. 비례 제어: 새 값 = 값 + k × (목표 − 값) ─────────────────────────────
export const pStep = (a, target, k) => a + k * (target - a);

// ── 6장. 분산 제어: 팔마다 양옆 이웃과의 차이를 ε만큼 줄임 (원형으로 이어짐) ──────
// stubborn[i]가 있으면 그 팔은 먹이를 직접 느끼는 팔: 제 값을 붙들고 있음
export function talkStep(h, eps, stubborn = [], angles = false) {
  const n = h.length, out = new Array(n);
  const d = angles ? (a, b) => wrap(a - b) : (a, b) => a - b;
  for (let i = 0; i < n; i++) {
    if (stubborn[i] != null) { out[i] = stubborn[i]; continue; }
    out[i] = h[i] + eps * (d(h[(i + n - 1) % n], h[i]) + d(h[(i + 1) % n], h[i]));
  }
  return out;
}

// ── 7장. 박자 늦추기: 팔 i의 힘 = sin(2π t / 박자 − i × 늦춤) ─────────────────
export const gaitForce = (t, i, lagDeg, beat) => Math.sin(2 * Math.PI * t / beat - i * lagDeg * Math.PI / 180);
export function totalPush(t, lagDeg, beat, n = ARMS) {
  let push = 0, count = 0;
  for (let i = 0; i < n; i++) { const f = gaitForce(t, i, lagDeg, beat); if (f > 1e-9) { push += f; count++; } }
  return { push, count };
}
export const MEAN_PUSH = 8 / Math.PI;                                  // 한 박자 동안 미는 힘 합의 평균 (2.546)

// ── 문어 한 마리 ─────────────────────────────────────────────────────────
const PAL = [[1.0, 0.52, 0.42], [0.95, 0.45, 0.75], [1.0, 0.66, 0.38]];

export class Octopus {
  constructor(tank, opt = {}) {
    this.k = tank; this.p = tank.p;
    this.id = opt.id ?? tank.nextId++;
    this.seed = this.id * 7919 + 13;
    this.pos = (opt.pos || [0, 0, 0]).slice();
    this.heading = opt.heading ?? hash(this.seed, 3) * Math.PI * 2;
    this.t = hash(this.seed, 9) * 10;
    this.tint = PAL[this.id % PAL.length];
    this.arms = [];
    for (let i = 0; i < ARMS; i++) this.arms.push({ i, off: (i + 0.5) * 2 * Math.PI / ARMS - Math.PI, yaw: 0, say: this.heading, reach: null, sense: false, line: [] });
    this.push = 0; this.count = 0; this.eaten = 0;
  }
  get S() { return this.p.size; }
  // 팔 밑동 자리 (머리 아래 고리)
  base(a) {
    const ang = this.heading + a.off, r = 0.42 * this.S;
    return [this.pos[0] + Math.cos(ang) * r, 0.42 * this.S, this.pos[2] + Math.sin(ang) * r];
  }
  step(dt) {
    const p = this.p, S = this.S, L = p.armLen * S, foods = this.k.foods;
    this.t += dt;
    // 6장: 먹이를 느낀 팔은 그쪽을 붙들고, 나머지는 이웃과 의논
    const stub = [];
    for (const a of this.arms) {
      a.sense = false;
      const tip = a.line.length ? a.line[a.line.length - 1] : this.base(a);
      for (const f of foods) {
        if (Math.hypot(f.x - tip[0], f.z - tip[2]) < 0.75 * L) { stub[a.i] = Math.atan2(f.z - this.pos[2], f.x - this.pos[0]); a.sense = true; break; }
      }
    }
    for (let r = 0; r < 2; r++) {                                       // 1/30초에 두 번 의논
      const says = talkStep(this.arms.map(a => a.say), p.talk, stub, true);
      this.arms.forEach((a, i) => { a.say = says[i] + (stub[i] == null ? (noise1(this.t * 0.3, this.seed + i) - 0.5) * 0.02 : 0); });
    }
    // 머리가 가는 방향 = 팔들 의견의 평균 (원 위의 평균)
    let cx = 0, cz = 0; for (const a of this.arms) { cx += Math.cos(a.say); cz += Math.sin(a.say); }
    const want = Math.atan2(cz, cx);
    this.heading += wrap(want - this.heading) * Math.min(1, 1.2 * dt);
    // 7장: 박자를 늦춘 팔들이 차례로 밀기
    const tp = totalPush(this.t, p.lag, p.beat);
    this.push = tp.push; this.count = tp.count;
    const busy = this.arms.some(a => a.reach);
    const v = p.speed * S * (tp.push / MEAN_PUSH) * (busy ? 0.25 : 1);
    this.pos[0] += Math.cos(this.heading) * v * dt; this.pos[2] += Math.sin(this.heading) * v * dt;
    this.bob = 0.06 * S * (tp.push / MEAN_PUSH - 1);
    const rr = Math.hypot(this.pos[0], this.pos[2]), lim = this.k.radius - L * 0.6;
    if (rr > lim) { this.pos[0] *= lim / rr; this.pos[2] *= lim / rr; for (const a of this.arms) a.say = Math.atan2(-this.pos[2], -this.pos[0]); }
    // 3장·5장: 먹이가 가까우면 그쪽에 가장 가까운 팔 하나가 뻗기
    if (!busy) for (const f of foods) {
      const d = Math.hypot(f.x - this.pos[0], f.z - this.pos[2]);
      if (d < L * 1.05 && d > 0.6 * S) {
        const fa = Math.atan2(f.z - this.pos[2], f.x - this.pos[0]);
        let best = null, bd = 9;
        for (const a of this.arms) { const e = Math.abs(wrap(this.heading + a.off - fa)); if (e < bd) { bd = e; best = a; } }
        best.reach = { food: f, t: 0, done: -1 };
        break;
      }
    }
    for (const a of this.arms) {
      const g = gaitForce(this.t, a.i, p.lag, p.beat);
      let target = 0.22 * g;                                            // 걷는 박자에 맞춰 앞뒤로 흔들기
      if (a.reach) {
        const R = a.reach, f = R.food, b = this.base(a);
        target = wrap(Math.atan2(f.z - b[2], f.x - b[0]) - this.heading - a.off);
        R.t += dt;
        const tip = a.line[a.line.length - 1];
        if (R.done < 0 && R.t * p.bendSpeed > 1.05 && tip && Math.hypot(f.x - tip[0], f.z - tip[2]) < 0.45 * S) { f.eaten = true; this.eaten++; R.done = 0; }
        if (R.done < 0 && R.t * p.bendSpeed > 2.2) R.done = 0;            // 못 닿으면 포기
        if (R.done >= 0) { R.done += dt; if (R.done > 1) a.reach = null; }
      }
      a.yaw = pStep(a.yaw, target, Math.min(1, p.gain * dt * 30));       // 5장: 오차의 k배씩
      a.lift = 0.18 * Math.max(0, -g);
    }
    this.shape();
  }
  // 팔마다 마디를 이어 3D 중심선을 만든다 (1·2·3·4장이 여기서 함께 쓰인다)
  shape() {
    const p = this.p, S = this.S, L = p.armLen * S, n = Math.max(3, Math.round(p.segs)), ds = L / n;
    for (const a of this.arms) {
      const b = this.base(a), yaw = this.heading + a.off + a.yaw;
      let pitch = -0.35 + (a.lift || 0), x = b[0], y = b[1] + (this.bob || 0), z = b[2];
      const R = a.reach, front = R ? Math.min(1.2, R.t * p.bendSpeed) : -1, back = R && R.done >= 0 ? smooth(Math.min(1, R.done)) : 1;
      const line = [[x, y, z, pitch, yaw]];
      if (R) pitch = -0.35 + 0.25 * (1 - back);
      for (let k = 0; k < n; k++) {
        const s = (k + 0.5) / n;
        let kap = p.curl * stiffGain(s, p.taper, p.power) / S;          // 4장: 끝으로 갈수록 더 말림 (위로)
        kap = Math.min(kap, 9 / S);
        if (R) {                                                        // 3장: 굽은 곳이 지나간 자리는 곧게
          const m = s < front ? back : 1;
          kap = kap * m + 5 * Math.exp(-(((s - front) / 0.1) ** 2)) * (1 - back) / S;
        }
        pitch += kap * ds;
        const cp = Math.cos(pitch);
        x += ds * cp * Math.cos(yaw); y += ds * Math.sin(pitch); z += ds * cp * Math.sin(yaw);
        const th = 0.16 * S * radiusAt(s, p.taper);
        if (y < th) y = th;                                             // 바닥 아래로는 못 감
        line.push([x, y, z, pitch, yaw]);
      }
      a.line = line;
    }
  }
}

// ── 바다 바닥(놀이터) ─────────────────────────────────────────────────────
function fibSphere(M) {
  const a = new Float32Array(M * 3), g = Math.PI * (3 - Math.sqrt(5));
  for (let i = 0; i < M; i++) {
    const y = 1 - 2 * (i + 0.5) / M, r = Math.sqrt(1 - y * y), th = g * i;
    a[i * 3] = r * Math.cos(th); a[i * 3 + 1] = y; a[i * 3 + 2] = r * Math.sin(th);
  }
  return a;
}
const FIB = new Map();
const fib = M => { if (!FIB.has(M)) FIB.set(M, fibSphere(M)); return FIB.get(M); };

export class Tank {
  constructor(params = {}, opt = {}) {
    this.p = Object.assign({}, DEFAULTS, params);
    this.seed = opt.seed ?? 7;
    this.start = opt.count ?? 1;
    this.foodCount = opt.food ?? 3;
    this.cap = opt.capacity ?? 120000;
    this.position = new Float32Array(this.cap * 3);
    this.normal = new Float32Array(this.cap * 3);
    this.color = new Float32Array(this.cap * 3);
    this.size = new Float32Array(this.cap);
    this.glyph = new Float32Array(this.cap);
    this.kind = new Float32Array(this.cap);
    this.count = 0;
    this.show = { skin: 1, sucker: 1, eye: 1, food: 1, floor: 1 };
    this.rebuild();
  }
  rebuild() {
    const R = rng(this.seed);
    this.radius = this.start > 1 ? 16 : 11;
    this.nextId = 0; this.time = 0;
    this.cells = [];
    for (let i = 0; i < this.start; i++) {
      const a = R() * 6.283, rr = i ? 4 + R() * (this.radius - 8) : 0;
      this.cells.push(new Octopus(this, { pos: [Math.cos(a) * rr, 0, Math.sin(a) * rr] }));
    }
    this.foods = [];
    this.rand = R;
    for (let i = 0; i < this.foodCount; i++) this.addFood(R);
    for (const c of this.cells) c.shape();
    this.write();
  }
  addFood(R = this.rand) {
    const a = R() * 6.283, rr = 3 + R() * (this.radius - 5);
    this.foods.push({ x: Math.cos(a) * rr, z: Math.sin(a) * rr, id: this.nextId++ });
  }
  get main() { return this.cells[0]; }
  get eaten() { return this.cells.reduce((s, c) => s + c.eaten, 0); }
  step(dt) {
    this.time += dt;
    for (const c of this.cells) c.step(dt);
    if (this.foods.some(f => f.eaten)) { this.foods = this.foods.filter(f => !f.eaten); while (this.foods.length < this.foodCount) this.addFood(); }
    this.write();
  }
  // 점을 버퍼에 쓰기
  write() {
    const p = this.p, det = p.detail * (this.cells.length > 1 ? 0.75 : 1);
    let o = 0;
    const P = this.position, N = this.normal, C = this.color, Z = this.size, G = this.glyph, K = this.kind, cap = this.cap;
    const put = (x, y, z, nx, ny, nz, col, sz, gl, kd, br = 1) => {
      if (o >= cap) return;
      P[o * 3] = x; P[o * 3 + 1] = y; P[o * 3 + 2] = z; N[o * 3] = nx; N[o * 3 + 1] = ny; N[o * 3 + 2] = nz;
      C[o * 3] = col[0] * br; C[o * 3 + 1] = col[1] * br; C[o * 3 + 2] = col[2] * br; Z[o] = sz; G[o] = gl; K[o] = kd; o++;
    };
    for (const c of this.cells) {
      const S = c.S, h = c.heading;
      // 머리(외투막): 뒤쪽 위로 길쭉한 달걀. 숨 쉬듯 부풀었다 줄어듦
      if (this.show.skin) {
        const M = Math.round(1100 * det * S * S), D = fib(M), br = 1 + 0.05 * Math.sin(c.t * 2.2);
        const ax = [0.62 * S * br, 0.58 * S * br, 0.8 * S * br];
        const ch = Math.cos(h), sh = Math.sin(h);
        const cxm = c.pos[0] - ch * 0.35 * S, cym = 0.95 * S + (c.bob || 0), czm = c.pos[2] - sh * 0.35 * S;
        for (let i = 0; i < M; i++) {
          const u = D[i * 3], v = D[i * 3 + 1], w = D[i * 3 + 2];          // u: 옆, v: 위, w: 앞뒤
          if (v < -0.55) continue;
          const back = -w * ax[2], up = v * ax[1] + Math.max(0, -w) * 0.35 * S, side = u * ax[0];
          const x = cxm + ch * back - sh * side, z = czm + sh * back + ch * side, y = cym + up;
          const nu = u / ax[0], nv = v / ax[1], nw = -w / ax[2], nl = Math.hypot(nu, nv, nw) || 1;
          put(x, y, z, (ch * nw - sh * nu) / nl, nv / nl, (sh * nw + ch * nu) / nl, c.tint, 1, Math.floor(hash(c.id, 1, i) * 10), KIND.SKIN);
        }
      }
      // 눈: 앞쪽 양옆의 호박색 모음 공
      if (this.show.eye) for (const sd of [-1, 1]) {
        const D = fib(40), ex = c.pos[0] + Math.cos(h) * 0.28 * S - Math.sin(h) * sd * 0.4 * S, ez = c.pos[2] + Math.sin(h) * 0.28 * S + Math.cos(h) * sd * 0.4 * S;
        for (let i = 0; i < 40; i++) put(ex + D[i * 3] * 0.12 * S, 0.95 * S + D[i * 3 + 1] * 0.12 * S + (c.bob || 0), ez + D[i * 3 + 2] * 0.12 * S, D[i * 3], D[i * 3 + 1], D[i * 3 + 2], [1.0, 0.82, 0.35], 0.9, 24 + (i % 8), KIND.EYE);
      }
      // 팔: 중심선 둘레에 고리 모양으로 자음, 아랫면에 빨판(ㅇ) 두 줄
      for (const a of c.arms) {
        const ln = a.line, n = ln.length - 1;
        const sub = Math.max(1, Math.round(44 / n * det));                // 마디 하나를 몇 고리로 그릴까
        for (let k = 0; k < n; k++) for (let q = 0; q < sub; q++) {
          const u = q / sub, A = ln[k], B = ln[k + 1];
          const x0 = A[0] + (B[0] - A[0]) * u, y0 = A[1] + (B[1] - A[1]) * u, z0 = A[2] + (B[2] - A[2]) * u;
          const pitch = B[3], yaw = B[4];
          const tx = Math.cos(pitch) * Math.cos(yaw), ty = Math.sin(pitch), tz = Math.cos(pitch) * Math.sin(yaw);
          const sx = -Math.sin(yaw), sz = Math.cos(yaw);                    // 옆 방향 (수평)
          const ux = ty * sz, uy = tz * sx - tx * sz, uz = -ty * sx;        // 위 방향 = 앞 × 옆
          const s = (k + u) / n, rad = 0.16 * S * radiusAt(s, p.taper);
          const m = Math.max(4, Math.round(11 * det * radiusAt(s, p.taper)));
          if (this.show.skin) for (let j = 0; j < m; j++) {
            const th = (j + 0.5 * (q % 2)) / m * 6.283, cs = Math.cos(th), sn = Math.sin(th);
            if (sn < -0.55) continue;                                       // 아랫면 가운데는 빨판 자리
            const nx = sx * cs + ux * sn, ny = uy * sn, nz = sz * cs + uz * sn;
            put(x0 + nx * rad, y0 + ny * rad, z0 + nz * rad, nx, ny, nz, c.tint, 0.85, 10 + Math.floor(hash(c.id * 31 + a.i, k * 8 + q, j) * 14), KIND.SKIN);
          }
          if (this.show.sucker && q % 2 === 0) for (const sd of [-0.42, 0.42]) {
            const cs = Math.sin(sd), sn = -Math.cos(sd);
            const nx = sx * cs + ux * sn, ny = uy * sn, nz = sz * cs + uz * sn;
            put(x0 + nx * rad * 1.02, y0 + ny * rad * 1.02, z0 + nz * rad * 1.02, nx, ny, nz, [1.0, 0.86, 0.78], 0.7 + 0.5 * radiusAt(s, p.taper), SUCKER, KIND.SUCKER);
          }
        }
      }
    }
    // 먹이: 작은 빛 알갱이 (새우)
    if (this.show.food) for (const f of this.foods) {
      const D = fib(48), pulse = 1 + 0.15 * Math.sin(this.time * 3 + f.id);
      for (let i = 0; i < 48; i++) put(f.x + D[i * 3] * 0.2 * pulse, 0.2 + D[i * 3 + 1] * 0.2 * pulse, f.z + D[i * 3 + 2] * 0.2 * pulse, D[i * 3], D[i * 3 + 1], D[i * 3 + 2], [0.55, 1.0, 0.85], 0.6, 28 + (i % 4), KIND.FOOD);
    }
    // 바닥 테두리와 모래 알갱이
    if (this.show.floor) {
      for (let i = 0; i < 400; i++) { const a = i / 400 * 6.283; put(Math.cos(a) * this.radius, 0.02, Math.sin(a) * this.radius, 0, 1, 0, [0.45, 0.62, 0.8], 0.7, i % 10, KIND.FLOOR); }
      for (let i = 0; i < 500; i++) { const a = hash(i, 5) * 6.283, r = Math.sqrt(hash(i, 6)) * this.radius; put(Math.cos(a) * r, 0.01, Math.sin(a) * r, 0, 1, 0, [0.6, 0.6, 0.7], 0.5, 10 + (i % 14), KIND.FLOOR, 0.5); }
    }
    this.count = o;
  }
}
