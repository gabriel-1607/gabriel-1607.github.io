/* gabriel-1607.github.io · comportamiento del sitio
   Sin dependencias. Todo funciona sin JavaScript; esto solo añade comodidad. */
(() => {
  "use strict";
  const $ = (s, r = document) => r.querySelector(s);
  const $$ = (s, r = document) => [...r.querySelectorAll(s)];
  const root = document.documentElement;
  const T = window.SITIO_TXT || {};

  /* ---------- tema claro / oscuro ---------- */
  const store = {
    get(k) { try { return localStorage.getItem(k); } catch (e) { return null; } },
    set(k, v) { try { localStorage.setItem(k, v); } catch (e) { /* sin almacenamiento */ } },
  };
  const themeBtn = $("#tema");
  if (themeBtn) {
    const sync = () => themeBtn.setAttribute("aria-pressed", root.dataset.theme === "dark" ? "true" : "false");
    sync();
    themeBtn.addEventListener("click", () => {
      root.dataset.theme = root.dataset.theme === "dark" ? "light" : "dark";
      store.set("tema", root.dataset.theme);
      sync();
    });
  }

  /* ---------- menú móvil ---------- */
  const burger = $("#menu-movil");
  if (burger) {
    burger.addEventListener("click", () => {
      const open = document.body.classList.toggle("nav-open");
      burger.setAttribute("aria-expanded", open ? "true" : "false");
    });
    $$(".nav a").forEach((a) => a.addEventListener("click", () => {
      document.body.classList.remove("nav-open");
      burger.setAttribute("aria-expanded", "false");
    }));
  }

  /* ---------- menú «Más» ---------- */
  $$(".nav .menu").forEach((menu) => {
    const btn = $("button.more", menu);
    if (!btn) return;
    btn.addEventListener("click", (e) => {
      e.stopPropagation();
      const open = menu.classList.toggle("open");
      btn.setAttribute("aria-expanded", open ? "true" : "false");
    });
    document.addEventListener("click", (e) => {
      if (!menu.contains(e.target)) { menu.classList.remove("open"); btn.setAttribute("aria-expanded", "false"); }
    });
    document.addEventListener("keydown", (e) => {
      if (e.key === "Escape" && menu.classList.contains("open")) { menu.classList.remove("open"); btn.setAttribute("aria-expanded", "false"); btn.focus(); }
    });
  });

  /* ---------- pestañas ---------- */
  $$(".tabs").forEach((box) => {
    const tabs = $$('[role="tab"]', box);
    const select = (tab, focus) => {
      tabs.forEach((t) => {
        const on = t === tab;
        t.setAttribute("aria-selected", on ? "true" : "false");
        t.tabIndex = on ? 0 : -1;
        const panel = document.getElementById(t.getAttribute("aria-controls"));
        if (panel) panel.hidden = !on;
      });
      if (focus) tab.focus();
    };
    tabs.forEach((t, i) => {
      t.addEventListener("click", () => select(t));
      t.addEventListener("keydown", (e) => {
        if (e.key === "ArrowRight" || e.key === "ArrowLeft") {
          e.preventDefault();
          const n = (i + (e.key === "ArrowRight" ? 1 : -1) + tabs.length) % tabs.length;
          select(tabs[n], true);
        }
      });
    });
  });

  /* ---------- carruseles ---------- */
  $$(".carousel").forEach((c) => {
    const track = $(".track", c);
    const items = $$(":scope > *", track);
    const dots = $(".dots", c);
    const prev = $("[data-prev]", c);
    const next = $("[data-next]", c);
    if (!track || !items.length) return;
    const step = () => (items[0].getBoundingClientRect().width + 16);
    prev && prev.addEventListener("click", () => track.scrollBy({ left: -step(), behavior: "smooth" }));
    next && next.addEventListener("click", () => track.scrollBy({ left: step(), behavior: "smooth" }));
    if (dots) {
      items.forEach((it, i) => {
        const b = document.createElement("button");
        b.type = "button";
        b.setAttribute("aria-label", (T.slide || "Elemento") + " " + (i + 1));
        b.addEventListener("click", () => track.scrollTo({ left: it.offsetLeft - track.offsetLeft, behavior: "smooth" }));
        dots.appendChild(b);
      });
      const mark = () => {
        const x = track.scrollLeft;
        let best = 0, dist = Infinity;
        items.forEach((it, i) => { const d = Math.abs(it.offsetLeft - track.offsetLeft - x); if (d < dist) { dist = d; best = i; } });
        $$("button", dots).forEach((b, i) => b.setAttribute("aria-current", i === best ? "true" : "false"));
      };
      track.addEventListener("scroll", () => requestAnimationFrame(mark), { passive: true });
      mark();
    }
  });

  /* ---------- acordeones ---------- */
  $$("[data-acc-all]").forEach((btn) => {
    btn.addEventListener("click", () => {
      const scope = document.getElementById(btn.dataset.accAll) || document;
      const open = btn.dataset.mode !== "close";
      $$("details.acc", scope).forEach((d) => { d.open = open; });
    });
  });
  const openHash = () => {
    if (!location.hash) return;
    let el;
    try { el = document.getElementById(decodeURIComponent(location.hash.slice(1))); } catch (e) { return; }
    if (!el) return;
    let p = el.closest("details");
    while (p) { p.open = true; p = p.parentElement && p.parentElement.closest("details"); }
    if (el.tagName === "DETAILS") el.open = true;
  };
  openHash();
  window.addEventListener("hashchange", openHash);
  window.addEventListener("beforeprint", () => $$("details").forEach((d) => { d.dataset.wasOpen = d.open ? "1" : ""; d.open = true; }));
  window.addEventListener("afterprint", () => $$("details").forEach((d) => { d.open = d.dataset.wasOpen === "1"; }));

  /* ---------- filtros de listas ---------- */
  const norm = (s) => (s || "").toString().toLowerCase().normalize("NFD").replace(/[̀-ͯ]/g, "");
  $$("[data-filter-scope]").forEach((scope) => {
    const list = $("[data-filter-list]", scope);
    if (!list) return;
    const items = $$("[data-item]", list);
    const input = $("input[type=search]", scope);
    const chips = $$(".chip[data-filter]", scope);
    const count = $("[data-count]", scope);
    const empty = $("[data-empty]", scope);
    const active = new Set();
    const apply = () => {
      const q = norm(input ? input.value.trim() : "");
      let n = 0;
      items.forEach((it) => {
        const tags = (it.dataset.tags || "").split("|");
        const okTag = !active.size || [...active].every((t) => tags.includes(t));
        const okText = !q || norm(it.textContent).includes(q);
        const show = okTag && okText;
        it.dataset.hidden = show ? "false" : "true";
        if (show) n++;
      });
      if (count) count.textContent = n + " / " + items.length;
      if (empty) empty.hidden = n !== 0;
    };
    chips.forEach((ch) => ch.addEventListener("click", () => {
      const v = ch.dataset.filter;
      if (v === "*") { active.clear(); chips.forEach((c) => c.setAttribute("aria-pressed", c === ch ? "true" : "false")); }
      else {
        active.has(v) ? active.delete(v) : active.add(v);
        ch.setAttribute("aria-pressed", active.has(v) ? "true" : "false");
        const all = chips.find((c) => c.dataset.filter === "*");
        if (all) all.setAttribute("aria-pressed", active.size ? "false" : "true");
      }
      apply();
    }));
    input && input.addEventListener("input", apply);
    apply();
  });

  /* ---------- buscador del sitio ---------- */
  const sbox = $("#buscador");
  if (sbox) {
    const input = $("input", sbox);
    const out = $("#resultados");
    const info = $("#resultados-info");
    let index = null;
    const esc = (s) => s.replace(/[&<>"]/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]));
    const load = () => index ? Promise.resolve(index) : fetch(sbox.dataset.index).then((r) => r.json()).then((j) => (index = j));
    const snippet = (text, terms) => {
      const n = norm(text);
      let pos = -1;
      for (const t of terms) { pos = n.indexOf(t); if (pos >= 0) break; }
      let start = Math.max(0, pos - 70);
      if (start > 0) { const sp = text.indexOf(" ", start); if (sp > -1 && sp < pos) start = sp + 1; }
      let s = (start ? "… " : "") + text.slice(start, start + 220) + (text.length > start + 220 ? " …" : "");
      s = esc(s);
      terms.forEach((t) => {
        if (t.length < 2) return;
        const re = new RegExp("(" + t.replace(/[.*+?^${}()|[\]\\]/g, "\\$&").split("").map((ch) => ch + "[\\u0300-\\u036f]*").join("") + ")", "gi");
        s = s.normalize("NFD").replace(re, "<mark>$1</mark>").normalize("NFC");
      });
      return s;
    };
    const run = () => {
      const q = norm(input.value.trim());
      const url = new URL(location.href);
      if (q) url.searchParams.set("q", input.value.trim()); else url.searchParams.delete("q");
      history.replaceState(null, "", url);
      if (!q) { out.innerHTML = ""; info.textContent = ""; return; }
      const terms = q.split(/\s+/).filter(Boolean);
      load().then((idx) => {
        const scored = [];
        idx.forEach((d) => {
          const nt = norm(d.t), nx = norm(d.x);
          let score = 0;
          for (const t of terms) {
            const inT = nt.includes(t), inX = nx.includes(t);
            if (!inT && !inX) { score = -1; break; }
            score += (inT ? 6 : 0) + (inX ? 1 : 0);
          }
          if (score > 0) scored.push([score, d]);
        });
        scored.sort((a, b) => b[0] - a[0]);
        info.textContent = scored.length + " " + (T.results || "resultados");
        out.innerHTML = scored.slice(0, 60).map(([, d]) =>
          `<a class="result" href="${d.u}"><em>${esc(d.k)}</em><b>${esc(d.t)}</b><span>${snippet(d.x, terms)}</span></a>`).join("");
      }).catch(() => { info.textContent = T.searchError || "No se pudo cargar el índice."; });
    };
    input.addEventListener("input", run);
    const q0 = new URL(location.href).searchParams.get("q");
    if (q0) { input.value = q0; run(); }
  }

  /* ---------- índice lateral activo ---------- */
  const tocLinks = $$(".toc a[href^='#']");
  if (tocLinks.length && "IntersectionObserver" in window) {
    const map = new Map(tocLinks.map((a) => [a.getAttribute("href").slice(1), a]));
    const obs = new IntersectionObserver((entries) => {
      entries.forEach((e) => {
        if (e.isIntersecting) {
          tocLinks.forEach((a) => a.classList.remove("active"));
          const a = map.get(e.target.id);
          if (a) a.classList.add("active");
        }
      });
    }, { rootMargin: "-20% 0px -70% 0px" });
    map.forEach((_, id) => { const el = document.getElementById(id); if (el) obs.observe(el); });
  }

  /* ---------- copiar correo ---------- */
  $$("[data-copy]").forEach((b) => {
    b.addEventListener("click", () => {
      const text = b.dataset.copy;
      const done = () => { const old = b.textContent; b.textContent = T.copied || "Copiado"; setTimeout(() => (b.textContent = old), 1600); };
      if (navigator.clipboard) navigator.clipboard.writeText(text).then(done, () => {});
    });
  });

  /* ---------- volver arriba ---------- */
  const top = $(".to-top");
  if (top) {
    const tick = () => top.classList.toggle("show", window.scrollY > 900);
    window.addEventListener("scroll", tick, { passive: true });
    tick();
  }
})();
