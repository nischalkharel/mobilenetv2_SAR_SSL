// Shared picture viewer for the tracker pages: click a picture to see it large, zoom (wheel, pinch, buttons,
// double-click), drag to move, close with Esc or the X and land back exactly where you were.
// A page opens it with openLightbox(src, caption); any element with data-zoom="<src>" (or an <img data-zoom>) opens it on click.
function ensureLightbox() {
  let lb = $("lightbox"); if (lb) return lb;
  lb = document.createElement("div"); lb.id = "lightbox"; lb.hidden = true; lb.setAttribute("role", "dialog"); lb.setAttribute("aria-modal", "true"); lb.setAttribute("aria-label", "picture viewer");
  lb.innerHTML = `<div class="lb-bar"><span class="lb-cap"></span><span class="lb-tools"><button type="button" data-lb="-" aria-label="zoom out">−</button><span class="lb-pct">100 %</span><button type="button" data-lb="+" aria-label="zoom in">+</button><button type="button" data-lb="fit">fit</button><button type="button" data-lb="1">1:1</button><a class="lb-open" target="_blank" rel="noopener">open file ↗</a><button type="button" class="lb-close" data-lb="close" aria-label="close the picture viewer">✕</button></span></div><div class="lb-stage"><img alt=""></div><p class="lb-hint">scroll or pinch to zoom · drag to move · double-click to zoom in and out · Esc or ✕ to close</p>`;
  document.body.appendChild(lb);
  const st = lb._st = {s: 1, x: 0, y: 0, fit: 1, drag: null, prevFocus: null, prevOverflow: "", scrollY: 0};
  const img = lb.querySelector("img"), stage = lb.querySelector(".lb-stage"), pct = lb.querySelector(".lb-pct");
  const apply = () => { img.style.transform = `translate(${st.x}px, ${st.y}px) scale(${st.s})`; pct.textContent = Math.round(st.s * 100) + " %"; };
  const fit = () => { const W = stage.clientWidth, H = stage.clientHeight, w = img.naturalWidth || 1, h = img.naturalHeight || 1; st.fit = Math.min(W / w, H / h, 1); st.s = st.fit; st.x = (W - w * st.s) / 2; st.y = (H - h * st.s) / 2; apply(); };
  const zoomAt = (f, cx, cy) => { const ns = Math.min(Math.max(st.s * f, st.fit * 0.5), 16), k = ns / st.s; st.x = cx - (cx - st.x) * k; st.y = cy - (cy - st.y) * k; st.s = ns; apply(); };
  lb._fit = fit;
  stage.addEventListener("wheel", e => { e.preventDefault(); const r = stage.getBoundingClientRect(); zoomAt(e.deltaY < 0 ? 1.2 : 1 / 1.2, e.clientX - r.left, e.clientY - r.top); }, {passive: false});
  const pts = new Map(); let pinch = null;
  stage.addEventListener("pointerdown", e => { pts.set(e.pointerId, e); stage.setPointerCapture(e.pointerId); if (pts.size === 2) { const [a, b] = [...pts.values()]; pinch = {d: Math.hypot(a.clientX - b.clientX, a.clientY - b.clientY), s: st.s}; st.drag = null; } else { st.drag = {x: e.clientX - st.x, y: e.clientY - st.y}; stage.classList.add("dragging"); } });
  stage.addEventListener("pointermove", e => {
    if (!pts.has(e.pointerId)) return; pts.set(e.pointerId, e);
    if (pinch && pts.size === 2) { const [a, b] = [...pts.values()], d = Math.hypot(a.clientX - b.clientX, a.clientY - b.clientY), r = stage.getBoundingClientRect(); zoomAt((pinch.s * d / Math.max(1, pinch.d)) / st.s, (a.clientX + b.clientX) / 2 - r.left, (a.clientY + b.clientY) / 2 - r.top); return; }
    if (st.drag) { st.x = e.clientX - st.drag.x; st.y = e.clientY - st.drag.y; apply(); }
  });
  const up = e => { pts.delete(e.pointerId); if (pts.size < 2) pinch = null; if (!pts.size) { st.drag = null; stage.classList.remove("dragging"); } };
  stage.addEventListener("pointerup", up); stage.addEventListener("pointercancel", up);
  stage.addEventListener("dblclick", e => { const r = stage.getBoundingClientRect(); if (st.s > st.fit * 1.05) fit(); else zoomAt(2 * st.fit / st.s, e.clientX - r.left, e.clientY - r.top); });
  lb.addEventListener("click", e => { const b = e.target.closest("[data-lb]"); if (!b) return; const r = stage.getBoundingClientRect(), cx = r.width / 2, cy = r.height / 2, k = b.dataset.lb; if (k === "close") closeLightbox(); else if (k === "+") zoomAt(1.25, cx, cy); else if (k === "-") zoomAt(1 / 1.25, cx, cy); else if (k === "fit") fit(); else if (k === "1") zoomAt(1 / st.s, cx, cy); });
  addEventListener("resize", () => { if (!lb.hidden) fit(); });
  return lb;
}
function openLightbox(src, caption) {
  const lb = ensureLightbox(), img = lb.querySelector("img"), st = lb._st;
  st.prevFocus = document.activeElement; st.scrollY = window.scrollY; st.prevOverflow = document.body.style.overflow; document.body.style.overflow = "hidden";
  lb.querySelector(".lb-cap").textContent = (caption || "").slice(0, 200); lb.querySelector(".lb-open").href = src;
  lb.hidden = false; img.style.transform = ""; if (img.getAttribute("src") !== src) img.src = src;
  const ready = () => lb._fit(); if (img.complete && img.naturalWidth) ready(); else img.addEventListener("load", ready, {once: true});
  lb.querySelector(".lb-close").focus({preventScroll: true});
}
function closeLightbox() {
  const lb = $("lightbox"); if (!lb || lb.hidden) return;
  lb.hidden = true; document.body.style.overflow = lb._st.prevOverflow; window.scrollTo(0, lb._st.scrollY);
  const f = lb._st.prevFocus; if (f && f.focus) f.focus({preventScroll: true});
}
document.addEventListener("click", e => {
  const el = e.target.closest("[data-zoom]"); if (!el) return;
  e.preventDefault(); const fig = el.closest("figure"), cap = fig && fig.querySelector("figcaption");
  openLightbox(el.dataset.zoom || el.currentSrc || el.src, cap ? cap.textContent : (el.alt || ""));
});
addEventListener("keydown", e => { const lb = $("lightbox"); if (e.key === "Escape" && lb && !lb.hidden) { closeLightbox(); e.stopPropagation(); } }, true);
