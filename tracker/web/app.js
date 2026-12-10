// Shared helpers for the tracker pages: data loading, colours, SVG charts, tables, tooltip.
// Every chart is plain SVG built from strings; no library.

const FAM = {base: "var(--base)", dino: "var(--dino)", lejepa: "var(--lejepa)", spark: "var(--spark)", cond: "var(--cond)", region: "var(--region)", scale: "var(--scale)"};
const POOL = {none: "ImageNet start, no SSL", atr: "SSL on ATRNet-STAR chips (in-domain)", sardet: "SSL on SARDet-100K scenes (cross-dataset)", fair_tiles: "SSL on FAIR-CSAR 1 m tiles, 500 epochs (cross-dataset, second scene archive)"};
const POOL_DET = {none: "ImageNet start, no SSL", sardet: "SSL on SARDet-100K scenes (in-domain for detection)"};
const POOL_FAIR = {none: "ImageNet start, no SSL", sardet: "SSL on SARDet-100K scenes (cross-dataset)", fair_tiles: "SSL on FAIR-CSAR, native 1 m tiles", fair_down: "SSL on FAIR-CSAR, downsampled slices"};
// plain dataset name of each SSL pool, for the SSL-dataset / FINETUNE-dataset / TEST-dataset / technique line
const SSL_NAME = {none: "none", atr: "ATRNet-STAR", sardet: "SARDet-100K", fair_tiles: "FAIR-CSAR (native 1 m tiles)", fair_down: "FAIR-CSAR (downsampled slices)"};
const FAMILY_NAME = {base: "no SSL, ImageNet start", dino: "DINO", lejepa: "LeJEPA", spark: "SparK", cond: "CondDINO", region: "RegionDINO", scale: "ViewScale (fixed-size windows)"};
const BUDGETS = ["1pct", "3pct", "10pct"];
const bud = b => b.replace("pct", " %");
const esc = s => String(s ?? "").replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/"/g, "&quot;");
const mean = a => a.length ? a.reduce((x, y) => x + y, 0) / a.length : NaN;
const sd = a => { if (a.length < 2) return 0; const m = mean(a); return Math.sqrt(a.reduce((s, x) => s + (x - m) ** 2, 0) / (a.length - 1)); };
const f1 = x => (x >= 0 ? "+" : "−") + Math.abs(x).toFixed(1);
const fx = (x, n = 1) => (x == null || Number.isNaN(x)) ? "–" : x.toFixed(n);
const $ = id => document.getElementById(id);

async function load(name) {
  const r = await fetch(`/data/${name}.json`, {cache: "no-store"});
  if (!r.ok) throw new Error(`${name}.json: ${r.status}`);
  return r.json();
}

// ---- shell: nav + meta line ----
async function shell(active) {
  const pages = [["index.html", "Overview"], ["journey.html", "Journey"], ["results.html", "All results"], ["findings.html", "Findings"], ["finetune.html", "Fine-tune report"], ["frozen.html", "Frozen tests"], ["labels.html", "Labels vs SSL"], ["story.html", "Story"], ["conclusions.html", "Conclusions"], ["classification.html", "Classification"], ["detection.html", "Detection"], ["maps.html", "Response maps"], ["chips.html", "Chips"], ["fair.html", "FAIR-CSAR"], ["runs.html", "Runs"], ["ideas.html", "Ideas"], ["glossary.html", "Glossary"], ["plain.html", "Short version"], ["paper.html", "Paper milestones"]];
  const nav = $("nav");
  nav.innerHTML = pages.map(([h, t]) => `<a href="${h}" class="${h === active ? "active" : ""}">${t}</a>`).join("");
  const on = nav.querySelector(".active"); if (on) nav.scrollLeft = Math.max(0, on.offsetLeft - nav.clientWidth / 2);   // a narrow bar scrolls, keep the current page in view
  try {
    const m = await load("meta");
    $("meta").innerHTML = `data collected ${esc(m.collected.replace("T", " "))} at ${esc(m.commit)} &middot; <a href="#" id="refresh">refresh</a>`;
    $("refresh").onclick = async e => { e.preventDefault(); e.target.textContent = "collecting…"; const r = await (await fetch("/api/collect", {method: "POST"})).json(); if (r.ok) location.reload(); else alert(r.output); };
    return m;
  } catch (e) { $("meta").textContent = "no data yet: run tracker/collect.py"; return null; }
}

// ---- tooltip ----
let tipEl;
function hover(el, html) {
  if (!tipEl) { tipEl = document.createElement("div"); tipEl.className = "tip"; document.body.appendChild(tipEl); }
  el.addEventListener("mousemove", e => { tipEl.innerHTML = html; tipEl.style.opacity = 1; tipEl.style.left = Math.min(e.clientX + 12, innerWidth - 330) + "px"; tipEl.style.top = (e.clientY + 14) + "px"; });
  el.addEventListener("mouseleave", () => tipEl.style.opacity = 0);
}
function bindTips(host) { host.querySelectorAll("[data-tip]").forEach(g => hover(g, g.dataset.tip)); }

// ---- cells of a method: values per split for one budget (null where missing) ----
function vals(method, budget, field = "acc", splits = [1, 2, 3]) {
  return splits.map(s => { const c = method.cells[`${budget}/${s}`]; return c ? c[field] : null; });
}
const present = a => a.filter(v => v != null);
function hatch(id, color) { return `<pattern id="${id}" patternUnits="userSpaceOnUse" width="6" height="6" patternTransform="rotate(45)"><rect width="6" height="6" fill="var(--surface)"/><rect width="2.4" height="6" fill="${color}"/></pattern>`; }
function headRow(y, h, W, title) { return `<rect x="0" y="${y}" width="${W}" height="${h}" fill="var(--surface2)"/><text x="8" y="${y + h - 7}" font-size="11" font-weight="600" letter-spacing="0.06em" fill="var(--fg2)">${esc(title.toUpperCase())}</text>`; }

// ---- grouped horizontal bars: groups = [{title, rows:[{label, family, control, hatched, v:{panelKey:[numbers]}}]}],
//      panels = [{key, title, xmax, ticks, ref, refLabel, fmt}] ----
function hbars(host, groups, panels, opt = {}) {
  const labelW = opt.labelW || 250, panelW = opt.panelW || 210, gap = 20, top = 30, rowH = 25, headH = 23;
  const rows = []; groups.forEach(g => { rows.push({head: g.title}); g.rows.forEach(r => rows.push({r})); });
  const W = labelW + panels.length * (panelW + gap) - gap, ys = []; let yy = top;
  rows.forEach(x => { ys.push(yy); yy += x.head ? headH : rowH; }); const H = yy + 26;
  let s = `<svg viewBox="0 0 ${W} ${H}" style="min-width:${Math.min(W, 980)}px" role="img"><defs>`;
  rows.forEach((x, i) => { if (x.r && x.r.hatched) s += hatch(`h${host.id}${i}`, FAM[x.r.family]); });
  s += `</defs>`;
  rows.forEach((x, i) => { if (x.r) s += `<text x="${labelW - 12}" y="${ys[i] + rowH / 2 + 4}" font-size="12.5" text-anchor="end" fill="var(--fg)">${esc(x.r.label)}</text>`; });
  panels.forEach((p, k) => {
    const x0 = labelW + k * (panelW + gap), right = 46, xmin = p.xmin || 0, sx = v => x0 + (v - xmin) / (p.xmax - xmin) * (panelW - right), fmt = p.fmt || (v => v.toFixed(1));
    s += `<text x="${x0}" y="14" font-size="13" font-weight="600" fill="var(--fg)">${esc(p.title)}</text>`;
    p.ticks.forEach(t => s += `<line x1="${sx(t)}" x2="${sx(t)}" y1="${top - 4}" y2="${H - 22}" stroke="var(--grid)"/><text x="${sx(t)}" y="${H - 7}" font-size="10" text-anchor="middle" fill="var(--fg3)">${t}</text>`);
    if (p.ref != null) s += `<line x1="${sx(p.ref)}" x2="${sx(p.ref)}" y1="${top - 4}" y2="${H - 22}" stroke="var(--ref)" stroke-dasharray="3 3"/>${p.refLabel ? `<text x="${sx(p.ref) + 3}" y="${top + 8}" font-size="9.5" fill="var(--fg3)">${esc(p.refLabel)}</text>` : ""}`;
    rows.forEach((x, i) => {
      if (!x.r) return; const r = x.r, v = present(r.v[p.key] || []); if (!v.length) { s += `<text x="${sx(xmin) + 4}" y="${ys[i] + rowH / 2 + 4}" font-size="11" fill="var(--fg3)">not run</text>`; return; }
      const m = mean(v), y = ys[i], fill = r.hatched ? `url(#h${host.id}${i})` : FAM[r.family];
      s += `<g class="bar" data-tip="${esc(r.label)}, ${esc(p.title)}: ${fmt(m)} (${v.map(fmt).join(" / ")})">`;
      s += `<rect x="${sx(xmin)}" y="${y + 4}" width="${Math.max(0, sx(m) - sx(xmin))}" height="${rowH - 9}" rx="3" fill="${fill}" stroke="${r.hatched ? FAM[r.family] : "none"}"${r.control ? ' opacity="0.5"' : ""}/>`;
      v.forEach(q => s += `<circle cx="${sx(q)}" cy="${y + rowH / 2 - 0.5}" r="3" fill="var(--fg)" stroke="var(--surface)" stroke-width="1.5"/>`);
      s += `<text x="${Math.max(sx(m), ...v.map(sx)) + 8}" y="${y + rowH / 2 + 3.5}" font-size="11.5" font-family="IBM Plex Mono, Consolas, monospace" fill="var(--fg)">${fmt(m)}</text>`;
      s += `<rect x="${x0}" y="${y}" width="${panelW}" height="${rowH}" fill="transparent"/></g>`;
    });
  });
  rows.forEach((x, i) => { if (x.head) s += headRow(ys[i], headH, W, x.head); });
  host.innerHTML = s + `</svg>`; bindTips(host);
}

// ---- dot plot of paired differences: rows = [{label, group, sub, family, d:[numbers]}] ----
function dotplot(host, rows, xmin, xmax, unit, fmt = f1) {
  const W = 860, left = 250, right = 24, top = 22, rowH = 22, H = top + rowH * rows.length + 30;
  const sx = v => left + (v - xmin) / (xmax - xmin) * (W - left - right);
  let s = `<svg viewBox="0 0 ${W} ${H}" style="min-width:760px" role="img">`;
  const step = (xmax - xmin) > 12 ? 5 : (xmax - xmin) > 6 ? 2 : 1;
  for (let t = Math.ceil(xmin / step) * step; t <= xmax; t += step) s += `<line x1="${sx(t)}" x2="${sx(t)}" y1="${top - 6}" y2="${H - 24}" stroke="${t === 0 ? "var(--ref)" : "var(--grid)"}" stroke-width="${t === 0 ? 1.2 : 1}"/><text x="${sx(t)}" y="${H - 8}" font-size="10.5" text-anchor="middle" fill="var(--fg3)">${t > 0 ? "+" + t : t}</text>`;
  s += `<text x="${W - right}" y="12" font-size="11" text-anchor="end" fill="var(--fg3)">${esc(unit)}</text>`;
  let last = null;
  rows.forEach((r, i) => {
    const y = top + i * rowH, d = present(r.d); if (r.group !== last) { if (i > 0) s += `<line x1="0" x2="${W}" y1="${y}" y2="${y}" stroke="var(--line)"/>`; last = r.group; }
    if (!d.length) { s += `<text x="${left - 10}" y="${y + rowH / 2 + 4}" font-size="12.5" text-anchor="end" fill="var(--fg3)">${esc(r.label)}</text><text x="${sx(0) + 6}" y="${y + rowH / 2 + 4}" font-size="11" fill="var(--fg3)">not run</text>`; return; }
    const m = mean(d), pos = d.every(v => v > 0), neg = d.every(v => v < 0);
    s += `<g class="r" data-tip="${esc(r.label)} ${esc(r.sub || "")}: mean ${fmt(m)} (${d.map(fmt).join(" / ")})">`;
    s += `<text x="${left - 10}" y="${y + rowH / 2 + 4}" font-size="12.5" text-anchor="end" fill="var(--fg)">${esc(r.label)}</text>`;
    s += `<text x="8" y="${y + rowH / 2 + 4}" font-size="11.5" fill="var(--fg3)">${esc(r.sub || "")}</text>`;
    s += `<rect x="${Math.min(sx(0), sx(m))}" y="${y + rowH / 2 - 5}" width="${Math.abs(sx(m) - sx(0))}" height="10" rx="2" fill="${FAM[r.family]}" opacity="0.45"/>`;
    d.forEach(v => s += `<circle cx="${sx(v)}" cy="${y + rowH / 2}" r="4" fill="${FAM[r.family]}" stroke="var(--surface)" stroke-width="1.5"/>`);
    s += `<text x="${W - right}" y="${y + rowH / 2 + 4}" font-size="11.5" text-anchor="end" font-family="IBM Plex Mono, Consolas, monospace" fill="${pos ? "var(--good)" : neg ? "var(--bad)" : "var(--fg2)"}">${fmt(m)}${pos || neg ? "" : " ~"}</text>`;
    s += `<rect x="0" y="${y}" width="${W}" height="${rowH}" fill="transparent"/></g>`;
  });
  host.innerHTML = s + `</svg>`; bindTips(host);
}

// ---- sparkline of a curve ----
function spark(v, w = 96, h = 22, color = "var(--accent)") {
  const a = present(v || []); if (a.length < 2) return "";
  const lo = Math.min(...a), hi = Math.max(...a), sy = y => hi === lo ? h / 2 : h - 2 - (y - lo) / (hi - lo) * (h - 4);
  const pts = a.map((y, i) => `${(i / (a.length - 1) * (w - 2) + 1).toFixed(1)},${sy(y).toFixed(1)}`).join(" ");
  return `<svg class="spark" width="${w}" height="${h}" viewBox="0 0 ${w} ${h}"><polyline points="${pts}" fill="none" stroke="${color}" stroke-width="1.4"/></svg>`;
}

// ---- method display helpers ----
const famDot = f => `<span class="dot" style="background:${FAM[f]}"></span>`;
// Every page says what it fine-tunes and tests on; each method knows its SSL pool. Together they give the one line
// Nischal asked for: SSL-<dataset> / FINETUNE-<dataset> / TEST-<dataset> / <technique>. Clicking any method label opens it.
let CTX = {task: "", finetune: "", test: ""};
const METHODS = {};
function setContext(ctx) { CTX = ctx; }
function fullName(m) { const c = m._ctx || CTX; return `SSL-${SSL_NAME[m.ssl] || m.ssl} / FINETUNE-${c.finetune} / TEST-${c.test} / ${m.label}${m.control ? " (control)" : ""}`; }
// the context in force when the label was drawn travels with the method (the overview draws several experiments on one page)
function label(m) { METHODS[m.id] = {...m, _ctx: CTX}; return `<span class="mlabel" data-mid="${esc(m.id)}" title="click: what this experiment is">${famDot(m.family)}${esc(m.label)}${m.control ? ' <span class="pill">control</span>' : ""}</span>`; }
let popEl;
function showPop(m, x, y) {
  if (!popEl) { popEl = document.createElement("div"); popEl.className = "popcard"; document.body.appendChild(popEl);
    document.addEventListener("click", e => { if (popEl && !popEl.contains(e.target) && !e.target.closest(".mlabel")) popEl.hidden = true; });
    document.addEventListener("keydown", e => { if (e.key === "Escape" && popEl) popEl.hidden = true; }); }
  const c = m._ctx || CTX;
  popEl.innerHTML = `<div class="full">${esc(fullName(m))}</div>
    <div class="row"><span class="k">task</span>${esc(c.task)}</div>
    <div class="row"><span class="k">SSL on</span>${m.ssl === "none" ? "nothing: ImageNet weights, then fine-tuning only" : esc(SSL_NAME[m.ssl] || m.ssl) + ", no labels read"}</div>
    <div class="row"><span class="k">fine-tuned on</span>${esc(c.finetune)} labeled set, 1 / 3 / 10 % of the labels, three splits</div>
    <div class="row"><span class="k">tested on</span>${esc(c.test)}</div>
    <div class="row"><span class="k">technique</span>${esc((FAMILY_NAME[m.family] || m.family) === m.label ? m.label : `${FAMILY_NAME[m.family] || m.family}: ${m.label}`)}${m.control ? " (a control: same views, random places)" : ""}</div>
    ${m.note ? `<div class="row note">${esc(m.note)}</div>` : ""}
    <div class="row sub">click anywhere else to close</div>`;
  popEl.hidden = false;
  const w = 420; popEl.style.left = Math.max(8, Math.min(x + 10, innerWidth - w - 12)) + "px"; popEl.style.top = (y + 12 + scrollY) + "px";
}
document.addEventListener("click", e => { const el = e.target.closest(".mlabel"); if (!el) return; const m = METHODS[el.dataset.mid]; if (m) { e.stopPropagation(); showPop(m, e.clientX, e.clientY); } });
// group header = the experiment line of the group (SSL / FINETUNE / TEST from the page's context), then the pool description
function groupTitle(p, pools = POOL) { return `SSL-${SSL_NAME[p] || p} / FINETUNE-${CTX.finetune} / TEST-${CTX.test}   (${pools[p] || p})`; }
function groupsByPool(methods, pools = POOL) {
  return Object.keys(pools).map(p => ({key: p, title: groupTitle(p, pools), rows: methods.filter(m => m.ssl === p)})).filter(g => g.rows.length);
}
function nDone(m) { return Object.values(m.cells).filter(c => c.status === "completed" || c.status === "from runs.csv").length; }
function drawer(host, m, field, fmt, unitName) {
  const cells = BUDGETS.flatMap(b => [1, 2, 3].map(s => [b, s, m.cells[`${b}/${s}`]]));
  host.innerHTML = `<div class="eyebrow">${esc(fullName(m))}</div><p class="sub" style="margin:4px 0 10px">${esc(m.note || "")}</p>
    <div class="grid">${cells.map(([b, s, c]) => c ? `<div class="cell"><b>${bud(b)} labels, split ${s}</b> &middot; <span class="mono">${fmt(c[field])}</span> ${unitName}<br>
      <span class="k">run</span> <code>${esc(c.run)}</code><br><span class="k">best epoch</span> ${c.best_epoch ?? "?"} of ${c.epochs_run} &middot; <span class="k">time</span> ${fx(c.train_minutes, 0)} min &middot; <span class="k">commit</span> <code>${esc(c.commit)}</code><br>
      ${c.backbone ? `<span class="k">backbone</span> <code>${esc(c.backbone)}</code><br>` : ""}${c.ssl_run ? `<span class="k">SSL run</span> <code>${esc(String(c.ssl_run).split("/").pop())}</code><br>` : ""}
      <span class="k">${c.val_curve && c.val_curve.length ? "validation curve" : ""}</span> ${spark(c.val_curve)}</div>`
      : `<div class="cell empty">${bud(b)} labels, split ${s}: not run</div>`).join("")}</div>`;
  host.scrollIntoView({behavior: "smooth", block: "nearest"});
}

// ---- automatic key: every chart, table and picture gets a line under it that explains each code it shows ----
// [pattern, term as shown in the key, plain explanation]
const CODE_KEY = [
  [/\bSSL-[^\s/]+\s*\/\s*FINETUNE-/, "SSL-X / FINETUNE-Y / TEST-Z", "self-supervised training (no labels) on dataset X, then fine-tuned with labels on dataset Y, then scored on dataset Z's test set"],
  [/\bSSL\b/, "SSL", "self-supervised learning: training on unlabeled pictures before any labels are used"],
  [/\bno SSL\b|ImageNet start/, "no SSL / ImageNet start", "MobileNetV2 with its standard ImageNet photo weights, fine-tuned directly with no self-supervised step (the baseline)"],
  [/\bA0\b/, "A0", "the baseline: ImageNet start, no SSL, fine-tuned and tested on ATRNet-STAR"],
  [/\bA[123]\b/, "A1 / A2 / A3", "SSL on the ATRNet-STAR chips themselves (A1 = DINO, A2 = LeJEPA, A3 = SparK), then fine-tuned and tested on ATRNet-STAR"],
  [/\bP4\w*|CondDINO/, "P4 / CondDINO", "DINO whose running average is kept separately per recording condition (sensor setting, polarization); 'scrambled' = the same with the conditions shuffled, a control"],
  [/\bXA\b/, "XA", "SSL on the SARDet-100K scenes (94,034 scenes), then fine-tuned and tested on the ATRNet-STAR chips"],
  [/\bXF\b/, "XF", "SSL on the FAIR-CSAR tiles (19,036 1 m tiles, 500 passes), then fine-tuned and tested on the ATRNet-STAR chips"],
  [/\bXI\b/, "XI", "our object-window training code run on the ATRNet-STAR chips themselves, then fine-tuned and tested on ATRNet-STAR"],
  [/\bXC\b/, "XC", "planned: SSL on a new scene archive; not run yet"],
  [/\bS1\b/, "S1", "SSL on the SARDet-100K scenes, then fine-tuned and tested on chips cut from SARDet-100K's own boxes"],
  [/\bS2\b/, "S2", "planned chip study with SSL on 2 x 2 tiles of the SARDet-100K scenes; not run"],
  [/RegionDINO/, "RegionDINO", "our method: DINO whose training views are cut around bright regions found by a label-free brightness rule"],
  [/object-only/, "object-only", "RegionDINO with every view cut around a bright region and no whole-scene views (the version that works)"],
  [/scene\+object/, "scene+object", "RegionDINO that keeps DINO's whole-scene views and adds the object views"],
  [/random windows|random-window|\(control\)|\bcontrol\b/, "random windows / control", "the same window sizes as the method, placed at random spots instead of on bright regions; if it gains as much, the placement did nothing"],
  [/ViewScale|\be(32|64|128|256|512)\b/, "ViewScale e32 ... e512", "object-only training with random square windows of one fixed size (32 to 512 pixels of a 512-pixel frame) instead of windows on bright regions"],
  [/teacher regions|teacher cls|teacher norm|\brotr?\b/, "teacher regions", "windows placed on regions found by the attention of SARMAE, a large pretrained radar model (cls and norm are its two kinds of attention map)"],
  [/gradient regions|gradient content|\brogr?\b/, "gradient regions", "windows placed on regions from DINOSAR's published content map (a brightness-change map)"],
  [/brightness rule|felz_grouped/, "brightness rule (felz_grouped)", "our label-free rule: superpixels brighter than the picture's median, grouped into boxes"],
  [/dense scenes|sparse scenes|land sources|sea sources|random half/, "dense / sparse / land / sea / random half", "plain DINO trained on one part of the SARDet-100K archive instead of all of it, for the same number of steps"],
  [/\bsplit\s*\d|\bsplits?\b/, "split", "one repetition: a different random labeled subset (and seed); every bar averages three"],
  [/\b(1|3|10) ?%/, "1 % / 3 % / 10 %", "the share of the labeled training set used for fine-tuning"],
  [/\bmAP\b/, "mAP", "the standard detection score, 0 to 100: how well predicted boxes match the true boxes, averaged over strict and lenient overlap"],
  [/mean per-class|per-class/, "mean per-class accuracy", "accuracy computed for each class separately, then averaged, so rare classes count as much as common ones"],
  [/in-domain/, "in-domain", "SSL and test on the same dataset"],
  [/cross-dataset/, "cross-dataset", "SSL on one dataset, fine-tuned and tested on another"],
];
// codes printed inside picture files (the browser cannot read pixels): filename pattern -> the terms printed on it
const IMG_KEY = [
  [/response_maps/, ["no SSL / ImageNet start", "A1 / A2 / A3", "XA", "XI", "RegionDINO", "object-only", "scene+object", "random windows / control", "split"], "Heat maps = where the network responds most strongly before fine-tuning; white box = the annotated object; 'box N %' = the share of the network's response (the heat) that falls inside that box."],
  [/scene_maps/, ["no SSL / ImageNet start", "XA", "RegionDINO", "object-only", "scene+object", "random windows / control", "split"], "Heat maps = where the network responds most strongly in a whole scene before fine-tuning; white boxes = annotated objects; 'boxes N %' = the share of the network's response (the heat) that falls inside those boxes."],
  [/detection_samples/, ["no SSL / ImageNet start", "RegionDINO", "object-only", "random windows / control", "1 % / 3 % / 10 %", "split"], "Green boxes = the truth, red boxes = the detector's predictions; 'backbone response' = where the network responds most strongly."],
  [/ViewScale|curve\.png/, ["ViewScale e32 ... e512", "XA", "RegionDINO", "object-only", "1 % / 3 % / 10 %"], "x axis = the fixed window size in pixels of a 512-pixel frame."],
  [/felz_grouped|segment_lab|box_zoom/, ["brightness rule (felz_grouped)"], "'hit' = an annotated box well covered by a found region; 'touched' = a box that a region at least overlaps."],
  [/check_300|regions_cls|preview_zoom/, ["teacher regions", "brightness rule (felz_grouped)"], "white = annotated boxes (drawn only to measure); red = brightness rule; blue / yellow = SARMAE attention regions."],
  [/GradientRegions|regions_preview|regions_fair_tiles/, ["gradient regions", "brightness rule (felz_grouped)"], "white = annotated boxes (drawn only to measure); red = brightness rule; blue = DINOSAR content map."],
  [/view_preview|view_check/, ["SSL"], "Each row = one unlabeled picture followed by the training views the method cuts from it."],
];
const KEY_BY_TERM = Object.fromEntries(CODE_KEY.map(([, t, d]) => [t, d]));
function keyTermsIn(text) { return CODE_KEY.filter(([rx]) => rx.test(text)).map(([, t]) => t); }
function keyLineHTML(terms, extra) {
  const items = terms.filter(t => KEY_BY_TERM[t]).map(t => `<span><b>${esc(t)}</b> = ${esc(KEY_BY_TERM[t])}</span>`);
  if (extra) items.push(`<span>${esc(extra)}</span>`);
  return items.length ? `<span class="ck-h">Key</span>${items.join("")}` : "";
}
function putKey(after, html) {
  let k = after.nextElementSibling;
  if (!(k && k.classList.contains("ckey"))) { if (!html) return; k = document.createElement("div"); k.className = "ckey"; after.after(k); }
  if (!html) { k.remove(); return; }
  if (k.dataset.sig !== html) { k.dataset.sig = html; k.innerHTML = html; }
}
function autoKeys() {
  if (document.body.classList.contains("own-keys")) return;   // pages that write every key themselves (plain.html)
  if (document.body.classList.contains("story-page")) {   // the story page draws its own chart keys; only pictures with codes printed on them and no key of their own get one here
    document.querySelectorAll("img").forEach(im => {
      const src = im.getAttribute("src") || ""; if (!src.startsWith("/file/")) return;   // story/img pictures were redrawn with plain titles
      const hit = IMG_KEY.find(([rx]) => rx.test(src)); if (!hit) return;
      const box = im.closest("figure") || im.closest(".blk"); if (!box || box.querySelector(".figkey")) return;
      putKey(box, keyLineHTML(hit[1], hit[2]));
    });
    return;
  }
  document.querySelectorAll("svg[role=img]").forEach(svg => {
    const host = svg.parentElement; if (!host || host.closest(".ckey")) return;
    const box = host.getBoundingClientRect(); if (box.width && box.width < 240) return;
    putKey(host, keyLineHTML(keyTermsIn(svg.textContent)));
  });
  document.querySelectorAll("table").forEach(tb => {
    if (tb.closest(".ckey") || tb.closest("#pop")) return;
    const after = tb.closest(".tw") || tb;
    putKey(after, keyLineHTML(keyTermsIn(tb.textContent)));
  });
  document.querySelectorAll("img").forEach(im => {
    const src = im.getAttribute("src") || ""; if (!src.startsWith("/file/")) return;
    const hit = IMG_KEY.find(([rx]) => rx.test(src)); if (!hit) return;
    const after = im.closest("a") || im;
    putKey(after, keyLineHTML(hit[1], hit[2]));
  });
}
let KEY_TIMER = null;
function scheduleKeys() { clearTimeout(KEY_TIMER); KEY_TIMER = setTimeout(autoKeys, 120); }
new MutationObserver(muts => { if (muts.some(m => !(m.target.closest && m.target.closest(".ckey")))) scheduleKeys(); }).observe(document.documentElement, {childList: true, subtree: true});
addEventListener("load", scheduleKeys);
