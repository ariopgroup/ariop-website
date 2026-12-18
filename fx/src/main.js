// Glow effects for ariop.co.uk. The pages are complete without this file: it only adds motion.
// - Scroll reveals and number count-up (GSAP), cards that lift under the pointer (Motion)
// - Moving background, 3D "A", division objects and the liquid-metal A (loaded only where WebGL works)
// - A "Pause motion" button; "reduce motion" in the visitor's settings turns all movement off.
import gsap from 'gsap';
import { ScrollTrigger } from 'gsap/ScrollTrigger';
import { animate, hover } from 'motion';
import { fx } from './store.js';

gsap.registerPlugin(ScrollTrigger);

const reduceQuery = window.matchMedia('(prefers-reduced-motion: reduce)');
let saved = null;
try { saved = localStorage.getItem('ariop-motion'); } catch { /* storage blocked */ }
fx.set({ reduced: reduceQuery.matches, paused: saved === 'off' });
reduceQuery.addEventListener?.('change', (e) => fx.set({ reduced: e.matches }));

// ---------- pause button
const btn = document.createElement('button');
btn.type = 'button';
btn.className = 'fx-pause';
const label = () => {
  const s = fx.get();
  btn.textContent = s.reduced ? 'Motion off' : s.paused ? 'Play motion' : 'Pause motion';
  btn.setAttribute('aria-pressed', String(!s.moving));
  btn.disabled = s.reduced;
  btn.title = s.reduced ? 'Motion is off because of your device settings' : '';
};
btn.addEventListener('click', () => {
  const paused = !fx.get().paused;
  fx.set({ paused });
  try { localStorage.setItem('ariop-motion', paused ? 'off' : 'on'); } catch { /* ignore */ }
});
fx.subscribe(label);
label();
document.body.appendChild(btn);

// ---------- scroll reveals (only when motion is on; content is visible without them)
let ctx = null;
const REVEAL = 'main section .head, main .row, main .card, main .market, main .value, main .steps li, main .callout, main .emails div, main .stat, main .prose, main .legal > h2, main .feature, main .tile, main .center-head, main .showcase, main .quote-card, main .product';
function startMotion() {
  ctx = gsap.context(() => {
    gsap.utils.toArray(REVEAL).forEach((el) => {
      if (el.getBoundingClientRect().top < window.innerHeight * 0.9) return; // already on screen
      gsap.from(el, { y: 36, opacity: 0, duration: 0.9, ease: 'power3.out', scrollTrigger: { trigger: el, start: 'top 90%', once: true } });
    });
    gsap.utils.toArray('[data-count]').forEach((el) => {
      const end = +el.dataset.count, o = { v: 0 };
      gsap.to(o, { v: end, duration: 1.4, ease: 'power2.out', scrollTrigger: { trigger: el, start: 'top 92%', once: true },
        onUpdate: () => { el.textContent = Math.round(o.v); }, onComplete: () => { el.textContent = end; } });
    });
  });
}
function stopMotion() { ctx?.revert(); ctx = null; document.querySelectorAll('[data-count]').forEach((el) => { el.textContent = el.dataset.count; }); }

if (fx.get().moving) startMotion();

// ---------- cards lift gently under the pointer (Motion)
hover('main .card, main .market, main .media', (el) => {
  if (!fx.get().moving) return;
  animate(el, { y: -6 }, { type: 'spring', stiffness: 300, damping: 22 });
  return () => animate(el, { y: 0 }, { type: 'spring', stiffness: 300, damping: 22 });
});
let wasMoving = fx.get().moving;
fx.subscribe((s) => { if (s.moving === wasMoving) return; wasMoving = s.moving; s.moving ? startMotion() : stopMotion(); });

// ---------- product pictures tilt in 3D toward the pointer (mouse or pen; the still pose is in styles.css)
document.querySelectorAll('[data-tilt]').forEach((card) => {
  const pic = card.querySelector('.product-pic');
  if (!pic) return;
  card.addEventListener('pointermove', (e) => {
    if (!fx.get().moving || e.pointerType === 'touch') return;
    const r = card.getBoundingClientRect();
    const x = (e.clientX - r.left) / r.width, y = (e.clientY - r.top) / r.height;
    card.classList.add('tilting');
    pic.style.setProperty('--ry', `${(x - 0.5) * 16}deg`);
    pic.style.setProperty('--rx', `${(0.5 - y) * 12}deg`);
    pic.style.setProperty('--gx', `${x * 100}%`);
    pic.style.setProperty('--gy', `${y * 100}%`);
  });
  card.addEventListener('pointerleave', () => {
    card.classList.remove('tilting');
    ['--rx', '--ry', '--gx', '--gy'].forEach((v) => pic.style.removeProperty(v));
  });
});

// ---------- WebGL effects
function hasWebGL() {
  try { const c = document.createElement('canvas'); return !!(c.getContext('webgl2') || c.getContext('webgl')); } catch { return false; }
}
if (!hasWebGL()) document.documentElement.classList.add('no-gl');
else if (document.querySelector('[data-fx]')) {
  import('./islands.jsx').then((m) => m.mount()).catch(() => document.documentElement.classList.add('no-gl'));
}

// ---------- Puddle Meadow clips: play only on wider screens, while on screen and while motion is on.
// Phones and "reduce motion" keep the still (poster); the video file is never fetched for them.
const wide = window.matchMedia('(min-width: 641px)');
const clips = [...document.querySelectorAll('video[data-clip]')];
const inView = new Set();
const syncClips = () => clips.forEach((v) => {
  if (fx.get().moving && wide.matches && inView.has(v)) v.play().catch(() => {});
  else v.pause();
});
if (clips.length) {
  const io = new IntersectionObserver((entries) => {
    entries.forEach((e) => (e.isIntersecting ? inView.add(e.target) : inView.delete(e.target)));
    syncClips();
  }, { rootMargin: '100px' });
  clips.forEach((v) => io.observe(v));
  fx.subscribe(syncClips);
  wide.addEventListener?.('change', syncClips);
}
