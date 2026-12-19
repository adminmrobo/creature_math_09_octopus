// octopus-render.js — 엔진이 계산한 점들을 글자로 그리기 (Three.js)
// 머리는 숫자, 팔 살갗은 자음, 빨판은 ㅇ, 눈은 모음. 가장자리 빛과 빛 번짐이 여기 들어 있다.
import * as THREE from 'three';
import { OrbitControls } from 'three/addons/controls/OrbitControls.js';
import { EffectComposer } from 'three/addons/postprocessing/EffectComposer.js';
import { RenderPass } from 'three/addons/postprocessing/RenderPass.js';
import { UnrealBloomPass } from 'three/addons/postprocessing/UnrealBloomPass.js';
import { GLYPHS } from './octopus-core.js';

const COLS = 8, ROWS = 4, CELL = 64;

function glyphAtlas() {
  const c = document.createElement('canvas');
  c.width = COLS * CELL; c.height = ROWS * CELL;
  const g = c.getContext('2d');
  g.fillStyle = '#fff'; g.textAlign = 'center'; g.textBaseline = 'middle';
  g.font = "700 50px 'Noto Sans KR','Noto Sans CJK KR','Apple SD Gothic Neo','Malgun Gothic',sans-serif";
  [...GLYPHS].forEach((ch, i) => g.fillText(ch, (i % COLS + 0.5) * CELL, (Math.floor(i / COLS) + 0.54) * CELL));
  const t = new THREE.CanvasTexture(c);
  t.colorSpace = THREE.NoColorSpace; t.generateMipmaps = true; t.minFilter = THREE.LinearMipmapLinearFilter;
  return t;
}

function scopeBackground() {                // 깊은 바다: 위가 밝고 아래가 어두운 남색
  const c = document.createElement('canvas');
  c.width = 512; c.height = 512;
  const g = c.getContext('2d');
  const grd = g.createRadialGradient(256, 220, 20, 256, 256, 380);
  grd.addColorStop(0, '#123a5a'); grd.addColorStop(0.5, '#0a1f36'); grd.addColorStop(1, '#02060e');
  g.fillStyle = grd; g.fillRect(0, 0, 512, 512);
  const t = new THREE.CanvasTexture(c);
  t.colorSpace = THREE.NoColorSpace;
  return t;
}

const VERT = /* glsl */`
attribute vec3 aNormal; attribute vec3 aColor; attribute float aSize; attribute float aGlyph; attribute float aKind;
uniform float uFresnel; uniform float uFilm; uniform float uScale; uniform float uShade; uniform float uColorMix;
varying vec3 vColor; varying float vGlyph;
void main(){
  vec4 mv = modelViewMatrix * vec4(position, 1.0);
  vec3 n = normalize(normalMatrix * aNormal);
  vec3 view = normalize(-mv.xyz);
  // 가장자리 빛: 눈 방향과 바깥 방향이 덜 맞을수록(내적이 작을수록) 밝게
  float ndv = abs(dot(n, view));
  float f = pow(1.0 - ndv, uFresnel);
  float surf = step(aKind, 0.5);                                       // 살갗에만 적용
  vec3 film = 0.5 + 0.5 * cos(6.2831 * (vec3(0.0, 0.33, 0.67) + f * 0.8 + 0.35));
  vec3 c = mix(aColor, aColor * 0.6 + film * 0.5, uFilm * surf);
  float b = mix(1.0, mix(0.6, 0.18 + 1.6 * f, uShade), surf);
  if (aKind > 0.5 && aKind < 1.5) b = 1.1;                            // 빨판
  if (aKind > 1.5 && aKind < 2.5) b = 1.6;                            // 눈
  if (aKind > 2.5 && aKind < 3.5) b = 2.2;                            // 먹이
  if (aKind > 3.5) b = 0.5;                                           // 바닥
  c = mix(vec3(0.80, 0.92, 0.90), c, uColorMix);
  float dist = -mv.z;
  float haze = clamp(1.25 - dist / 70.0, 0.45, 1.0);
  vColor = c * b * haze * 0.27;
  vGlyph = aGlyph;
  gl_PointSize = max(2.2, aSize * uScale * 0.085 / dist);
  vColor *= min(1.0, aSize * uScale * 0.085 / dist / 2.2) * 0.6 + 0.4;
  gl_Position = projectionMatrix * mv;
}`;

const FRAG = /* glsl */`
uniform sampler2D uAtlas;
varying vec3 vColor; varying float vGlyph;
void main(){
  float col = mod(vGlyph, ${COLS}.0), row = floor(vGlyph / ${COLS}.0);
  vec2 uv = vec2((col + gl_PointCoord.x) / ${COLS}.0, 1.0 - (row + gl_PointCoord.y) / ${ROWS}.0);
  float a = texture2D(uAtlas, uv).r;
  if (a < 0.02) discard;
  gl_FragColor = vec4(vColor, a);
}`;

export function createView(container, tank, opt = {}) {
  const renderer = new THREE.WebGLRenderer({ antialias: false, preserveDrawingBuffer: !!opt.capture });
  renderer.setPixelRatio(opt.pixelRatio ?? Math.min(window.devicePixelRatio || 1, 2));
  renderer.outputColorSpace = THREE.LinearSRGBColorSpace;
  container.appendChild(renderer.domElement);

  const scene = new THREE.Scene();
  scene.background = scopeBackground();
  const camera = new THREE.PerspectiveCamera(38, 1, 0.1, 200);
  camera.position.set(0, 5.2, 7.2);

  const controls = new OrbitControls(camera, renderer.domElement);
  controls.enableDamping = true;
  controls.target.set(0, 0.3, 0);
  controls.minDistance = 1.0; controls.maxDistance = 40;
  controls.maxPolarAngle = Math.PI * 0.49;            // 바닥 밑으로는 못 들어가게

  const uniforms = {
    uAtlas: { value: glyphAtlas() },
    uFresnel: { value: tank.p.fresnel }, uFilm: { value: tank.p.film },
    uScale: { value: 500 }, uShade: { value: 1 }, uColorMix: { value: 1 },
  };
  new THREE.TextureLoader().load(new URL('../img/glyph_atlas.png', import.meta.url).href, t => {
    t.colorSpace = THREE.NoColorSpace; t.generateMipmaps = true; t.minFilter = THREE.LinearMipmapLinearFilter;
    uniforms.uAtlas.value = t;            // 한글 글꼴이 없는 기기에서도 자모가 깨지지 않게
  }, undefined, () => {});
  const mat = new THREE.ShaderMaterial({ uniforms, vertexShader: VERT, fragmentShader: FRAG, transparent: true, depthWrite: false, blending: THREE.AdditiveBlending });

  const geo = new THREE.BufferGeometry();
  const A = (arr, n) => new THREE.BufferAttribute(arr, n).setUsage(THREE.DynamicDrawUsage);
  geo.setAttribute('position', A(tank.position, 3));
  geo.setAttribute('aNormal', A(tank.normal, 3));
  geo.setAttribute('aColor', A(tank.color, 3));
  geo.setAttribute('aSize', A(tank.size, 1));
  geo.setAttribute('aGlyph', A(tank.glyph, 1));
  geo.setAttribute('aKind', A(tank.kind, 1));
  geo.boundingSphere = new THREE.Sphere(new THREE.Vector3(), 1e4);
  const points = new THREE.Points(geo, mat);
  points.frustumCulled = false;
  scene.add(points);

  // 물속에 떠다니는 작은 알갱이 (바다 눈)
  const SN = 500, dust = new Float32Array(SN * 3);
  for (let i = 0; i < SN; i++) { const a = Math.random() * 6.283, r = Math.sqrt(Math.random()) * 12; dust[i * 3] = Math.cos(a) * r; dust[i * 3 + 1] = 0.05 + Math.random() * 3; dust[i * 3 + 2] = Math.sin(a) * r; }
  const dustGeo = new THREE.BufferGeometry();
  dustGeo.setAttribute('position', new THREE.BufferAttribute(dust, 3));
  scene.add(new THREE.Points(dustGeo, new THREE.PointsMaterial({ color: 0x6f8fb6, size: 0.03, transparent: true, opacity: 0.5, depthWrite: false })));

  const composer = new EffectComposer(renderer);
  composer.addPass(new RenderPass(scene, camera));
  const bloom = new UnrealBloomPass(new THREE.Vector2(256, 256), tank.p.glow, 0.42, 0.3);
  composer.addPass(bloom);

  let fitted = false;
  function resize() {
    const w = container.clientWidth, h = container.clientHeight;
    if (!fitted && !opt.capture && w / h < 0.8) {
      const k = Math.pow(0.8 / (w / h), 0.85);
      camera.position.sub(controls.target).multiplyScalar(k).add(controls.target);
    }
    fitted = true;
    renderer.setSize(w, h, false);
    renderer.domElement.style.width = w + 'px'; renderer.domElement.style.height = h + 'px';
    composer.setSize(w, h);
    camera.aspect = w / h; camera.updateProjectionMatrix();
    uniforms.uScale.value = renderer.getDrawingBufferSize(new THREE.Vector2()).y / (2 * Math.tan(THREE.MathUtils.degToRad(camera.fov / 2)));
  }
  resize();

  let follow = true, followAll = false;
  function render(dt = 1 / 30) {
    for (let i = 0; i < SN; i++) { dust[i * 3] += Math.sin(i + performance.now() * 0.0002) * 0.002; }
    dustGeo.attributes.position.needsUpdate = true;
    for (const k of ['position', 'aNormal', 'aColor', 'aSize', 'aGlyph', 'aKind']) { const a = geo.attributes[k]; a.needsUpdate = true; a.clearUpdateRanges?.(); }
    geo.setDrawRange(0, tank.count);
    uniforms.uFresnel.value = tank.p.fresnel; uniforms.uFilm.value = tank.p.film; bloom.strength = tank.p.glow;
    if (follow && tank.cells.length) {                     // 카메라가 문어(여럿이면 무리 가운데)를 부드럽게 따라감
      let mx = 0, mz = 0;
      if (followAll) { for (const c of tank.cells) { mx += c.pos[0]; mz += c.pos[2]; } mx /= tank.cells.length; mz /= tank.cells.length; }
      else { mx = tank.main.pos[0]; mz = tank.main.pos[2]; }
      const tg = controls.target, dx = (mx - tg.x) * 0.03, dz = (mz - tg.z) * 0.03;
      tg.x += dx; tg.z += dz; camera.position.x += dx; camera.position.z += dz;
    }
    controls.update();
    composer.render();
  }

  return {
    renderer, scene, camera, controls, bloom, composer, resize, render, uniforms, geo,
    attach() {},
    setFollow(v, all = false) { follow = v; followAll = all; },
    zoomTo(dist) {
      if (tank.cells.length) {                              // 보는 곳을 곧장 문어(무리 가운데)로
        let mx = 0, mz = 0; const cs = followAll ? tank.cells : [tank.main];
        for (const c of cs) { mx += c.pos[0]; mz += c.pos[2]; }
        const tg = controls.target, dx = mx / cs.length - tg.x, dz = mz / cs.length - tg.z;
        tg.x += dx; tg.z += dz; camera.position.x += dx; camera.position.z += dz;
      }
      const dir = camera.position.clone().sub(controls.target).normalize();
      camera.position.copy(controls.target).addScaledVector(dir, dist);
    },
  };
}
