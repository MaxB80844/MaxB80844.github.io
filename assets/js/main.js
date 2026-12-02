// =========================================================
// Animation engine — anime.js v4 + Lenis smooth scroll
// =========================================================
import { animate, createTimeline, stagger, utils } from "https://cdn.jsdelivr.net/npm/animejs@4.0.2/+esm";

const reduced = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
const finePointer = window.matchMedia("(hover: hover) and (pointer: fine)").matches;
const $ = (s, el = document) => el.querySelector(s);
const $$ = (s, el = document) => [...el.querySelectorAll(s)];

// ---------- smooth scroll ----------
let lenis = null;
if (!reduced && window.Lenis) {
  lenis = new window.Lenis({ lerp: 0.09, smoothWheel: true });
  const raf = (t) => { lenis.raf(t); requestAnimationFrame(raf); };
  requestAnimationFrame(raf);
}
const scrollY = () => window.scrollY;

// ---------- images: only swap in a photo once it actually loads ----------
$$("[data-src]").forEach((el) => {
  const img = new Image();
  img.onload = () => { el.style.backgroundImage = `url("${el.dataset.src}")`; };
  img.src = el.dataset.src;
});

// ---------- text splitting ----------
function splitChars(el) {
  el.querySelectorAll(".line > span").forEach((span) => {
    const nodes = [...span.childNodes];
    span.textContent = "";
    nodes.forEach((node) => {
      const text = node.textContent;
      const cls = node.nodeType === 1 ? node.className : span.className;
      [...text].forEach((ch) => {
        const c = document.createElement("span");
        c.className = `char ${cls}`.trim();
        c.textContent = ch === " " ? " " : ch;
        span.appendChild(c);
      });
    });
  });
  return $$(".char", el);
}

function splitWords(el) {
  const words = el.innerHTML.trim().split(/\s+/);
  el.innerHTML = words.map((w) => `<span class="w"><span>${w}</span></span>`).join(" ");
  return $$(".w > span", el);
}

// ---------- page transition wipe ----------
const wipe = document.createElement("div");
wipe.className = "wipe";
wipe.innerHTML = "<i></i>".repeat(5);
document.body.appendChild(wipe);
const wipeBars = $$("i", wipe);

function wipeIn() {
  if (reduced) return;
  utils.set(wipeBars, { scaleY: 1, transformOrigin: "50% 0%" });
  animate(wipeBars, { scaleY: [1, 0], duration: 800, delay: stagger(60), ease: "inOutExpo" });
}

document.addEventListener("click", (e) => {
  const a = e.target.closest("a");
  if (!a || reduced) return;
  const url = new URL(a.href, location.href);
  const internal = url.origin === location.origin && !a.target && !a.hasAttribute("download")
    && url.pathname !== location.pathname && !url.href.startsWith("mailto") && /\.html$|\/$/.test(url.pathname);
  if (!internal || e.metaKey || e.ctrlKey) return;
  e.preventDefault();
  utils.set(wipeBars, { transformOrigin: "50% 100%" });
  animate(wipeBars, {
    scaleY: [0, 1], duration: 650, delay: stagger(50), ease: "inOutExpo",
    onComplete: () => { location.href = a.href; },
  });
});
window.addEventListener("pageshow", (e) => { if (e.persisted) utils.set(wipeBars, { scaleY: 0 }); });

// ---------- mobile menu ----------
const menu = $(".mobile-menu");
const openMenu = () => {
  menu.style.visibility = "visible";
  animate(menu, { clipPath: ["inset(0 0 100% 0)", "inset(0 0 0% 0)"], duration: 700, ease: "inOutExpo" });
  animate($$("a", menu), { translateY: [60, 0], opacity: [0, 1], delay: stagger(70, { start: 250 }), duration: 800, ease: "outExpo" });
  lenis?.stop();
};
const closeMenu = () => {
  animate(menu, {
    clipPath: ["inset(0 0 0% 0)", "inset(0 0 100% 0)"], duration: 600, ease: "inOutExpo",
    onComplete: () => { menu.style.visibility = "hidden"; },
  });
  lenis?.start();
};
$(".menu-btn")?.addEventListener("click", openMenu);
$(".mobile-menu .close")?.addEventListener("click", closeMenu);

// ---------- cursor + magnetic buttons ----------
if (finePointer && !reduced) {
  const cursor = document.createElement("div");
  cursor.className = "cursor";
  document.body.appendChild(cursor);
  let cx = innerWidth / 2, cy = innerHeight / 2, tx = cx, ty = cy;
  addEventListener("mousemove", (e) => { tx = e.clientX; ty = e.clientY; });
  (function loop() {
    cx += (tx - cx) * 0.2; cy += (ty - cy) * 0.2;
    cursor.style.transform = `translate(${cx}px, ${cy}px)`;
    requestAnimationFrame(loop);
  })();
  $$("a, button, .photo").forEach((el) => {
    el.addEventListener("mouseenter", () => cursor.classList.add("big"));
    el.addEventListener("mouseleave", () => cursor.classList.remove("big"));
  });

  $$(".btn").forEach((btn) => {
    btn.addEventListener("mousemove", (e) => {
      const r = btn.getBoundingClientRect();
      const x = (e.clientX - r.left - r.width / 2) * 0.3;
      const y = (e.clientY - r.top - r.height / 2) * 0.4;
      animate(btn, { translateX: x, translateY: y, duration: 400, ease: "outQuad" });
    });
    btn.addEventListener("mouseleave", () => animate(btn, { translateX: 0, translateY: 0, duration: 900, ease: "outElastic(1, .4)" }));
  });
}

// ---------- Honolulu live clock ----------
const clockEls = $$("[data-hst]");
if (clockEls.length) {
  const fmt = new Intl.DateTimeFormat("en-US", { timeZone: "Pacific/Honolulu", hour: "2-digit", minute: "2-digit", second: "2-digit", hour12: false });
  const tick = () => clockEls.forEach((el) => (el.textContent = `HNL ${fmt.format(new Date())} HST`));
  tick(); setInterval(tick, 1000);
}

// ---------- HOME: loader + hero build sequence ----------
function heroIntro() {
  const title = $(".hero-title");
  if (!title) return;
  const chars = splitChars(title);
  const svg = $(".hero-svg");
  const strokes = $$(".draw", svg);
  strokes.forEach((p) => {
    const len = p.getTotalLength();
    p.style.strokeDasharray = len;
    p.style.strokeDashoffset = len;
  });
  if (reduced) {
    utils.set(chars, { translateY: 0 });
    strokes.forEach((p) => (p.style.strokeDashoffset = 0));
    utils.set($$(".window", svg), { opacity: 0.8 });
    utils.set("[data-reveal]", { opacity: 1, translateY: 0 });
    return;
  }
  const towers = $$(".tower", svg);
  utils.set(towers, { scaleY: 0 });

  const tl = createTimeline({ defaults: { ease: "outExpo" } });
  tl.add(strokes, { strokeDashoffset: [(el) => el.getTotalLength(), 0], duration: 2200, delay: stagger(120), ease: "inOutQuart" }, 0)
    .add(towers, { scaleY: [0, 1], duration: 1400, delay: stagger(70, { from: "center" }) }, 500)
    .add(chars, { translateY: ["110%", "0%"], rotate: [8, 0], duration: 1300, delay: stagger(28) }, 700)
    .add($$(".window", svg), { opacity: [0, 0.9], duration: 200, delay: stagger(25, { from: "random" }), ease: "linear" }, 1600)
    .add($$(".hero [data-reveal]"), { opacity: [0, 1], translateY: [30, 0], duration: 1100, delay: stagger(90) }, 1300);

  // crane jib keeps slewing slowly, like a real tower crane over Kaka'ako
  animate(".crane-jib", { rotate: [-6, 6], duration: 7000, alternate: true, loop: true, ease: "inOutSine" });
}

function runLoader(done) {
  const loader = $(".loader");
  if (!loader) return done();
  let seen = false;
  try { seen = sessionStorage.getItem("loaded") === "1"; sessionStorage.setItem("loaded", "1"); } catch (_) {}
  if (seen || reduced) { loader.remove(); return done(); }
  const count = $(".count", loader);
  const obj = { v: 0 };
  animate(obj, {
    v: 100, duration: 1800, ease: "inOutQuart", modifier: utils.round(0),
    onUpdate: () => (count.textContent = String(obj.v).padStart(3, "0")),
  });
  animate($(".bar i", loader), { scaleX: [0, 1], duration: 1800, ease: "inOutQuart" });
  setTimeout(() => {
    animate(loader, {
      clipPath: ["inset(0 0 0% 0)", "inset(0 0 100% 0)"], duration: 900, ease: "inOutExpo",
      onComplete: () => loader.remove(),
    });
    setTimeout(done, 250);
  }, 1950);
}

// ---------- INNER PAGES: headline rise ----------
function pageHeroIntro() {
  const h = $(".page-hero h1");
  if (!h) return;
  if (reduced) { utils.set("[data-reveal]", { opacity: 1, translateY: 0 }); return; }
  animate($$(".line > span", h), { translateY: ["110%", "0%"], rotate: [4, 0], duration: 1300, delay: stagger(110, { start: 350 }), ease: "outExpo" });
  animate($$(".page-hero [data-reveal]"), { opacity: [0, 1], translateY: [30, 0], duration: 1100, delay: stagger(90, { start: 700 }), ease: "outExpo" });
}

// ---------- scroll reveals ----------
function setupReveals() {
  $$(".reveal-words").forEach((el) => {
    const words = splitWords(el);
    if (!reduced) utils.set(words, { translateY: "105%" });
    el._words = words;
  });

  const io = new IntersectionObserver((entries) => {
    entries.forEach((entry) => {
      if (!entry.isIntersecting) return;
      const el = entry.target;
      io.unobserve(el);
      if (reduced) { utils.set(el, { opacity: 1, translateY: 0 }); return; }

      if (el._words) {
        animate(el._words, { translateY: ["105%", "0%"], duration: 1100, delay: stagger(22), ease: "outExpo" });
      } else if (el.classList.contains("photo")) {
        const curtain = $(".curtain", el);
        if (curtain) animate(curtain, { scaleY: [1, 0], duration: 1300, ease: "inOutExpo" });
        animate($$(".img, .fallback", el), { scale: [1.25, 1], duration: 1800, ease: "outExpo" });
      } else if (el.dataset.stagger !== undefined) {
        animate(el.children, { opacity: [0, 1], translateY: [40, 0], duration: 1100, delay: stagger(90), ease: "outExpo" });
        utils.set(el, { opacity: 1, translateY: 0 });
      } else {
        animate(el, { opacity: [0, 1], translateY: [40, 0], duration: 1200, ease: "outExpo" });
      }

      $$("[data-count]", el).concat(el.matches("[data-count]") ? [el] : []).forEach(countUp);
    });
  }, { threshold: 0.15, rootMargin: "0px 0px -8% 0px" });

  $$(".section [data-reveal], .reveal-words, .photo, .cta-band [data-reveal], .site-footer [data-reveal]").forEach((el) => {
    if (el.closest(".hero") || el.closest(".page-hero")) return;
    if (el.dataset.stagger !== undefined && !reduced) { utils.set(el.children, { opacity: 0 }); }
    io.observe(el);
  });
}

function countUp(el) {
  const target = parseFloat(el.dataset.count);
  const dec = (el.dataset.count.split(".")[1] || "").length;
  const obj = { v: 0 };
  if (reduced) { el.textContent = target.toFixed(dec); return; }
  animate(obj, {
    v: target, duration: 1800, ease: "outExpo",
    onUpdate: () => (el.textContent = obj.v.toFixed(dec)),
  });
}

// ---------- scroll-linked effects (parallax, marquee, timeline) ----------
function setupScrollFx() {
  if (reduced) return;
  const parallax = $$("[data-parallax]");
  const track = $(".marquee-track");
  const heroSvg = $(".hero-svg");
  const timeline = $(".timeline");
  const progress = timeline && $(".progress", timeline);

  let mx = 0, last = scrollY(), velocity = 0;
  if (track) track.innerHTML += track.innerHTML; // duplicate for seamless loop

  function frame() {
    const y = scrollY();
    velocity += ((y - last) - velocity) * 0.1;
    last = y;

    parallax.forEach((el) => {
      const r = el.parentElement.getBoundingClientRect();
      if (r.bottom < 0 || r.top > innerHeight) return;
      const p = (r.top + r.height / 2 - innerHeight / 2) / innerHeight;
      el.style.transform = `translate3d(0, ${p * -parseFloat(el.dataset.parallax || 12)}%, 0)`;
    });

    if (heroSvg && y < innerHeight * 1.2) {
      heroSvg.style.transform = `translate3d(0, ${y * 0.25}px, 0)`;
    }

    if (track) {
      mx -= 0.6 + Math.abs(velocity) * 0.25;
      const half = track.scrollWidth / 2;
      if (-mx > half) mx += half;
      track.style.transform = `translate3d(${mx}px,0,0) skewX(${utils.clamp(-velocity * 0.4, -12, 12)}deg)`;
    }

    if (progress) {
      const r = timeline.getBoundingClientRect();
      const p = utils.clamp((innerHeight * 0.6 - r.top) / r.height, 0, 1);
      progress.style.transform = `scaleY(${p})`;
    }
    requestAnimationFrame(frame);
  }
  requestAnimationFrame(frame);
}

// ---------- project hover preview ----------
function setupProjectPreview() {
  const list = $(".proj-list");
  if (!list || !finePointer || reduced) return;
  const prev = document.createElement("div");
  prev.className = "proj-preview";
  prev.innerHTML = '<div class="fallback"></div><div class="img"></div>';
  document.body.appendChild(prev);
  const fb = $(".fallback", prev), img = $(".img", prev);
  let x = 0, y = 0, px = 0, py = 0;
  addEventListener("mousemove", (e) => { x = e.clientX; y = e.clientY; });
  (function loop() {
    px += (x - px) * 0.12; py += (y - py) * 0.12;
    prev.style.left = px + 120 + "px"; prev.style.top = py + "px";
    requestAnimationFrame(loop);
  })();
  $$(".proj", list).forEach((p) => {
    p.addEventListener("mouseenter", () => {
      fb.className = "fallback " + (p.dataset.fb || "fb-concrete");
      img.style.backgroundImage = "";
      if (p.dataset.img) { const i = new Image(); i.onload = () => (img.style.backgroundImage = `url("${p.dataset.img}")`); i.src = p.dataset.img; }
      animate(prev, { opacity: 1, scale: 1, duration: 500, ease: "outExpo" });
    });
    p.addEventListener("mouseleave", () => animate(prev, { opacity: 0, scale: 0.8, duration: 400, ease: "outExpo" }));
  });
}

// ---------- boot ----------
document.documentElement.classList.add("ready");
wipeIn();
setupReveals();
setupScrollFx();
setupProjectPreview();
if ($(".hero")) runLoader(heroIntro);
else pageHeroIntro();
