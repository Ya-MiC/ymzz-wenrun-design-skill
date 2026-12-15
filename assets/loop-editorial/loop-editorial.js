// SPDX-License-Identifier: MIT
// wenrun「loop editorial」behaviour recipes. Derived from Ya-MiC/ymzz-loop
// product@030f69b site/app.js (v1 used ed40e7e) (lines in references/loop-editorial.md).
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


  // ===== v2 additions (source: ymzz-loop product@030f69b) =====

  // 7. Top-bar controls: language, palette, theme. Preference keys match loop
  // ("ymzz:lang" / "ymzz:palette" / "ymzz:theme", chrome.js:9-10) so a visitor's
  // choice carries across 晏銘湛箴 sites. Theme change uses a View Transition
  // when available and motion is allowed (loop app.js:350, chrome.js:68-70).
  function controls(opts = {}) {
    const root = document.documentElement, prefix = opts.prefix || "ymzz:";
    const get = (k, d) => { try { const v = JSON.parse(localStorage.getItem(prefix + k)); return v ?? d; } catch { return d; } };
    const set = (k, v) => { try { localStorage.setItem(prefix + k, JSON.stringify(v)); } catch { /* private mode */ } };
    const langSel = $("#leLang"), palSel = $("#lePalette"), themeBtn = $("#leTheme");
    const paintTheme = (th) => {
      root.dataset.theme = th === "dark" ? "dark" : "light";
      if (themeBtn) { themeBtn.setAttribute("aria-pressed", String(root.dataset.theme === "dark"));
        const tx = themeBtn.querySelector("[data-le-theme-tx]"); if (tx) tx.textContent = root.dataset.theme === "dark" ? (opts.lightLabel || "淺色") : (opts.darkLabel || "暗色"); }
    };
    const paintPalette = (p) => { root.dataset.palette = p === "earth" ? "earth" : "cloud"; if (palSel) palSel.value = root.dataset.palette; };
    paintPalette(get("palette", root.dataset.palette || "cloud"));
    paintTheme(get("theme", root.dataset.theme || (matchMedia("(prefers-color-scheme: dark)").matches ? "dark" : "light")));
    if (themeBtn) themeBtn.addEventListener("click", () => {
      const th = root.dataset.theme === "dark" ? "light" : "dark";
      if (document.startViewTransition && !reduce) document.startViewTransition(() => paintTheme(th)); else paintTheme(th);
      set("theme", th);
    });
    if (palSel) palSel.addEventListener("change", () => { paintPalette(palSel.value); set("palette", root.dataset.palette); });
    if (langSel) {
      const saved = get("lang", null); if (saved) langSel.value = saved;
      langSel.addEventListener("change", () => { set("lang", langSel.value); if (opts.onLang) opts.onLang(langSel.value); });
    }
    return { setTheme: paintTheme, setPalette: paintPalette };
  }

  // 8. Pomodoro on the dial. Derived, simplified port of loop app.js:85-290:
  // 25/5/15, long break after 4; wall-clock endAt so hidden tabs stay right;
  // state in localStorage only; focus mode by P, #focus, Esc, or the button.
  // No sound and no notifications in this derived recipe.
  function pomodoro(root = $(".le-dialp")) {
    if (!root) return null;
    const html = document.documentElement;
    const timeEl = $(".le-pomo-time", root), modeEl = $(".le-pomo-mode", root), go = $(".le-pomo-go", root),
      skip = $(".le-pomo-skip", root), reset = $(".le-pomo-reset", root), doneEl = $(".le-pomo-done", root),
      dotsEl = $(".le-pomo-dots", root), fm = $(".le-pomo-fm", root), readEl = $(".le-pomo-read", root), svg = $(".le-dial svg", root);
    if (!timeEl || !go || !svg) return null;
    const KEY_ST = "wenrun:pomo", KEY_CFG = "wenrun:pomoCfg";
    const load = (k, d) => { try { return JSON.parse(localStorage.getItem(k)) ?? d; } catch { return d; } };
    const save = (k, v) => { try { localStorage.setItem(k, JSON.stringify(v)); } catch { /* private mode */ } };
    const clampInt = (v, lo, hi, d) => { if (v === null || v === undefined || String(v).trim() === "") return d; const n = Math.round(Number(v)); return Number.isFinite(n) && n >= 1 ? Math.min(hi, Math.max(lo, n)) : d; };
    const cfgOf = (c) => { c = c || {}; return { focus: clampInt(c.focus, 1, 180, 25), short: clampInt(c.short, 1, 60, 5), long: clampInt(c.long, 1, 120, 15), every: clampInt(c.every, 2, 12, 4) }; };
    let cfg = cfgOf(load(KEY_CFG, null));
    const dur = (mode) => cfg[mode] * 60000;
    const day = (n) => { const d = new Date(n); return d.getFullYear() + "-" + (d.getMonth() + 1) + "-" + d.getDate(); };
    let st = Object.assign({ mode: "focus", left: dur("focus"), endAt: 0, cycle: 0, done: 0, day: day(Date.now()), dur: dur("focus") }, load(KEY_ST, {}) || {});
    if (!["focus", "short", "long"].includes(st.mode)) st.mode = "focus";
    if (st.day !== day(Date.now())) { st.day = day(Date.now()); st.done = 0; }
    const NS = "http://www.w3.org/2000/svg";
    const arc = document.createElementNS(NS, "circle");
    arc.setAttribute("class", "pomo-arc"); arc.setAttribute("r", "84"); arc.setAttribute("pathLength", "100"); arc.setAttribute("transform", "rotate(-90)");
    arc.setAttribute("stroke-dasharray", "100 100"); arc.setAttribute("stroke-dashoffset", "0");
    svg.insertBefore(arc, svg.querySelector(".hand"));
    const left = (n) => Math.min(st.dur, Math.max(0, st.endAt ? st.endAt - n : st.left));
    const fmt = (ms) => { const s = Math.ceil(ms / 1000); return String(Math.floor(s / 60)).padStart(2, "0") + ":" + String(s % 60).padStart(2, "0"); };
    const labels = { focus: root.dataset.labelFocus || "專注", short: root.dataset.labelShort || "短休息", long: root.dataset.labelLong || "長休息" };
    let timer = 0;
    const advance = (n) => {
      let guard = 0;
      while (st.endAt && st.endAt <= n && guard++ < 200) {
        const at = st.endAt;
        if (st.day !== day(at)) { st.day = day(at); st.done = 0; }
        if (st.mode === "focus") { st.cycle += 1; st.done += 1; st.mode = st.cycle >= cfg.every ? "long" : "short"; }
        else { if (st.mode === "long") st.cycle = 0; st.mode = "focus"; }
        st.dur = dur(st.mode); st.left = st.dur; st.endAt = 0; void at;
      }
    };
    const render = () => {
      const n = Date.now(); advance(n);
      if (st.day !== day(n)) { st.day = day(n); st.done = 0; }
      const ms = left(n), off = 100 * (1 - ms / st.dur);
      timeEl.textContent = fmt(ms);
      arc.setAttribute("stroke-dashoffset", off.toFixed(2)); arc.style.visibility = off >= 99.9 ? "hidden" : "visible";
      const dial = $(".le-dial", root); dial.dataset.phase = st.mode; dial.classList.toggle("is-break", st.mode !== "focus");
      modeEl && (modeEl.textContent = labels[st.mode]);
      go.textContent = st.endAt ? (root.dataset.labelPause || "暫停") : (st.left < st.dur ? (root.dataset.labelResume || "繼續") : (root.dataset.labelStart || "開始"));
      const active = !!st.endAt || st.mode !== "focus" || st.left < st.dur;
      html.classList.toggle("le-pomo-active", active);
      if (doneEl) doneEl.textContent = String(st.done);
      if (dotsEl) { dotsEl.replaceChildren(...Array.from({ length: cfg.every }, (_, i) => { const d = document.createElement("i"); if (i < st.cycle) d.className = "on"; return d; })); }
      if (readEl) readEl.textContent = labels[st.mode] + " " + fmt(ms);
      save(KEY_ST, st);
    };
    const schedule = () => { clearTimeout(timer); timer = setTimeout(() => { render(); schedule(); }, st.endAt ? 250 : 60000); };
    const toggle = () => { const n = Date.now(); if (st.endAt) { st.left = left(n); st.endAt = 0; } else { st.endAt = n + (st.left > 0 ? st.left : st.dur); } render(); schedule(); };
    const doReset = () => { st.left = st.dur = dur(st.mode); st.endAt = 0; render(); schedule(); };
    const doSkip = () => { if (st.mode === "long") st.cycle = 0; st.mode = st.mode === "focus" ? (st.cycle >= cfg.every ? "long" : "short") : "focus"; st.dur = dur(st.mode); st.left = st.dur; st.endAt = 0; render(); schedule(); };
    go.addEventListener("click", toggle); reset && reset.addEventListener("click", doReset); skip && skip.addEventListener("click", doSkip);
    $$(".le-pomo-form [data-pomo-cfg]", root).forEach((inp) => {
      inp.value = cfg[inp.dataset.pomoCfg];
      inp.addEventListener("change", () => {
        const idle = !st.endAt && st.left === st.dur;
        cfg = cfgOf(Object.assign({}, cfg, { [inp.dataset.pomoCfg]: inp.value })); save(KEY_CFG, cfg);
        inp.value = cfg[inp.dataset.pomoCfg];
        if (idle) { st.dur = dur(st.mode); st.left = st.dur; }
        render();
      });
    });
    let prevFocus = null, prevY = 0;
    const inFocus = () => html.classList.contains("le-focus-mode");
    const enter = () => { if (inFocus()) return; prevFocus = document.activeElement; prevY = scrollY; html.classList.add("le-focus-mode");
      fm && fm.setAttribute("aria-pressed", "true"); try { history.replaceState(null, "", location.pathname + location.search + "#focus"); } catch {}
      try { root.focus({ preventScroll: true }); } catch {} };
    const exit = () => { if (!inFocus()) return; html.classList.remove("le-focus-mode"); fm && fm.setAttribute("aria-pressed", "false");
      try { history.replaceState(null, "", location.pathname + location.search); } catch {}
      scrollTo({ top: prevY, left: 0, behavior: "instant" }); if (prevFocus && prevFocus.focus) try { prevFocus.focus({ preventScroll: true }); } catch {} prevFocus = null; };
    fm && fm.addEventListener("click", () => (inFocus() ? exit() : enter()));
    document.addEventListener("keydown", (e) => {
      if (e.defaultPrevented || e.isComposing || e.ctrlKey || e.metaKey || e.altKey) return;
      const t = e.target, tag = t && t.tagName ? t.tagName.toUpperCase() : "";
      if (tag === "INPUT" || tag === "TEXTAREA" || tag === "SELECT" || (t && t.isContentEditable)) return;
      const k = (e.key || "").toLowerCase();
      if (k === "escape" && inFocus()) { e.preventDefault(); exit(); return; }
      if (e.repeat) return;
      if (k === "p") { e.preventDefault(); inFocus() ? exit() : enter(); return; }
      if (!(inFocus() || root.contains(t))) return;
      if (e.key === " " && !(tag === "BUTTON" || tag === "A" || tag === "SUMMARY")) { e.preventDefault(); toggle(); }
      else if (k === "r") { e.preventDefault(); doReset(); }
    });
    addEventListener("hashchange", () => { if (location.hash === "#focus") enter(); else if (inFocus()) exit(); });
    document.addEventListener("visibilitychange", () => { if (!document.hidden) render(); });
    if (location.hash === "#focus") enter();
    render(); schedule();
    return { toggle, reset: doReset, skip: doSkip, enter, exit, state: () => Object.assign({}, st) };
  }

  window.wenrunLoop = { navCapsule, sectionSpy, foldables, dial12, reveal, controls, pomodoro };
})();
