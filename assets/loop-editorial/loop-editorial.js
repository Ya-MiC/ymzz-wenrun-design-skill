// SPDX-License-Identifier: MIT
// wenrun「loop editorial」behaviour recipes. Derived from Ya-MiC/ymzz-loop
// product@ed40e7e site/app.js (lines in references/loop-editorial.md).
// No dependency, no network, CSP-safe (no inline style attributes, no eval).
(function () {
  "use strict";
  const reduce = matchMedia("(prefers-reduced-motion: reduce)").matches;
  const $ = (s, r = document) => r.querySelector(s);
  const $$ = (s, r = document) => [...r.querySelectorAll(s)];
  document.documentElement.classList.add("js");

  // 1+2. Nav capsule + reading progress. The capsule keeps the hero width while
  // the first screen is visible, then eases to the content width over ~96px.
  function navCapsule(nav = $(".le-nav"), hero = $("[data-le-hero]"), bar = $(".le-readbar")) {
    const root = document.documentElement; let ticking = false, frozen = 0;
    const measure = (resize) => {
      if (!nav || !hero) return;
      if (!resize && scrollY > 8 && frozen) return; // freeze while scrolled: no reflow loop
      const w = Math.round(hero.getBoundingClientRect().width); if (w > 160) frozen = w;
      nav.style.setProperty("--nav-hero-w", frozen + "px");
    };
    const apply = () => {
      ticking = false; measure(false);
      const max = Math.max(1, root.scrollHeight - innerHeight), p = Math.min(1, Math.max(0, scrollY / max));
      if (bar) { bar.style.setProperty("--read-p", p.toFixed(4)); bar.setAttribute("aria-valuenow", String(Math.round(p * 100))); }
      if (nav && hero) {
        const hb = hero.getBoundingClientRect().bottom;
        const np = reduce ? 1 : hb > 0 ? 0 : Math.min(1, -hb / 96);
        nav.style.setProperty("--nav-p", np.toFixed(4));
        nav.classList.toggle("is-scrolled", np > 0.02);
      }
    };
    const onScroll = () => { if (!ticking) { ticking = true; requestAnimationFrame(apply); } };
    addEventListener("scroll", onScroll, { passive: true });
    addEventListener("resize", () => { frozen = 0; measure(true); onScroll(); }, { passive: true });
    apply();
  }

  // 3. Section spy: the bottom capsule lists sections that carry data-spy.
  // Labels are read from text that already exists on the page (data-spy-from),
  // so the spy adds no new copy. Current section = largest visible ratio inside
  // a band from 28% to 55% of the viewport.
  function sectionSpy(nav = $(".le-spy")) {
    const secs = $$("[data-spy]"); if (!nav || !secs.length) { if (nav) nav.hidden = true; return; }
    const ol = nav.querySelector("ol") || nav.appendChild(document.createElement("ol"));
    const labelOf = (s) => { const src = s.getAttribute("data-spy-from"); const el = src ? s.querySelector(src) : null; return (el && el.textContent.trim()) || s.getAttribute("data-spy"); };
    const links = secs.map((s) => {
      const li = document.createElement("li"), a = document.createElement("a"), dot = document.createElement("i"), tx = document.createElement("span");
      a.href = "#" + s.id; dot.setAttribute("aria-hidden", "true"); tx.textContent = labelOf(s);
      a.append(dot, tx); li.append(a); ol.append(li); return a;
    });
    const relabel = () => secs.forEach((s, i) => { links[i].lastChild.textContent = labelOf(s); });
    const paint = () => {
      const max = Math.max(1, document.documentElement.scrollHeight - innerHeight), p = Math.min(1, Math.max(0, scrollY / max));
      links.forEach((a, i) => a.style.setProperty("--spy-fill", Math.min(1, Math.max(0, p * links.length - i)).toFixed(3)));
      nav.style.setProperty("--spy-glass", (0.42 + p * 0.48).toFixed(3));
    };
    const setActive = (id) => links.forEach((a) => a.getAttribute("href") === "#" + id ? a.setAttribute("aria-current", "true") : a.removeAttribute("aria-current"));
    const ratios = new Map();
    const io = new IntersectionObserver((es) => {
      es.forEach((e) => ratios.set(e.target.id, e.isIntersecting ? e.intersectionRatio : 0));
      let best = null, r = 0; ratios.forEach((v, k) => { if (v > r) { r = v; best = k; } }); if (best) setActive(best);
    }, { rootMargin: "-28% 0px -45% 0px", threshold: [0, 0.1, 0.25, 0.5, 0.75, 1] });
    secs.forEach((s) => io.observe(s));
    let t = false; addEventListener("scroll", () => { if (!t) { t = true; requestAnimationFrame(() => { t = false; paint(); }); } }, { passive: true });
    setActive(secs[0].id); paint();
    return { relabel };
  }

  // 4. Foldable cards: button[aria-expanded] toggles .is-open on .foldable.
  function foldables() {
    document.addEventListener("click", (e) => {
      const b = e.target.closest(".fold-tog"); const f = b && b.closest(".foldable"); if (!f) return;
      const open = !f.classList.contains("is-open"); f.classList.toggle("is-open", open); b.setAttribute("aria-expanded", String(open));
    });
  }

  // 5. 12-hour dial: one ring, one dot; 12 h = 360°. The device zone is the
  // authority; no IP lookup. Self-correcting timer, paused while hidden.
  function dial12(svg = $(".le-dial svg"), clock = $(".le-dial .clock")) {
    if (!svg) return; const NS = "http://www.w3.org/2000/svg";
    const el = (n, a) => { const x = document.createElementNS(NS, n); for (const k in a) x.setAttribute(k, a[k]); return x; };
    const defs = el("defs", {}), g = el("linearGradient", { id: "arcg", x1: 0, y1: 0, x2: 1, y2: 1 });
    ["s1", "s2", "s3"].forEach((c, i) => g.append(el("stop", { offset: i / 2, class: c }))); defs.append(g);
    const hand = el("g", { class: "hand" }); hand.append(el("circle", { class: "dot-soft", cx: 0, cy: -84, r: 9 }), el("circle", { class: "dot", cx: 0, cy: -84, r: 4.2 }));
    svg.setAttribute("viewBox", "-110 -110 220 220"); svg.append(defs, el("circle", { class: "halo", r: 84 }), el("circle", { class: "ring", r: 84 }), el("circle", { class: "hair", r: 84 }), hand);
    let timer = 0;
    const paint = () => { const n = new Date(), H = n.getHours(), M = n.getMinutes(), S = n.getSeconds() + n.getMilliseconds() / 1000;
      hand.setAttribute("transform", `rotate(${((((H % 12) * 60 + M + (reduce ? 0 : S / 60)) / 720) * 360).toFixed(3)})`);
      if (clock) clock.textContent = String(H).padStart(2, "0") + ":" + String(M).padStart(2, "0"); return n; };
    const loop = () => { const ms = paint().getTime(), step = reduce ? 60000 : 1000; timer = setTimeout(loop, step - (ms % step) + 5); };
    const resync = () => { clearTimeout(timer); loop(); };
    document.addEventListener("visibilitychange", () => (document.hidden ? clearTimeout(timer) : resync())); resync();
  }

  // 6. Reveal + count-up (ease-out quart, 900 ms; 0 ms with reduced motion).
  function reveal() {
    const io = new IntersectionObserver((es) => es.forEach((e) => { if (!e.isIntersecting) return; e.target.classList.add("in"); io.unobserve(e.target);
      $$("[data-count-to]", e.target).forEach((c) => { const to = +c.dataset.countTo, t0 = performance.now(), dur = reduce ? 0 : 900;
        const tick = (n) => { const p = dur ? Math.min(1, (n - t0) / dur) : 1; c.textContent = String(Math.round(to * (1 - Math.pow(1 - p, 4)))); if (p < 1) requestAnimationFrame(tick); };
        requestAnimationFrame(tick); }); }), { threshold: 0.01, rootMargin: "12% 0px 25% 0px" });
    $$(".le-reveal").forEach((el, i) => { el.style.setProperty("--i", String(i % 6)); io.observe(el); });
  }

  window.wenrunLoop = { navCapsule, sectionSpy, foldables, dial12, reveal };
})();
