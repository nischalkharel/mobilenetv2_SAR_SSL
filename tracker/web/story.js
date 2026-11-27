// story.js: renders the story page from the global STORY (tracker/web/story_data.js) and the tracker data files.
// Plain script, no libraries. It uses the helpers of app.js (load, present, mean, esc, hover, bindTips, hatch, FAM,
// BUDGETS, $) and the schema in story_notes/data_schema.md. Numbers come from /data/<file>.json: a bar's mean is the
// compare table's printed mean whenever the bar can be matched to a line of that table (fetched from /file/), else the
// mean of the stored two-decimal repetition values rounded once; a paired difference is computed from the stored
// values and rounded once at the end. Nothing here hard-codes a path: figures are story/img/<name> or /file/<repo
// path>, numbers come from /data/.
(() => {
"use strict";

// ---------------------------------------------------------------- constants and small helpers
const REDUCED = !!(window.matchMedia && matchMedia("(prefers-reduced-motion: reduce)").matches);
const BUD_LABEL = {"1pct": "1 % labels", "3pct": "3 % labels", "10pct": "10 % labels"};
const COLOURS = ["red", "yellow", "green", "grey"];
const COL_VAR = {red: "var(--c-red)", yellow: "var(--c-yellow)", green: "var(--c-green)", grey: "var(--c-grey)"};
const BEAT = {expected: "What we expected", saw: "What we saw", means: "What it means"};
const WORDS = ["none", "one", "two", "three", "four", "five", "six", "seven", "eight", "nine"];
// the four tests (section 4 of the schema); STORY.tests overrides field by field
const DEFAULT_TESTS = {
  atrnet_acc: {id: "atrnet_acc", label: "Vehicle-chip test: accuracy on the official test set (40 types, %)", short: "vehicle-chip test", dataset: "ATRNet-STAR", metric: "accuracy over 40 vehicle types, %", data_file: "classification", value_field: "acc", scale_factor: 1, alt_field: "mean_class_acc", unit: "%", n_classes: 40, start_method_id: "a0", colour: "#1f77b4", never_mix_note: "A point on this scale is not a point on any other."},
  sardet_map: {id: "sardet_map", label: "Detection test: mAP in points (6 classes, official test set)", short: "detection test", dataset: "SARDet-100K", metric: "mAP, the standard detection score, in points from 0 to 100: a found box counts when it overlaps the true box enough, and the score averages over lenient and strict overlap requirements", data_file: "detection", value_field: "map", scale_factor: 100, alt_field: "map50", unit: "points", n_classes: 6, start_method_id: "d_base", colour: "#9467bd", never_mix_note: "A point on this scale is not a point on any other."},
  sardet_chip_mpc: {id: "sardet_chip_mpc", label: "Easy chip test: mean per-class accuracy on clean chips cut from the mixed archive's own boxes (6 classes, %)", short: "easy chip test", dataset: "SARDet-100K chips", metric: "mean per-class accuracy, %", data_file: "chips", value_field: "acc", scale_factor: 1, alt_field: "overall", unit: "%", n_classes: 6, start_method_id: "c_base", colour: "#8c564b", never_mix_note: "A point on this scale is not a point on any other."},
  fair_chip_mpc: {id: "fair_chip_mpc", label: "Hard chip test: mean per-class accuracy on the clean FAIR-CSAR test chips (22 classes, %)", short: "hard chip test", dataset: "FAIR-CSAR chips", metric: "mean per-class accuracy, %", data_file: "fair_chips", value_field: "acc", scale_factor: 1, alt_field: "overall", unit: "%", n_classes: 22, start_method_id: "f_base", colour: "#e377c2", never_mix_note: "A point on this scale is not a point on any other."}
};
const ALT_PLAIN = {mean_class_acc: "mean per-class accuracy", overall: "overall accuracy", map50: "mAP at overlap 0.5"};
// plain-words name of each method family in the data files (colours come from app.css: --base, --dino, --region, ...)
const FAMILY_PLAIN = {base: "no self-supervised training (the photo-trained start)", dino: "plain view matching", lejepa: "the second view-matching method", spark: "fill-in-the-blanks training", cond: "the metadata-grouped variant", region: "object-window training and its variants", scale: "fixed-size windows"};
const KEY_PLAIN = {random: "random spots", placed: "placed on bright blobs"};
const SCENE_KEY_PLAIN = {wide_windows_empty_pct: "wide windows", small_windows_empty_pct: "small windows"};
// sub-regions (fractions of the picture) of the five composite figures, from the layout constants of make_figs.py
const panelGrid = (n, cols, x0, y0, step, size, W, H, rowStep) => Array.from({length: n}, (_, i) => ({x: (x0 + (i % cols) * step) / W, y: (y0 + Math.floor(i / cols) * (rowStep || step)) / H, w: size / W, h: size / H}));
const KNOWN = {
  "story/img/windows_vs_regions.jpg": {left: {x: 16 / 1072, y: 48 / 662, w: 512 / 1072, h: 512 / 662}, right: {x: 544 / 1072, y: 48 / 662, w: 512 / 1072, h: 512 / 662}},
  "story/img/sardet_scenes.jpg": {panels: panelGrid(6, 3, 16, 54, 416, 400, 1264, 1058, 500)},
  "story/img/fair_tiles.jpg": {panels: panelGrid(4, 4, 16, 52, 336, 320, 1360, 438)},
  "story/img/atrnet_chips.jpg": {panels: panelGrid(8, 4, 18, 56, 274, 256, 1114, 710, 322)},
  "story/img/chip_vs_scene.jpg": {chip: {x: 24 / 1352, y: 436 / 1150, w: 256 / 1352, h: 256 / 1150}, scene: {x: 304 / 1352, y: 52 / 1150, w: 1024 / 1352, h: 1024 / 1150}}
};
let UID = 0;
const uid = () => "s" + (++UID);
const fmt1 = v => (v == null || Number.isNaN(v)) ? "–" : v.toFixed(1);
const sgn = v => (v == null || Number.isNaN(v)) ? "–" : (v > 0 ? "+" : v < 0 ? "−" : "") + Math.abs(v).toFixed(1);
const num = n => (n == null ? "" : Number(n).toLocaleString("en-US"));
const isNum = v => typeof v === "number" && !Number.isNaN(v);
function r1(x) { if (x == null || Number.isNaN(x)) return null; const s = x < 0 ? -1 : 1; return s * Math.round(Math.abs(x) * 10 + 1e-9) / 10; }
// one repetition as the compare tables print it; the data files keep two decimals, so an exact .x5 tie goes to the even tenth
function r1split(x) { if (x == null || Number.isNaN(x)) return null; const s = x < 0 ? -1 : 1, hh = Math.round(Math.abs(x) * 100); if (hh % 10 === 5) { const t = Math.floor(hh / 10); return s * (t % 2 === 0 ? t : t + 1) / 10; } return s * Math.round(hh / 10) / 10; }
function niceStep(range) { if (!(range > 0)) return 1; const raw = range / 5, p = Math.pow(10, Math.floor(Math.log10(raw))), c = raw / p; return (c <= 1 ? 1 : c <= 2 ? 2 : c <= 2.5 ? 2.5 : c <= 5 ? 5 : 10) * p; }
function wrapText(s, maxChars) { const words = String(s == null ? "" : s).split(/\s+/).filter(Boolean), lines = []; let cur = ""; words.forEach(w => { if (cur && (cur + " " + w).length > maxChars) { lines.push(cur); cur = w; } else cur = cur ? cur + " " + w : w; }); if (cur) lines.push(cur); return lines.length ? lines : [""]; }
// a horizontal bar that starts square at the baseline x and ends with a rounded data end
function barShape(x, y, w, h, fill, stroke, cls) { const ww = Math.max(0.5, w), r = Math.min(4, ww / 2, h / 2); return `<path class="${cls || ""}" d="M${x},${y}h${(ww - r).toFixed(2)}a${r},${r} 0 0 1 ${r},${r}v${(h - 2 * r).toFixed(2)}a${r},${r} 0 0 1 -${r},${r}h-${(ww - r).toFixed(2)}z" fill="${fill}" stroke="${stroke || "none"}"/>`; }
function svgLines(lines, x, y, fs, anchor, fill, extra) { return lines.map((l, i) => `<text x="${x}" y="${y + i * (fs + 2)}" font-size="${fs}" text-anchor="${anchor}" fill="${fill || "var(--fg)"}" ${extra || ""}>${esc(l)}</text>`).join(""); }
const countWords = (k, n) => !n ? "not run" : k === n ? (n === 3 ? "on all three repetitions" : n === 1 ? "on the one repetition" : n === 2 ? "on both repetitions" : `on all ${WORDS[n]} repetitions`) : k === 0 ? "on none of them" : `on ${WORDS[k]} of ${WORDS[n]}`;
// a rounded difference with the sign of the unrounded one, so that +0.04 prints as +0.0 and -0.05 as -0.1, never as a bare 0.0
const sgnOf = (v, raw) => (v == null || Number.isNaN(v)) ? "–" : (Math.abs(v) < 1e-9 && isFinite(raw) && raw !== 0 ? (raw > 0 ? "+0.0" : "−0.0") : sgn(v));
const colourLabel = c => (STORY.legend && STORY.legend.colours && STORY.legend.colours[c] && STORY.legend.colours[c].label) || c;
const dotHTML = (c, extra) => `<span class="dot" data-c="${esc(c || "grey")}" ${extra || ""}></span>`;
function mulberry(seed) { let a = seed >>> 0; return () => { a = (a + 0x6D2B79F5) >>> 0; let t = a; t = Math.imul(t ^ (t >>> 15), t | 1); t ^= t + Math.imul(t ^ (t >>> 7), t | 61); return ((t ^ (t >>> 14)) >>> 0) / 4294967296; }; }

// ---------------------------------------------------------------- data: tests, files, method rows
const TESTS = {}, DATA = {};
let CHAPTERS = [], FINDINGS = {}, FIND_ORDER = [], CH_BY_NUM = {}, CH_BY_ID = {};
function setupTests() {
  Object.keys(DEFAULT_TESTS).forEach(k => TESTS[k] = {...DEFAULT_TESTS[k]});
  (STORY.tests || []).forEach(t => { if (t && t.id) TESTS[t.id] = {...(TESTS[t.id] || {}), ...t}; });
}
async function loadAll() {
  const files = [...new Set(Object.values(TESTS).map(t => t.data_file).filter(Boolean))];
  await Promise.all(files.map(async f => { try { const d = await load(f); DATA[f] = {ok: true, raw: d, byId: Object.fromEntries((d.methods || []).map(m => [m.id, m]))}; } catch (e) { DATA[f] = {ok: false, error: String(e.message || e)}; } }));
  // validate the ids the content says it uses
  const used = STORY.method_ids_used || {};
  Object.keys(used).forEach(f => { const d = DATA[f]; if (!d || !d.ok) return; (used[f] || []).forEach(id => { if (!d.byId[id]) console.warn(`story: method id "${id}" is not in /data/${f}.json`); }); });
  await loadPrinted();
}
// The compare tables the story quotes keep full precision; the data files keep two decimals per repetition, so at an
// exact rounding tie the two can differ by 0.1. The renderer therefore reads each table's printed per-repetition
// values and means (repository files served at /file/) and matches them to the data files' methods, first by
// compare_label, else by the values themselves. Anything unmatched falls back to the computed rule in rowStats.
const PRINTED_SRC = {classification: "SARDet_to_ATR/outputs/compare/cross_dataset.md", chips: "SARDet_chips/outputs/compare/chips.md", fair_chips: "FAIR_chips/outputs/compare/chips.md"};
const PRINTED = {};
function parseCompareTable(text, scale) {
  const rows = {}; let started = false, long = false;
  const num = c => { const m = String(c).trim().match(/^-?\d+(\.\d+)?/); return m ? parseFloat(m[0]) * scale : null; };
  for (const line of text.split(/\r?\n/)) {
    if (!started) { if (/^\|\s*method\s*\|/i.test(line)) { started = true; long = /\|\s*budget\s*\|/i.test(line); } continue; }
    if (/^\|\s*-+/.test(line)) continue;
    if (!line.startsWith("|")) break;
    const c = line.replace(/^\|/, "").replace(/\|\s*$/, "").split("|").map(x => x.trim());
    if (long) { if (c.length < 6) continue; const r = rows[c[0]] || (rows[c[0]] = {}); r[c[1]] = {dots: c.slice(2, 5).map(num), mean: num(c[5])}; }
    else { if (c.length < 7) continue; const r = {}; [["1pct", 1], ["3pct", 3], ["10pct", 5]].forEach(([b, k]) => r[b] = {dots: c[k].split("/").map(num), mean: num(c[k + 1])}); rows[c[0]] = r; }
  }
  return rows;
}
function joinPrinted(file, rows) {
  const d = DATA[file], test = Object.values(TESTS).find(t => t.data_file === file); if (!d || !d.ok || !test) return;
  const out = {}, labels = Object.keys(rows);
  Object.values(d.byId).forEach(m => {
    let hit = m.compare_label ? rows[m.compare_label] : null;
    if (!hit) {
      const data = {}; BUDGETS.forEach(b => data[b] = rawVals(test, m, b, [1, 2, 3]));
      const scored = labels.map(lab => { const r = rows[lab]; let bad = 0; BUDGETS.forEach(b => { const v = data[b]; if (!r[b]) { bad += present(v).length; return; } v.forEach((x, i) => { const pd = r[b].dots[i]; if (x == null && pd == null) return; if (x == null || pd == null || Math.abs(r1split(x) - pd) > 0.11) bad++; }); }); return {bad, lab}; }).sort((a, b) => a.bad - b.bad);
      if (scored.length && scored[0].bad === 0 && (scored.length < 2 || scored[1].bad > 0)) hit = rows[scored[0].lab];
    }
    if (hit) out[m.id] = hit;
  });
  PRINTED[file] = out;
  console.info(`story: compare table matched ${Object.keys(out).length} of ${Object.keys(d.byId).length} rows of /data/${file}.json`);
}
async function loadPrinted() {
  const srcs = {...PRINTED_SRC}, det = DATA.detection && DATA.detection.ok && DATA.detection.raw && DATA.detection.raw.compare_folder;
  if (det) srcs.detection = String(det).replace(/\/+$/, "") + "/summary.md";
  await Promise.all(Object.keys(srcs).map(async f => {
    if (!DATA[f] || !DATA[f].ok) return;
    try { const r = await fetch("/file/" + srcs[f], {cache: "no-store"}); if (!r.ok) return; const t = Object.values(TESTS).find(x => x.data_file === f); joinPrinted(f, parseCompareTable(await r.text(), t && t.value_field === "map" ? 100 : 1)); }
    catch (e) { console.warn("story: compare table not read for " + f, e); }
  }));
}
const methodOf = (test, id) => { const d = test && DATA[test.data_file]; return d && d.ok && id ? d.byId[id] || null : null; };
function cellOk(c) { return c && (c.status === "completed" || c.status === "from runs.csv"); }
function rawVals(test, m, budget, splits, field) { const fld = field || test.value_field, sc = field ? (test.value_field === "map" ? 100 : 1) : test.scale_factor; return splits.map(s => { const c = m.cells ? m.cells[`${budget}/${s}`] : null; return cellOk(c) && c[fld] != null ? c[fld] * sc : null; }); }
// One row at one budget: raw = the data file's values per selected repetition; dots = the values as the compare table
// prints them (fallback: rounded to one decimal); mean = the compare table's printed mean when the selected
// repetitions are exactly the ones it averaged, else the mean of the raw values rounded half away from zero.
function rowStats(test, m, budget, splits) {
  const raw = rawVals(test, m, budget, splits), pr = (PRINTED[test.data_file] && PRINTED[test.data_file][m.id] && PRINTED[test.data_file][m.id][budget]) || null;
  const dots = raw.map((v, i) => v == null ? null : (pr && pr.dots[splits[i] - 1] != null ? pr.dots[splits[i] - 1] : r1split(v))), p = present(dots);
  const computed = p.length ? r1(mean(present(raw))) : null;
  let mn = computed, source = "computed";
  if (p.length && pr && pr.mean != null && present(pr.dots).length === p.length && raw.every((v, i) => v == null || pr.dots[splits[i] - 1] != null)) { mn = pr.mean; source = "printed"; }
  else if (p.length === 1) mn = p[0];
  const alt = test.alt_field ? present(rawVals(test, m, budget, splits, test.alt_field)) : [];
  return {raw, dots, n: p.length, mean: mn, computed, source, alt: alt.length ? r1(mean(alt)) : null};
}
function resolveRow(chart, test, row) {
  const splits = row.splits || chart.splits || [1, 2, 3], budgets = chart.budgets || BUDGETS;
  const m = row.method_id ? methodOf(test, row.method_id) : null;
  const out = {...row, m, splits, family: m ? (m.family || "base") : null, isControl: row.colour_role === "control" || !!(m && m.control), stats: {}};
  if (!m) { out.missing = true; return out; }
  budgets.forEach(b => out.stats[b] = rowStats(test, m, b, splits));
  out.oneRep = budgets.every(b => present(rawVals(test, m, b, [1, 2, 3])).length <= 1);   // the data holds one repetition (not just a restricted chart)
  out.repShown = !out.oneRep && splits.length === 1 ? splits[0] : null;   // the chart restricts a three-repetition method to one repetition
  return out;
}
function refStats(chart, test, ref) { const m = methodOf(test, ref.method_id), means = {}; (chart.budgets || BUDGETS).forEach(b => means[b] = m ? rowStats(test, m, b, chart.splits || [1, 2, 3]).mean : null); return {label: ref.label || ref.method_id, means, missing: !m}; }
function pairStats(test, ma, mb, budget, splits) { const a = rawVals(test, ma, budget, splits), b = rawVals(test, mb, budget, splits), per = a.map((v, i) => v != null && b[i] != null ? v - b[i] : null), p = present(per); return {per: per.map(v => v == null ? null : r1(v)), raw: per, mean: p.length ? r1(mean(p)) : null, pos: p.filter(v => v > 0).length, neg: p.filter(v => v < 0).length, n: p.length}; }
const perText = st => st.per.map((v, i) => sgnOf(v, st.raw ? st.raw[i] : null)).join(" / ");
function resolvePairs(chart, test) { const splits = chart.splits || [1, 2, 3]; return (chart.pairs || []).map(p => { const ma = methodOf(test, p.a), mb = methodOf(test, p.b), stats = {}; (chart.budgets || BUDGETS).forEach(b => stats[b] = ma && mb ? pairStats(test, ma, mb, b, splits) : null); return {...p, stats, missing: !ma || !mb}; }); }
const rowFill = r => (r.colour_role === "start" || !r.family || r.family === "base") ? "var(--base)" : (FAM[r.family] || "var(--fg3)");
const rowOpacity = r => (r.faded || r.colour_role === "contrast" || r.colour_role === "later") ? 0.45 : 1;

// ---------------------------------------------------------------- charts: bars
function groupRows(rows, chart) {
  const key = chart.group_by_pool ? "pool" : rows.some(r => r.group) ? "group" : null;
  if (!key) return [{title: null, rows}];
  const groups = []; rows.forEach(r => { const t = r[key] || ""; let g = groups.find(x => x.title === t); if (!g) groups.push(g = {title: t, rows: []}); g.rows.push(r); });
  return groups;
}
function barsSVG(chart, test, state, W, id) {
  const budgets = chart.budgets || BUDGETS, rows = chart.rows.map(r => resolveRow(chart, test, r));
  const ref = chart.reference ? refStats(chart, test, chart.reference) : null, ref2 = chart.second_reference ? refStats(chart, test, chart.second_reference) : null;
  const multiPool = chart.group_by_pool || new Set(rows.map(r => r.pool).filter(Boolean)).size > 1;
  const stacked = W < 640 && budgets.length > 1, cols = stacked ? 1 : budgets.length;
  const labelW = Math.round(Math.min(stacked ? 150 : 240, W * (stacked ? 0.4 : 0.28))), gap = 18, panelW = Math.floor((W - labelW - gap * (cols - 1)) / cols), fs = panelW < 230 ? 11 : 12;
  const maxChars = Math.max(10, Math.floor((labelW - 14) / (fs * 0.55)));
  const repNote = r => r.missing ? "" : r.oneRep ? " (one repetition)" : r.repShown ? ` (repetition ${r.repShown})` : "";
  const laid = []; groupRows(rows, chart).forEach(g => { if (g.title) laid.push({kind: "head", title: g.title}); g.rows.forEach(r => laid.push({kind: "row", r, lines: wrapText(r.label + repNote(r), maxChars), pool: multiPool && r.pool ? wrapText(r.pool, maxChars) : []})); });
  const rowH = x => x.kind === "head" ? 24 : Math.max(27, (x.lines.length + x.pool.length) * (fs + 2) + 10);
  const top = 30, bottom = 36, panelH = top + laid.reduce((s, x) => s + rowH(x), 0) + bottom, H = stacked ? panelH * budgets.length + 8 * (budgets.length - 1) : panelH;
  let vmax = 0; rows.forEach(r => budgets.forEach(b => { const st = r.stats[b]; if (st && st.n) vmax = Math.max(vmax, st.mean, ...present(st.dots)); }));
  [ref, ref2].forEach(rf => rf && budgets.forEach(b => { if (rf.means[b] != null) vmax = Math.max(vmax, rf.means[b]); }));
  const step = niceStep(vmax || 1), right = 46;
  let xmax = Math.max(step, Math.ceil(((vmax || 1) * 1.04) / step) * step);
  if (test.unit === "%" && vmax <= 100) xmax = Math.min(xmax, 100);   // a percentage axis never runs past 100
  let s = `<svg viewBox="0 0 ${W} ${H}" role="img" aria-label="${esc(chart.title)}"><defs>`;
  new Set(rows.filter(r => r.isControl && !r.missing).map(r => r.family)).forEach(f => s += hatch(`${id}-h-${f}`, FAM[f] || "var(--fg3)"));
  s += `</defs>`;
  budgets.forEach((b, k) => {
    const px = stacked ? labelW : labelW + k * (panelW + gap), py = stacked ? k * (panelH + 8) : 0, sx = v => px + (v / xmax) * (panelW - right);
    s += `<text x="${px}" y="${py + 14}" font-size="12.5" font-weight="600" fill="var(--fg)">${esc(BUD_LABEL[b] || b)}</text>`;
    for (let t = 0; t <= xmax + 1e-9; t += step) s += `<line x1="${sx(t)}" x2="${sx(t)}" y1="${py + top - 6}" y2="${py + panelH - bottom + 4}" stroke="var(--grid)"/><text x="${sx(t)}" y="${py + panelH - bottom + 17}" font-size="10" text-anchor="middle" fill="var(--fg3)">${+t.toFixed(4)}</text>`;
    s += `<text x="${px + panelW - right}" y="${py + panelH - 5}" font-size="10.5" text-anchor="end" fill="var(--fg3)">${esc(chart.metric_label || test.metric || "")}</text>`;
    if (ref && ref.means[b] != null) s += `<line x1="${sx(ref.means[b])}" x2="${sx(ref.means[b])}" y1="${py + top - 8}" y2="${py + panelH - bottom + 4}" stroke="var(--ref)" stroke-width="1.5" stroke-dasharray="4 3"/>`;
    if (ref2 && ref2.means[b] != null) s += `<line x1="${sx(ref2.means[b])}" x2="${sx(ref2.means[b])}" y1="${py + top - 8}" y2="${py + panelH - bottom + 4}" stroke="var(--fg3)" stroke-width="1.2" stroke-dasharray="${chart.second_reference.style === "faint" ? "1 3" : "1.5 2.5"}" opacity="${chart.second_reference.style === "faint" ? 0.6 : 1}"/>`;
    let y = py + top, idx = 0, gi = -1;
    laid.forEach(x => {
      const hgt = rowH(x);
      if (x.kind === "head") { gi++; if (k === 0 || stacked) s += `<text x="0" y="${y + 16}" font-size="11" font-weight="700" letter-spacing=".06em" fill="var(--fg2)">${esc(String(x.title).toUpperCase())}</text>`; s += `<line x1="${px}" x2="${px + panelW - right}" y1="${y + hgt - 1}" y2="${y + hgt - 1}" stroke="var(--line)"/>`; y += hgt; return; }
      const r = x.r, cy = y + hgt / 2, st = r.stats[b];
      if (k === 0 || stacked) { const nl = x.lines.length + x.pool.length, ly = y + (hgt - nl * (fs + 2)) / 2 + fs - 1; s += svgLines(x.lines, labelW - 12, ly, fs, "end", r.missing ? "var(--fg3)" : "var(--fg)"); s += svgLines(x.pool, labelW - 12, ly + x.lines.length * (fs + 2), fs - 1.5, "end", "var(--fg3)"); }
      if (r.missing) s += `<text x="${sx(0) + 6}" y="${cy + 4}" font-size="11" font-style="italic" fill="var(--fg3)">not collected</text>`;
      else if (!st || !st.n) s += `<text x="${sx(0) + 6}" y="${cy + 4}" font-size="11" fill="var(--fg3)">not run</text>`;
      else {
        const dots = present(st.dots), fill = r.isControl ? `url(#${id}-h-${r.family})` : rowFill(r), stroke = r.isControl ? (FAM[r.family] || "var(--fg3)") : "none";
        const typed = Array.isArray(r.values) && isNum(r.values[budgets.indexOf(b)]) && Math.abs(r.values[budgets.indexOf(b)] - st.mean) > 0.05 ? ` · the value written in the story text is ${fmt1(r.values[budgets.indexOf(b)])}` : "";
        const rounding = st.source === "printed" && st.computed != null && Math.abs(st.computed - st.mean) > 0.05 ? ` · the data file's two-decimal values give ${fmt1(st.computed)} (rounding)` : "";
        const alt = st.alt != null && test.alt_field ? ` · ${ALT_PLAIN[test.alt_field] || test.alt_field} ${fmt1(st.alt)}` : "";
        const tip = `${esc(r.label)}${esc(repNote(r))}, ${esc(BUD_LABEL[b] || b)}: ${fmt1(st.mean)} (${r.repShown ? `repetition ${r.repShown}` : `repetitions ${st.dots.map(fmt1).join(" / ")}`})${rounding}${alt}${typed}${r.pool ? ` · pile: ${esc(r.pool)}` : ""}`;
        // the group delay (--g) belongs to the two-stage reveal only; the per-row stagger is capped so a tall chart finishes within about a second
        s += `<g class="sb" data-tip="${tip}" style="--i:${Math.min(idx, 12)}${chart.animate === "two-stage" ? `;--g:${Math.max(0, gi)}` : ""}" opacity="${r.isControl ? Math.min(0.9, rowOpacity(r)) : rowOpacity(r)}">`;
        s += barShape(sx(0), cy - 8, sx(st.mean) - sx(0), 16, fill, stroke, "sb-bar");
        dots.forEach(v => s += `<circle class="sb-dot" cx="${sx(v)}" cy="${cy}" r="3.2" fill="var(--fg)" stroke="var(--surface)" stroke-width="1.5"/>`);
        s += `<text class="sb-val mono" x="${Math.max(sx(st.mean), ...dots.map(sx)) + 7}" y="${cy + 4}" font-size="11.5" fill="var(--fg)">${fmt1(st.mean)}</text>`;
        s += `<rect x="${px}" y="${y}" width="${panelW}" height="${hgt}" fill="transparent"/></g>`;
      }
      y += hgt; idx++;
    });
  });
  return {svg: s + `</svg>`, rows, ref, ref2, multiPool};
}
function barsLegend(rows, ref, ref2) {
  const items = [], seen = new Set();
  rows.forEach(r => { if (r.missing) return; const key = (r.isControl ? "c-" : "") + r.family; if (seen.has(key)) return; seen.add(key);
    items.push(r.isControl ? `<span><i style="background:repeating-linear-gradient(45deg, ${FAM[r.family] || "var(--fg3)"} 0 3px, var(--surface) 3px 6px)"></i>control (lighter, hatched): the same recipe minus the ingredient under test</span>` : `<span><i style="background:${rowFill(r)}"></i>${esc(FAMILY_PLAIN[r.family] || r.family)}</span>`); });
  if (ref) items.push(`<span><i class="line"></i>dashed line: ${esc(ref.label)}</span>`);
  if (ref2) items.push(`<span><i class="line2"></i>dotted line: ${esc(ref2.label)}</span>`);
  items.push(`<span><i class="dotm"></i>dots: the repetitions (hover a bar)</span>`);
  return `<div class="clegend">${items.join("")}</div>`;
}
function barsTable(chart, test, rows, multiPool) {
  const budgets = chart.budgets || BUDGETS;
  const repNote = r => r.missing ? "" : r.oneRep ? " (one repetition)" : r.repShown ? ` (repetition ${r.repShown})` : "";
  return `<div class="tw"><table><thead><tr><th>training recipe</th>${multiPool ? "<th>pile</th>" : ""}${budgets.map(b => `<th class="num">${esc(BUD_LABEL[b] || b)}</th><th>repetitions</th>`).join("")}</tr></thead><tbody>${rows.map(r => `<tr class="${r.isControl ? "ctrl" : ""}"><td>${esc(r.label)}${esc(repNote(r))}</td>${multiPool ? `<td>${esc(r.pool || "")}</td>` : ""}${budgets.map(b => { const st = r.stats[b]; return r.missing ? `<td class="missing" colspan="2">not collected</td>` : !st || !st.n ? `<td class="missing" colspan="2">not run</td>` : `<td class="num">${fmt1(st.mean)}</td><td class="num">${st.dots.map(fmt1).join(" / ")}</td>`; }).join("")}</tr>`).join("")}</tbody></table></div><div class="source">${esc(chart.metric_label || test.metric || "")}; averages as printed in our result tables.</div>`;
}

// ---------------------------------------------------------------- charts: paired differences
function pairsSVG(chart, test, pairs, W) {
  const budgets = chart.budgets || BUDGETS, stacked = W < 640 && budgets.length > 1, cols = stacked ? 1 : budgets.length;
  const labelW = Math.round(Math.min(stacked ? 150 : 240, W * (stacked ? 0.4 : 0.28))), gap = 18, panelW = Math.floor((W - labelW - gap * (cols - 1)) / cols), fs = panelW < 230 ? 11 : 12, maxChars = Math.max(10, Math.floor((labelW - 14) / (fs * 0.55)));
  const laid = pairs.map(p => ({p, lines: wrapText(p.label, maxChars)}));
  const rowH = x => Math.max(40, x.lines.length * (fs + 2) + 14), top = 30, bottom = 36, panelH = top + laid.reduce((s, x) => s + rowH(x), 0) + bottom, H = stacked ? panelH * budgets.length + 8 * (budgets.length - 1) : panelH;
  let amax = 0; pairs.forEach(p => budgets.forEach(b => { const st = p.stats[b]; if (st && st.n) amax = Math.max(amax, ...present(st.per).map(Math.abs), Math.abs(st.mean)); }));
  const step = niceStep(2 * (amax || 1)), lim = Math.max(step, Math.ceil(((amax || 1) * 1.08) / step) * step), right = 54;   // about five labelled ticks across -lim..lim
  let s = `<svg viewBox="0 0 ${W} ${H}" role="img" aria-label="${esc(chart.title)}: differences on the same repetition and budget">`;
  budgets.forEach((b, k) => {
    const px = stacked ? labelW : labelW + k * (panelW + gap), py = stacked ? k * (panelH + 8) : 0, plotW = panelW - right, sx = v => px + ((v + lim) / (2 * lim)) * plotW;
    s += `<text x="${px}" y="${py + 14}" font-size="12.5" font-weight="600" fill="var(--fg)">${esc(BUD_LABEL[b] || b)}</text>`;
    for (let t = -lim; t <= lim + 1e-9; t += step) { const z = Math.abs(t) < 1e-9; s += `<line x1="${sx(t)}" x2="${sx(t)}" y1="${py + top - 6}" y2="${py + panelH - bottom + 4}" stroke="${z ? "var(--ref)" : "var(--grid)"}" stroke-width="${z ? 1.4 : 1}"/><text x="${sx(t)}" y="${py + panelH - bottom + 17}" font-size="10" text-anchor="middle" fill="var(--fg3)">${t > 0 ? "+" : ""}${+t.toFixed(4)}</text>`; }
    s += `<text x="${px + plotW}" y="${py + panelH - 5}" font-size="10.5" text-anchor="end" fill="var(--fg3)">difference, ${test.unit === "points" ? "mAP points" : "accuracy points"}</text>`;
    let y = py + top;
    laid.forEach((x, idx) => {
      const hgt = rowH(x), p = x.p, cy = y + hgt / 2 - 5, st = p.stats[b];
      if (k === 0 || stacked) s += svgLines(x.lines, labelW - 12, y + (hgt - x.lines.length * (fs + 2)) / 2 + fs - 1, fs, "end", p.missing ? "var(--fg3)" : "var(--fg)");
      if (p.missing) s += `<text x="${sx(0) + 6}" y="${cy + 4}" font-size="11" font-style="italic" fill="var(--fg3)">not collected</text>`;
      else if (!st || !st.n) s += `<text x="${sx(0) + 6}" y="${cy + 4}" font-size="11" fill="var(--fg3)">not run</text>`;
      else {
        const neg = p.expected_sign === "negative", k2 = neg ? st.neg : st.pos, words = `${neg ? "negative" : "positive"} ${countWords(k2, st.n)}`;
        const col = st.mean > 0 ? "var(--good)" : st.mean < 0 ? "var(--bad)" : "var(--fg3)", per = present(st.per);
        const pts = st.per.map((v, i) => v == null ? null : {v, raw: st.raw ? st.raw[i] : v}).filter(Boolean);   // the dot's colour follows the unrounded sign, like the count
        s += `<g class="sb" data-tip="${esc(p.label)}, ${esc(BUD_LABEL[b] || b)}: mean ${sgn(st.mean)} (per repetition ${perText(st)}); ${words}${p.note ? "; " + esc(p.note) : ""}" style="--i:${idx}">`;
        s += `<rect class="sb-bar" x="${Math.min(sx(0), sx(st.mean))}" y="${cy - 6}" width="${Math.abs(sx(st.mean) - sx(0))}" height="12" rx="2" fill="${col}" opacity=".3"/>`;
        pts.forEach(q => s += `<circle class="sb-dot" cx="${sx(q.v)}" cy="${cy}" r="4" fill="${q.raw > 0 ? "var(--good)" : q.raw < 0 ? "var(--bad)" : "var(--fg3)"}" stroke="var(--surface)" stroke-width="1.5"/>`);
        const lx = st.mean >= 0 ? Math.max(sx(st.mean), ...per.map(sx)) + 7 : Math.min(sx(st.mean), ...per.map(sx)) - 7;
        s += `<text class="sb-val mono" x="${lx}" y="${cy + 4}" font-size="11.5" text-anchor="${st.mean >= 0 ? "start" : "end"}" fill="${col}">${sgn(st.mean)}</text>`;
        s += `<text class="sb-val" x="${px + plotW}" y="${cy + 17}" font-size="9.5" text-anchor="end" fill="var(--fg3)">${esc(words)}</text>`;
        s += `<rect x="${px}" y="${y}" width="${panelW}" height="${hgt}" fill="transparent"/></g>`;
      }
      y += hgt;
    });
  });
  return s + `</svg>`;
}
function pairsTable(chart, test, pairs) {
  const budgets = chart.budgets || BUDGETS;
  return `<div class="tw"><table><thead><tr><th>difference</th>${budgets.map(b => `<th class="num">${esc(BUD_LABEL[b] || b)}</th><th>per repetition</th><th>direction</th>`).join("")}</tr></thead><tbody>${pairs.map(p => `<tr><td>${esc(p.label)}</td>${budgets.map(b => { const st = p.stats[b]; if (p.missing) return `<td class="missing" colspan="3">not collected</td>`; if (!st || !st.n) return `<td class="missing" colspan="3">not run</td>`; const neg = p.expected_sign === "negative"; return `<td class="num ${st.mean > 0 ? "good" : st.mean < 0 ? "bad" : ""}">${sgn(st.mean)}</td><td class="num">${perText(st)}</td><td class="sub">${neg ? "negative" : "positive"} ${countWords(neg ? st.neg : st.pos, st.n)}</td>`; }).join("")}</tr>`).join("")}</tbody></table></div><div class="source">Each difference is "first minus second" on the same repetition and the same label budget, averaged over the repetitions; the three budgets of one repetition share one self-supervised run, so these are comparisons, not independent trials.</div>`;
}

// ---------------------------------------------------------------- charts: the window-size curve
function curveSVG(chart, test, W) {
  const budgets = chart.budgets || BUDGETS, xs = (chart.x && chart.x.values) || chart.rows.map((_, i) => i + 1), numeric = xs.every(isNum);
  const rows = chart.rows.map(r => resolveRow(chart, test, r)), ref = chart.reference ? resolveRow(chart, test, {method_id: chart.reference.method_id, label: chart.reference.label}) : null;
  const marks = (chart.marks || []).map(mk => ({...mk, r: resolveRow(chart, test, mk)}));
  const gain = (r, b) => { if (!ref || r.missing || ref.missing) return null; const a = r.stats[b], c = ref.stats[b]; if (!a || !c || a.mean == null || c.mean == null) return null; const per = present(a.raw.map((v, i) => v != null && c.raw[i] != null ? v - c.raw[i] : null)); return {mean: per.length ? r1(mean(per)) : r1(a.mean - c.mean), lo: per.length ? Math.min(...per) : null, hi: per.length ? Math.max(...per) : null, per}; };   // the paired mean, like every other chart; the printed means only when no repetition values exist
  const stacked = W < 700 && budgets.length > 1, cols = stacked ? 1 : budgets.length, gap = 22, left = 44, right = marks.length ? 64 : 24, panelW = Math.floor((W - gap * (cols - 1)) / cols), plotW = panelW - left - right, top = 30, bottom = 64, panelH = 250, H = stacked ? panelH * budgets.length : panelH;
  const pts = {}; let lo = 0, hi = 0;
  budgets.forEach(b => { pts[b] = rows.map(r => gain(r, b)); pts[b].forEach(g => { if (g) { lo = Math.min(lo, g.lo == null ? g.mean : g.lo); hi = Math.max(hi, g.hi == null ? g.mean : g.hi); } }); marks.forEach(mk => { const g = gain(mk.r, b); mk["g_" + b] = g; if (g) { lo = Math.min(lo, g.mean); hi = Math.max(hi, g.mean); } }); });
  const step = niceStep((hi - lo) || 1), ylo = Math.floor((lo - 0.2) / step) * step, yhi = Math.ceil((hi + 0.2) / step) * step;
  const xmin = numeric ? Math.log2(Math.min(...xs)) : 0, xmaxv = numeric ? Math.log2(Math.max(...xs)) : Math.max(1, xs.length - 1);
  const xpos = (v, i) => numeric ? (Math.log2(v) - xmin) / ((xmaxv - xmin) || 1) : i / ((xs.length - 1) || 1);
  const symbol = (sym, x, y, fill) => sym === "star" ? `<path d="${[0, 1, 2, 3, 4].map(i => { const a1 = -Math.PI / 2 + i * 2 * Math.PI / 5, a2 = a1 + Math.PI / 5; return `${i ? "L" : "M"}${(x + 7 * Math.cos(a1)).toFixed(1)},${(y + 7 * Math.sin(a1)).toFixed(1)}L${(x + 3 * Math.cos(a2)).toFixed(1)},${(y + 3 * Math.sin(a2)).toFixed(1)}`; }).join("")}Z" fill="${fill}" stroke="var(--surface)" stroke-width="1"/>` : sym === "square" ? `<rect x="${x - 5}" y="${y - 5}" width="10" height="10" fill="${fill}" stroke="var(--surface)" stroke-width="1"/>` : `<circle cx="${x}" cy="${y}" r="5" fill="${fill}" stroke="var(--surface)" stroke-width="1"/>`;
  let s = `<svg viewBox="0 0 ${W} ${H}" role="img" aria-label="${esc(chart.title)}">`;
  budgets.forEach((b, k) => {
    const px = stacked ? 0 : k * (panelW + gap), py = stacked ? k * panelH : 0, sx = (v, i) => px + left + xpos(v, i) * plotW, sy = v => py + top + (1 - (v - ylo) / ((yhi - ylo) || 1)) * (panelH - top - bottom);
    s += `<text x="${px + left}" y="${py + 14}" font-size="12.5" font-weight="600" fill="var(--fg)">${esc(BUD_LABEL[b] || b)}</text>`;
    for (let t = ylo; t <= yhi + 1e-9; t += step) { const z = Math.abs(t) < 1e-9; s += `<line x1="${px + left}" x2="${px + left + plotW}" y1="${sy(t)}" y2="${sy(t)}" stroke="${z ? "var(--ref)" : "var(--grid)"}" stroke-dasharray="${z ? "4 3" : "none"}"/><text x="${px + left - 6}" y="${sy(t) + 3.5}" font-size="10" text-anchor="end" fill="var(--fg3)">${t > 0 ? "+" : ""}${+t.toFixed(4)}</text>`; }
    xs.forEach((v, i) => s += `<text x="${sx(v, i)}" y="${py + panelH - bottom + 16}" font-size="10.5" text-anchor="middle" fill="var(--fg2)">${esc(String(v))}</text>`);
    if (chart.x && chart.x.ticks && numeric) chart.x.ticks.forEach((t, i) => { if (t.value < Math.min(...xs) || t.value > Math.max(...xs)) return; const x = sx(t.value, 0); s += `<path d="M${x},${py + panelH - bottom + 22}l-3.5,6h7z" fill="var(--fg3)"/><text x="${x}" y="${py + panelH - bottom + 38 + (i % 2) * 11}" font-size="9.5" text-anchor="middle" fill="var(--fg3)">${esc(t.label)}</text>`; });
    s += `<text x="${px + left + plotW / 2}" y="${py + panelH - 4}" font-size="10.5" text-anchor="middle" fill="var(--fg3)">${esc((chart.x && chart.x.label) || "")}</text>`;
    s += `<text transform="translate(${px + 10},${py + top + (panelH - top - bottom) / 2}) rotate(-90)" font-size="10.5" text-anchor="middle" fill="var(--fg3)">${esc(chart.metric_label || "")}</text>`;
    const col = rows.length ? rowFill(rows[0]) : "var(--scale)", have = pts[b].map((g, i) => g ? {g, i} : null).filter(Boolean);
    if (have.length) {
      const band = have.filter(h => h.g.lo != null); if (band.length > 1) s += `<path class="cv-band" d="M${band.map(h => `${sx(xs[h.i], h.i)},${sy(h.g.hi)}`).join("L")}L${band.slice().reverse().map(h => `${sx(xs[h.i], h.i)},${sy(h.g.lo)}`).join("L")}Z" fill="${col}" opacity=".18"/>`;
      s += `<polyline class="cv-line" points="${have.map(h => `${sx(xs[h.i], h.i)},${sy(h.g.mean)}`).join(" ")}" fill="none" stroke="${col}" stroke-width="2.2"/>`;
      have.forEach(h => s += `<g class="sb" data-tip="${esc(rows[h.i].label)}, ${esc(BUD_LABEL[b] || b)}: ${sgn(h.g.mean)} over ${esc(ref ? ref.label : "the reference")} (per repetition ${h.g.per.map(v => sgn(r1(v))).join(" / ")})"><circle class="cv-pt" cx="${sx(xs[h.i], h.i)}" cy="${sy(h.g.mean)}" r="4.5" fill="${col}" stroke="var(--surface)" stroke-width="1.5"/><text class="cv-lab mono" x="${sx(xs[h.i], h.i)}" y="${sy(h.g.mean) - 9}" font-size="10.5" text-anchor="middle" fill="var(--fg)">${sgn(h.g.mean)}</text></g>`);
    }
    marks.forEach((mk, j) => { const g = mk["g_" + b]; if (!g) return; const x = px + left + plotW + 22 + j * 28, fill = mk.r.isControl || mk.colour_role === "control" ? "var(--fg3)" : rowFill(mk.r);
      const close = marks.slice(0, j).some(o => o["g_" + b] && Math.abs(sy(o["g_" + b].mean) - sy(g.mean)) < 14), ly = close ? sy(g.mean) + 18 : sy(g.mean) - 10;   // a label goes below its mark when a neighbour's label sits above
      s += `<g class="sb cv-pt" data-tip="${esc(mk.label)}, ${esc(BUD_LABEL[b] || b)}: ${sgn(g.mean)} over ${esc(ref ? ref.label : "the reference")} (per repetition ${g.per.map(v => sgn(r1(v))).join(" / ")})">${symbol(mk.symbol, x, sy(g.mean), fill)}<text class="cv-lab mono" x="${x}" y="${ly}" font-size="10" text-anchor="middle" fill="var(--fg)">${sgn(g.mean)}</text></g>`; });
    rows.forEach((r, i) => { if (r.missing) s += `<text x="${sx(xs[i], i)}" y="${sy(0) - 6}" font-size="9.5" text-anchor="middle" fill="var(--fg3)">not collected</text>`; });
  });
  s += `</svg>`;
  const legend = `<div class="clegend"><span><i style="background:${rows.length ? rowFill(rows[0]) : "var(--scale)"}"></i>gain over ${esc(ref ? ref.label : "the reference")}, mean of the repetitions</span><span><i style="background:${rows.length ? rowFill(rows[0]) : "var(--scale)"};opacity:.25"></i>shaded: the spread across the repetitions</span>${marks.map(mk => `<span>${mk.symbol === "star" ? "★" : mk.symbol === "square" ? "■" : "●"} ${esc(mk.label)}</span>`).join("")}<span><i class="line"></i>dashed: no gain</span></div>`;
  const table = `<div class="tw"><table><thead><tr><th>training recipe</th>${budgets.map(b => `<th class="num">${esc(BUD_LABEL[b] || b)}: gain</th><th>per repetition</th>`).join("")}</tr></thead><tbody>${rows.map((r, i) => `<tr><td>${esc(r.label)}</td>${budgets.map(b => { const g = pts[b][i]; return g ? `<td class="num">${sgn(g.mean)}</td><td class="num">${g.per.map(v => sgn(r1(v))).join(" / ")}</td>` : `<td class="missing" colspan="2">${r.missing ? "not collected" : "not run"}</td>`; }).join("")}</tr>`).join("")}${marks.map(mk => `<tr><td>${esc(mk.label)}</td>${budgets.map(b => { const g = mk["g_" + b]; return g ? `<td class="num">${sgn(g.mean)}</td><td class="num">${g.per.map(v => sgn(r1(v))).join(" / ")}</td>` : `<td class="missing" colspan="2">not collected</td>`; }).join("")}</tr>`).join("")}</tbody></table></div>`;
  return {svg: s, legend, table};
}

// ---------------------------------------------------------------- charts: diagnostics (typed values, visibly different style)
function diagSVG(chart, W) {
  const panels = chart.panels && chart.panels.length ? chart.panels : [{title: "", metric_label: chart.metric_label, rows: chart.rows || [], reference: chart.reference && isNum(chart.reference.value) ? chart.reference : null, x_labels: chart.x_labels}];
  const labelW = Math.round(Math.min(250, W * 0.34)), fs = W < 520 ? 11 : 12, maxChars = Math.max(10, Math.floor((labelW - 14) / (fs * 0.55))), right = 50, plotW = W - labelW - right;
  // two shapes of panel: one value per repetition (hollow dots and their mean) or one value per named case such as a
  // budget, an archive, a finder or an archive part (one outlined bar per case; averaging across cases would mean nothing)
  const isCat = p => Array.isArray(p.x_labels) && p.x_labels.length > 0 && !p.x_labels.every(l => /^repetition/i.test(String(l)));
  const valText = (r, i, v) => (r.value_labels && r.value_labels[i] != null) ? String(r.value_labels[i]) : fmt1(v);
  const catH = c => Math.max(17, c.lines.length * (fs + 1) + 6);
  let H = 0;
  const panelsLaid = panels.map(p => {
    const cat = isCat(p), top = p.title ? 44 : 26;
    const laid = (p.rows || []).map(r => { const vals = r.values || [], nums = vals.filter(isNum); return {r, vals, nums, lines: wrapText(r.label, maxChars), head: cat ? wrapText(r.label, Math.max(20, Math.floor((W - 10) / (fs * 0.55)))) : [], cats: cat ? vals.map((v, i) => ({v, i, lines: wrapText(String(p.x_labels[i] == null ? "" : p.x_labels[i]), maxChars - 2)})) : []}; });
    const rowH = x => cat ? x.head.length * (fs + 2) + 8 + x.cats.reduce((s, c) => s + catH(c), 0) + 6 : Math.max(27, x.lines.length * (fs + 2) + 10);
    const ph = top + laid.reduce((s, x) => s + rowH(x), 0) + 34;
    const vmax = Math.max(1, ...laid.flatMap(x => x.nums), p.reference && isNum(p.reference.value) ? p.reference.value : 0), vmin = Math.min(0, ...laid.flatMap(x => x.nums));
    return {p, cat, laid, rowH, top, ph, vmax, vmin};
  });
  panelsLaid.forEach(P => { P.py = H; H += P.ph + 6; });
  let s = `<svg viewBox="0 0 ${W} ${H}" role="img" aria-label="${esc(chart.title)}">`;
  panelsLaid.forEach((P, pi) => {
    const {p, cat, laid, rowH, top, ph, py} = P, step = niceStep(P.vmax - P.vmin), xmax = Math.ceil(((P.vmax - P.vmin) * 1.04 + P.vmin) / step) * step, xmin = Math.floor(P.vmin / step) * step, sx = v => labelW + ((v - xmin) / ((xmax - xmin) || 1)) * plotW, x0 = sx(Math.max(xmin, 0));
    if (p.title) s += svgLines(wrapText(p.title, Math.floor(W / (12 * 0.55))), 0, py + 14, 12.5, "start", "var(--fg)", 'font-weight="600"');
    for (let t = xmin; t <= xmax + 1e-9; t += step) s += `<line x1="${sx(t)}" x2="${sx(t)}" y1="${py + top - 4}" y2="${py + ph - 30}" stroke="var(--grid)"/><text x="${sx(t)}" y="${py + ph - 16}" font-size="10" text-anchor="middle" fill="var(--fg3)">${+t.toFixed(4)}</text>`;
    s += `<text x="${labelW + plotW}" y="${py + ph - 3}" font-size="10.5" text-anchor="end" fill="var(--fg3)">${esc(p.metric_label || chart.metric_label || "")}</text>`;
    if (p.reference && isNum(p.reference.value)) s += `<line x1="${sx(p.reference.value)}" x2="${sx(p.reference.value)}" y1="${py + top - 8}" y2="${py + ph - 30}" stroke="var(--fg2)" stroke-width="1.3" stroke-dasharray="1.5 3"/><text x="${sx(p.reference.value) + 4}" y="${py + top - 10}" font-size="9.5" fill="var(--fg3)">${esc(p.reference.label || "reference")} ${fmt1(p.reference.value)}</text>`;
    let y = py + top, idx = 0;
    laid.forEach(x => {
      const hgt = rowH(x), r = x.r, col = r.colour_role === "contrast" ? "var(--fg3)" : "var(--fg2)", op = r.faded || r.colour_role === "contrast" ? 0.55 : 1;
      if (cat) {
        s += svgLines(x.head, 0, y + fs + 2, fs, "start", "var(--fg)", `font-weight="600" opacity="${op}"`);
        let yy = y + x.head.length * (fs + 2) + 8;
        x.cats.forEach(c => {
          const h = catH(c), cy = yy + h / 2;
          s += svgLines(c.lines, labelW - 12, cy - ((c.lines.length - 1) * (fs + 1)) / 2 + (fs - 1) / 2 - 1, fs - 1, "end", "var(--fg2)");
          if (!isNum(c.v)) s += `<text x="${x0 + 6}" y="${cy + 4}" font-size="11" fill="var(--fg3)">no value</text>`;
          else {
            const tip = `${esc(r.label)}, ${esc(String(p.x_labels[c.i]))}: ${esc(valText(r, c.i, c.v))}${r.note ? " · " + esc(r.note) : ""}`;
            s += `<g class="sb" data-tip="${tip}" style="--i:${idx}" opacity="${op}"><rect class="sb-bar" x="${Math.min(x0, sx(c.v))}" y="${cy - 6}" width="${Math.max(0.5, Math.abs(sx(c.v) - x0))}" height="12" rx="2" fill="none" stroke="${col}" stroke-dasharray="3 2"/><text class="sb-val mono" x="${Math.max(x0, sx(c.v)) + 7}" y="${cy + 4}" font-size="11" fill="var(--fg)">${esc(valText(r, c.i, c.v))}</text><rect x="${labelW}" y="${yy}" width="${plotW + right}" height="${h}" fill="transparent"/></g>`;
          }
          yy += h; idx++;
        });
      } else {
        const cy = y + hgt / 2;
        s += svgLines(x.lines, labelW - 12, y + (hgt - x.lines.length * (fs + 2)) / 2 + fs - 1, fs, "end", "var(--fg)");
        if (!x.nums.length) { s += `<text x="${x0 + 6}" y="${cy + 4}" font-size="11" fill="var(--fg3)">no value</text>`; y += hgt; return; }
        const m = r1(mean(x.nums)), labs = r.value_labels || (p.x_labels ? p.x_labels : x.vals.length === 3 ? ["repetition 1", "repetition 2", "repetition 3"] : []);   // dots-and-mean panels hold one value per repetition
        const tip = `${esc(r.label)}: ${x.vals.map((v, i) => `${labs[i] ? esc(labs[i]) + " " : ""}${v == null ? "–" : fmt1(v)}`).join(", ")}${r.note ? " · " + esc(r.note) : ""}`;
        s += `<g class="sb" data-tip="${tip}" style="--i:${idx}" opacity="${op}"><rect class="sb-bar" x="${Math.min(x0, sx(m))}" y="${cy - 7}" width="${Math.max(0.5, Math.abs(sx(m) - x0))}" height="14" rx="2" fill="none" stroke="${col}" stroke-dasharray="3 2"/>`;
        x.nums.forEach(v => s += `<circle class="sb-dot" cx="${sx(v)}" cy="${cy}" r="4" fill="var(--surface)" stroke="${col}" stroke-width="1.8"/>`);
        s += `<text class="sb-val mono" x="${Math.max(sx(m), ...x.nums.map(sx)) + 8}" y="${cy + 4}" font-size="11.5" fill="var(--fg)">${fmt1(m)}</text><rect x="${labelW}" y="${y}" width="${plotW + right}" height="${hgt}" fill="transparent"/></g>`;
        idx++;
      }
      y += hgt;
    });
    if (pi < panelsLaid.length - 1) s += `<line x1="0" x2="${W}" y1="${py + ph + 2}" y2="${py + ph + 2}" stroke="var(--line)"/>`;
  });
  s += `</svg>`;
  const cap = P => P.p.title ? `<caption style="text-align:left;padding:6px 0;font-weight:600">${esc(P.p.title)}</caption>` : "";
  const table = panelsLaid.map(P => P.cat
    ? `<div class="tw"><table>${cap(P)}<thead><tr><th>what was measured</th>${P.p.x_labels.map(l => `<th class="num">${esc(String(l))}</th>`).join("")}</tr></thead><tbody>${P.laid.map(x => `<tr><td>${esc(x.r.label)}${x.r.note ? `<br><small class="sub">${esc(x.r.note)}</small>` : ""}</td>${P.p.x_labels.map((l, i) => `<td class="num">${x.vals[i] == null ? "–" : esc(valText(x.r, i, x.vals[i]))}</td>`).join("")}</tr>`).join("")}</tbody></table></div><div class="source">${esc(P.p.metric_label || chart.metric_label || "")}</div>`
    : `<div class="tw"><table>${cap(P)}<thead><tr><th>what was measured</th><th>values (${esc(P.p.metric_label || chart.metric_label || "")})</th><th class="num">mean</th></tr></thead><tbody>${P.laid.map(x => `<tr><td>${esc(x.r.label)}${x.r.note ? `<br><small class="sub">${esc(x.r.note)}</small>` : ""}</td><td class="num">${x.vals.map(v => v == null ? "–" : fmt1(v)).join(" / ")}${x.r.value_labels ? `<br><small>${x.r.value_labels.map(esc).join(" / ")}</small>` : ""}</td><td class="num">${x.nums.length ? fmt1(r1(mean(x.nums))) : "–"}</td></tr>`).join("")}</tbody></table></div>`).join("");
  const anyCat = panelsLaid.some(P => P.cat), anyRep = panelsLaid.some(P => !P.cat), anyRef = panels.some(p => p.reference && isNum(p.reference.value));
  const legend = `<div class="clegend">${anyCat ? `<span><i style="border:1.5px dashed var(--fg2);background:none"></i>outlined bar: a measured value entered by hand, one per named case</span>` : ""}${anyRep ? `<span><i style="border:1.5px dashed var(--fg2);background:none"></i>outlined bar: the average of the hand-entered values</span><span><i class="dotm" style="background:var(--surface);border:1.8px solid var(--fg2)"></i>hollow dots: the values</span>` : ""}${anyRef ? `<span><i class="line2"></i>dotted: the reference</span>` : ""}</div>`;
  return {svg: s, table, legend};
}
// ---------------------------------------------------------------- chart block: header, tools, body
const POOL_NAMES = {none: "none (the ImageNet start)", atr: "ATRNet-STAR chips (65,387 unlabeled chips)", sardet: "SARDet-100K scenes (94,034 scenes)", fair_tiles: "FAIR-CSAR tiles (19,036 native 1 m tiles)", fair_down: "FAIR-CSAR tiles, downsampled (10,769)"};
const TEST_KEY = {atrnet_acc: ["ATRNet-STAR chips, 1 / 3 / 10 % of the labels", "ATRNet-STAR official test set, 40 vehicle types"], sardet_map: ["SARDet-100K detection labels, 1 / 3 / 10 %", "SARDet-100K official test set, 6 classes"], sardet_chip_mpc: ["SARDet-100K chips, 1 / 3 / 10 % of the labels", "clean SARDet-100K test chips, 6 classes"], fair_chip_mpc: ["FAIR-CSAR chips, 1 / 3 / 10 % of the labels", "clean FAIR-CSAR test chips, 22 classes"]};
function keyLine(parts) { return `<div class="dkey" role="note">${parts.map(([k, v]) => `<span><b>${esc(k)}</b>${esc(v)}</span>`).join("")}</div>`; }
function chartKey(chart, test) {   // what every chart was made from: the unlabeled pile, the labeled fine-tuning set, the test set, the repetitions
  if (chart.datasets) return keyLine([["key", chart.datasets]]);
  const diag = chart.kind === "diagnostic" || chart.test === "diagnostic";
  const ids = new Set();
  (chart.rows || []).forEach(r => r.method_id && ids.add(String(r.method_id).replace(/^diag-/, "")));
  (chart.panels || []).forEach(p => (p.rows || []).forEach(r => r.method_id && ids.add(String(r.method_id).replace(/^diag-/, ""))));
  (chart.pairs || []).forEach(p => { if (p.a) ids.add(p.a); if (p.b) ids.add(p.b); });
  (chart.marks || []).forEach(m => m.method_id && ids.add(m.method_id));
  if (chart.reference && chart.reference.method_id) ids.add(chart.reference.method_id);
  if (chart.second_reference && chart.second_reference.method_id) ids.add(chart.second_reference.method_id);
  const files = diag ? ["classification", "chips", "fair_chips", "detection"] : (test ? [test.data_file] : []);
  const pools = [], budgets = chart.budgets || BUDGETS, splits = chart.splits || [1, 2, 3]; let noSSL = false, repMin = Infinity, repMax = 0;
  ids.forEach(id => {
    let m = null; for (const f of files) { const d = DATA[f]; if (d && d.ok && d.byId[id]) { m = d.byId[id]; break; } }
    if (!m) return;
    const p = m.ssl || "none"; if (p === "none") noSSL = true; else if (!pools.includes(p)) pools.push(p);
    if (!diag) { let n = 0; budgets.forEach(b => splits.forEach(sp => { if (cellOk(m.cells && m.cells[`${b}/${sp}`])) n++; })); const per = Math.round(n / budgets.length); if (per > 0) { repMin = Math.min(repMin, per); repMax = Math.max(repMax, per); } }
  });
  const ssl = pools.length ? pools.map(p => POOL_NAMES[p] || p).join(" and ") + (noSSL ? ", plus no SSL (the ImageNet start) as the reference" : "") : (noSSL ? "none: the ImageNet start only" : "see the chart title");
  const parts = [["self-supervised training on", ssl]];
  if (!diag && test) { const tk = TEST_KEY[test.id] || [test.dataset, test.dataset]; parts.push(["fine-tuned on", tk[0]], ["tested on", tk[1]], ["repetitions", repMax ? (repMin === repMax ? `${repMax} per bar` : `${repMin} to ${repMax} per bar (see the dots)`) : "–"]); }
  else parts.push(["shown as", "a diagnostic measurement, not a test score"]);
  return keyLine(parts);
}
function chartHeader(chart, test) {
  const diag = chart.kind === "diagnostic" || chart.test === "diagnostic";
  let title = chart.title || "";
  // a diagnostic that shows real scores (the four rulers) keeps its own title and explains its own scale through title_as_is / scale_note
  if (diag && !chart.title_as_is && !/^a diagnostic, not a score/i.test(title)) title = "A diagnostic, not a score: " + title;
  const scale = diag ? `<p class="scale">${esc(chart.scale_note || "Measured values that explain but do not score; compare them only between variants of one recipe.")}</p>`
    : test ? `<p class="scale" title="${esc(test.never_mix_note || "")}"><span class="tdot" style="background:${esc(test.colour || "var(--fg3)")}"></span>${esc(test.label)}${chart.metric_label && chart.metric_label !== test.metric ? ` · ${esc(chart.metric_label)}` : ""}</p>` : "";
  return `<h3>${esc(title)}</h3>${scale}`;
}
function renderChart(host, chart) {
  const test = TESTS[chart.test] || null, diag = chart.kind === "diagnostic" || chart.test === "diagnostic", id = uid();
  host.classList.add("schart"); if (diag) host.classList.add("diag");
  const st = {dots: !!chart.show_split_dots, view: chart.kind === "pairs" ? "pairs" : "bars", table: false, seen: REDUCED || chart.animate === "none", width: 0};
  const hasPairs = !diag && chart.kind !== "curve" && Array.isArray(chart.pairs) && chart.pairs.length > 0, hasBars = !diag && Array.isArray(chart.rows) && chart.rows.length > 0;
  const tools = [];
  if (hasBars && chart.kind !== "curve") tools.push(`<button type="button" data-t="dots" aria-pressed="${st.dots}">show repetitions</button>`);
  if (hasPairs && hasBars) tools.push(`<button type="button" data-t="view" aria-pressed="${st.view === "pairs"}">show differences</button>`);
  tools.push(`<button type="button" data-t="table" aria-pressed="false">show as table</button>`);
  host.innerHTML = `${chartHeader(chart, test)}<div class="tools">${tools.join("")}</div><div class="sv ${st.dots ? "" : "nodots"} ${chart.animate === "none" ? "" : `anim anim-${esc(chart.animate || "grow")}`}"></div><div class="extra"></div>${chart.note ? `<p class="note">${chart.note}</p>` : ""}${chartKey(chart, test)}`;
  const provenance = chart.source ? `<div class="source">In our files these values live in: <code>${esc(chart.source)}</code></div>` : "";
  const sv = host.querySelector(".sv"), extra = host.querySelector(".extra");
  if (!diag && !test) { sv.innerHTML = `<p class="err">This chart names a test ("${esc(chart.test)}") that the page does not know.</p>`; return; }
  if (!diag && test && (!DATA[test.data_file] || !DATA[test.data_file].ok)) { sv.innerHTML = `<p class="err">The data file /data/${esc(test.data_file)}.json could not be read${DATA[test.data_file] ? ` (${esc(DATA[test.data_file].error)})` : ""}. Start the site with tracker/serve.py.</p>`; return; }
  function draw() {
    const W = Math.max(320, Math.round(sv.clientWidth || host.clientWidth || 720) - 2); st.width = W;
    let out;
    if (diag) out = diagSVG(chart, W);
    else if (chart.kind === "curve") out = curveSVG(chart, test, W);
    else if (st.view === "pairs") { const pairs = resolvePairs(chart, test); out = {svg: pairsSVG(chart, test, pairs, W), legend: `<div class="clegend"><span><i style="background:var(--good)"></i>positive difference</span><span><i style="background:var(--bad)"></i>negative difference</span><span><i class="dotm"></i>one dot per repetition, bar = their mean</span></div>`, table: pairsTable(chart, test, pairs)}; }
    else { const b = barsSVG(chart, test, st, W, id); out = {svg: b.svg, legend: barsLegend(b.rows, b.ref, b.ref2), table: barsTable(chart, test, b.rows, b.multiPool) + (hasPairs ? pairsTable(chart, test, resolvePairs(chart, test)) : "")}; }
    sv.innerHTML = out.svg; sv.classList.toggle("in", st.seen); bindTips(sv);
    extra.innerHTML = (out.legend || "") + (st.table ? (out.table || "") + provenance : "");
  }
  host.querySelectorAll(".tools button").forEach(btn => btn.addEventListener("click", () => {
    const t = btn.dataset.t;
    if (t === "dots") { st.dots = !st.dots; sv.classList.toggle("nodots", !st.dots); btn.setAttribute("aria-pressed", String(st.dots)); return; }
    if (t === "view") { st.view = st.view === "pairs" ? "bars" : "pairs"; btn.setAttribute("aria-pressed", String(st.view === "pairs")); st.seen = true; draw(); return; }
    if (t === "table") { st.table = !st.table; btn.setAttribute("aria-pressed", String(st.table)); draw(); }
  }));
  draw();
  sv._onIn = () => { st.seen = true; sv.classList.add("in"); };
  observe(sv);
  host._redraw = () => { const W = Math.round(sv.clientWidth || host.clientWidth || 720) - 2; if (Math.abs(W - st.width) > 24) draw(); };
  REDRAW.push(host);
}

// ---------------------------------------------------------------- figures
function cropVars(c) { return c ? `--l:${(-c.x / c.w * 100).toFixed(3)}%;--t:${(-c.y / c.h * 100).toFixed(3)}%;--w:${(100 / c.w).toFixed(3)}%;--h:${(100 / c.h).toFixed(3)}%;` : ""; }
function zoomTransform(f) { const S = 1 / Math.max(f.w, f.h, 0.05); return `scale(${S.toFixed(3)}) translate(${(-(f.x + f.w / 2 - 0.5 / S) * 100).toFixed(2)}%, ${(-(f.y + f.h / 2 - 0.5 / S) * 100).toFixed(2)}%)`; }
function figureHTML(b) {
  const wh = ["full", "medium", "small", "thumb"].includes(b.width_hint) ? b.width_hint : "full", inline = b.inline_preview !== false, scroll = !!b.max_height_px;
  const plain = !scroll && !b.crop && !(b.reveal === "zoom-out" && b.focus) && b.reveal !== "pan";
  const frameCls = `frame${scroll ? " scroll" : ""}${b.crop ? " crop" : ""}${plain ? " plain" : ""}${b.reveal === "zoom-out" && b.focus ? " zoom" : b.reveal === "pan" ? " pan" : ""}`;
  const style = `${scroll ? `max-height:${+b.max_height_px}px;` : ""}${b.reveal === "zoom-out" && b.focus ? `--zoom:${zoomTransform(b.focus)};` : ""}`;
  const img = `<img src="${esc(b.src)}" alt="${esc(b.alt || "")}" loading="lazy" data-fig style="${cropVars(b.crop)}">`;
  const mb = b.bytes ? ` (${(b.bytes / 1048576).toFixed(1)} MB)` : "";
  const open = (b.click_to_open || !inline) ? `<div class="open"><button type="button" class="lb-launch" data-lightbox="${esc(b.src)}">view the full picture${mb}</button> <a href="${esc(b.src)}" target="_blank" rel="noopener">open the file in a new tab ↗</a></div>` : "";
  const dk = b.datasets ? keyLine([["key", b.datasets]]) : "";
  // the key translates the labels printed on the picture (internal names); it stays one click away instead of in the caption area
  const key = b.key ? `<div class="dkey figkey" role="note"><span><b>key</b>${esc(b.key)}</span></div>` : "";
  const fig = `<figure class="fig ${wh}">${dk}${inline ? `<div class="${frameCls}" style="${style}" data-pan="${b.reveal === "pan" ? 1 : 0}" title="click to view the full picture">${img}</div>` : ""}${open}<figcaption>${b.caption || ""}</figcaption>${key}</figure>`;
  return b.collapsed ? `<details class="coll blk rv"><summary>${esc(b.collapse_title || "show the figure")}</summary>${fig}</details>` : `<div class="blk rv">${fig}</div>`;
}
function fitFigure(img) {   // once the picture is known: aspect ratio of the frame from the natural size and the crop; pan distance
  const frame = img.closest(".frame"); if (!frame || !img.naturalWidth) return;
  const cw = img.style.getPropertyValue("--w"), ch = img.style.getPropertyValue("--h"), w = cw ? 100 / parseFloat(cw) : 1, h = ch ? 100 / parseFloat(ch) : 1;
  if (frame.classList.contains("scroll")) {   // a scrolling frame honours the crop too: a wrapper the size of the kept region hides the rest, so the frame scrolls through the kept part only
    const cl = img.style.getPropertyValue("--l"), ct = img.style.getPropertyValue("--t"), x = cl ? -parseFloat(cl) / 100 * w : 0, y = ct ? -parseFloat(ct) / 100 * h : 0;
    if (w === 1 && h === 1) return;
    let wrap = img.parentElement;
    if (!wrap.classList.contains("crop-wrap")) { wrap = document.createElement("div"); wrap.className = "crop-wrap"; img.replaceWith(wrap); wrap.appendChild(img); }
    wrap.style.cssText = `overflow:hidden;position:relative;width:100%;aspect-ratio:${(img.naturalWidth * w).toFixed(2)} / ${(img.naturalHeight * h).toFixed(2)}`;
    const ar = img.naturalHeight / img.naturalWidth;   // margins in % of the wrapper width, so the result stays right when the frame resizes
    img.style.cssText += `;display:block;width:${(100 / w).toFixed(3)}%;height:auto;margin-left:-${(x / w * 100).toFixed(3)}%;margin-top:-${(y / w * ar * 100).toFixed(3)}%`;
    return;
  }
  const ar = (img.naturalWidth * w) / (img.naturalHeight * h);
  if (frame.dataset.pan === "1") { const far = Math.max(0.9, ar * 0.62); if (far < ar) { frame.style.setProperty("--ar", far); img.style.width = "auto"; img.style.height = "100%"; frame.style.setProperty("--pan", `${(-(1 - far / ar) * 100).toFixed(2)}%`); frame.style.setProperty("--pan-end", `translateX(${(-(1 - far / ar) * 100).toFixed(2)}%)`); return; } }
  frame.style.setProperty("--ar", ar);
}

// ---------------------------------------------------------------- animations
function windowsHTML(p) {
  const known = KNOWN[p.scene_src] || {}, rightSrc = p.second_scene_src || p.scene_src, knownR = KNOWN[rightSrc] || {};
  // the content names the crops left_crop / right_crop (chapter 11), scene_crop (chapters 16 and 20) and second_scene_crop (chapter 20)
  const leftCrop = p.left_crop || p.scene_crop || known.left || (known.panels ? known.panels[0] : null);
  const rightCrop = p.right_crop || p.second_scene_crop || p.second_crop || (p.second_scene_src ? (knownR.panels ? knownR.panels[0] : knownR.left) : (known.right || leftCrop)) || null;
  const pane = (src, crop, cap, side, capHTML) => `<div class="aw-pane"><div class="aw-view" data-side="${side}"><img src="${esc(src)}" alt="${esc(cap || "radar scene")}" style="${cropVars(crop)}" crossorigin="anonymous"><svg viewBox="0 0 100 100" preserveAspectRatio="none" aria-hidden="true"></svg></div><div class="aw-cap">${capHTML || esc(cap || "")}</div></div>`;
  if (p.mode === "two-finders") {
    // the picture already carries both finders' boxes, so nothing is drawn over it; beside it, what the network scored with each finder's windows
    const cols = Object.values(p.finder_colours || {}), caps = [p.caption_left, p.caption_right].filter(Boolean);
    const legend = caps.map((c, i) => `<span class="aw-leg">${cols[i] ? `<i style="border-color:${esc(cols[i])}"></i>` : ""}${esc(c)}</span>`).join("");
    const alt = `a radar scene with the boxes of two finders drawn on it${caps.length ? ": " + caps.join("; ") : ""}`;
    return `<div class="aw"><div class="aw-panes">${pane(p.scene_src, leftCrop, alt, "left", legend || esc(alt))}<div class="aw-pane aw-barpane"><div class="aw-bars">${finderBarsSVG(p.bars || [])}</div><div class="aw-cap">${esc(p.bars_caption || "what the small network scored after practising with each finder's windows (hover a bar for the three repetitions)")}</div></div></div><div class="aw-counter" aria-live="polite"></div></div>`;
  }
  const capL = p.caption_left || (p.mode === "random-only" ? "random windows" : "plain view matching: windows at random"), capR = p.caption_right || (p.mode === "random-vs-regions" ? "object-window training: windows on the bright blobs" : "random windows, second archive");
  return `<div class="aw"><div class="aw-panes">${pane(p.scene_src, leftCrop, capL, "left")}${pane(rightSrc, rightCrop, capR, "right")}</div><div class="aw-counter" aria-live="polite"></div><div class="tools"><button type="button" class="replay">play again</button></div></div>`;
}
// the accuracy bars beside the two-finders picture: one bar per entry of params.bars ({label, method_id, test, budget}), read from the data files
function finderBarsSVG(bars) {
  const rows = bars.map(b => { const test = TESTS[b.test] || null, m = test ? methodOf(test, b.method_id) : null, st = m ? rowStats(test, m, b.budget || "1pct", [1, 2, 3]) : null; return {...b, test, m, st, family: m ? m.family || "base" : null}; });
  if (!rows.length) return "";
  const W = 360, labelW = 150, right = 44, rowH = 46, top = 24, H = top + rows.length * rowH + 30, fs = 11.5, maxChars = Math.floor((labelW - 10) / (fs * 0.55));
  const vmax = Math.max(1, ...rows.map(r => r.st && r.st.n ? Math.max(r.st.mean, ...present(r.st.dots)) : 0)), step = niceStep(vmax), xmax = Math.ceil((vmax * 1.04) / step) * step, sx = v => labelW + (v / xmax) * (W - labelW - right);
  const t0 = rows.find(r => r.test), metric = t0 ? `${t0.test.short}, ${BUD_LABEL[t0.budget || "1pct"] || ""}: ${t0.test.metric}` : "";
  let s = `<svg viewBox="0 0 ${W} ${H}" role="img" aria-label="${esc(metric || "accuracy bars")}">`;
  for (let t = 0; t <= xmax + 1e-9; t += step) s += `<line x1="${sx(t)}" x2="${sx(t)}" y1="${top - 6}" y2="${H - 26}" stroke="var(--grid)"/><text x="${sx(t)}" y="${H - 13}" font-size="10" text-anchor="middle" fill="var(--fg3)">${+t.toFixed(4)}</text>`;
  s += `<text x="${W - right}" y="${H - 2}" font-size="10" text-anchor="end" fill="var(--fg3)">${esc(metric)}</text>`;
  rows.forEach((r, i) => {
    const y = top + i * rowH, cy = y + rowH / 2, lines = wrapText(r.label || r.method_id, maxChars).slice(0, 3);
    s += svgLines(lines, labelW - 10, cy - ((lines.length - 1) * (fs + 2)) / 2 + 4, fs, "end", "var(--fg)");
    if (!r.st || !r.st.n) { s += `<text x="${sx(0) + 6}" y="${cy + 4}" font-size="11" font-style="italic" fill="var(--fg3)">${r.m ? "not run" : "not collected"}</text>`; return; }
    const dots = present(r.st.dots);
    s += `<g class="sb" data-tip="${esc(r.label)}: ${fmt1(r.st.mean)} (repetitions ${r.st.dots.map(fmt1).join(" / ")})" style="--i:${i}">${barShape(sx(0), cy - 9, sx(r.st.mean) - sx(0), 18, rowFill(r), "none", "sb-bar")}`;
    dots.forEach(v => s += `<circle class="sb-dot" cx="${sx(v)}" cy="${cy}" r="3.2" fill="var(--fg)" stroke="var(--surface)" stroke-width="1.5"/>`);
    s += `<text class="mono" x="${Math.max(sx(r.st.mean), ...dots.map(sx)) + 7}" y="${cy + 4}" font-size="11.5" fill="var(--fg)">${fmt1(r.st.mean)}</text><rect x="${labelW}" y="${y}" width="${W - labelW}" height="${rowH}" fill="transparent"/></g>`;
  });
  return s + `</svg>`;
}
function startWindows(host, p) {
  const rnd = mulberry(p.seed || 7), nW = p.n_wide == null ? 2 : p.n_wide, nS = p.n_small == null ? 4 : p.n_small, views = host.querySelectorAll(".aw-view"), counter = host.querySelector(".aw-counter");
  const randomWins = cls => { const out = []; for (let i = 0; i < nW; i++) { const side = 33 + rnd() * 25; out.push({x: rnd() * (100 - side), y: rnd() * (100 - side), s: side, cls: "wide " + cls}); } for (let i = 0; i < nS; i++) { const side = 14 + rnd() * 11; out.push({x: rnd() * (100 - side), y: rnd() * (100 - side), s: side, cls: "small " + cls}); } return out; };
  const greenTargets = img => {   // the drawn boxes of the right panel: cells of a coarse grid where the pixels are the figure's green
    try { const c = document.createElement("canvas"), N = 512; c.width = N; c.height = N; const ctx = c.getContext("2d"); const cw = img.style.getPropertyValue("--w"), chh = img.style.getPropertyValue("--h"), cl = img.style.getPropertyValue("--l"), ct = img.style.getPropertyValue("--t"); const w = cw ? 1 / (parseFloat(cw) / 100) : 1, h = chh ? 1 / (parseFloat(chh) / 100) : 1, x = cl ? -parseFloat(cl) / 100 * w : 0, y = ct ? -parseFloat(ct) / 100 * h : 0; ctx.drawImage(img, x * img.naturalWidth, y * img.naturalHeight, w * img.naturalWidth, h * img.naturalHeight, 0, 0, N, N); const d = ctx.getImageData(0, 0, N, N).data, pts = []; for (let j = 0; j < N; j++) for (let i = 0; i < N; i++) { const k = (j * N + i) * 4; if (d[k + 1] > 120 && d[k + 1] > d[k] + 50 && d[k + 1] > d[k + 2] + 50) pts.push({x: (i + 0.5) / N * 100, y: (j + 0.5) / N * 100}); } const picked = []; pts.forEach(q => { if (picked.every(o => Math.hypot(o.x - q.x, o.y - q.y) > 9)) picked.push(q); }); return picked; } catch (e) { return []; }
  };
  const brightShare = (img, win) => {   // share of the window's pixels well above the scene's median brightness
    try { const c = document.createElement("canvas"), N = 256; c.width = N; c.height = N; const ctx = c.getContext("2d"); const cw = img.style.getPropertyValue("--w"), chh = img.style.getPropertyValue("--h"), cl = img.style.getPropertyValue("--l"), ct = img.style.getPropertyValue("--t"); const w = cw ? 1 / (parseFloat(cw) / 100) : 1, h = chh ? 1 / (parseFloat(chh) / 100) : 1, x = cl ? -parseFloat(cl) / 100 * w : 0, y = ct ? -parseFloat(ct) / 100 * h : 0; ctx.drawImage(img, x * img.naturalWidth, y * img.naturalHeight, w * img.naturalWidth, h * img.naturalHeight, 0, 0, N, N); const d = ctx.getImageData(0, 0, N, N).data, all = []; for (let k = 0; k < d.length; k += 4) all.push(d[k]); const med = all.slice().sort((a, b) => a - b)[all.length >> 1], thr = med + 45; let n = 0, hit = 0; for (let j = Math.floor(win.y / 100 * N); j < Math.ceil((win.y + win.s) / 100 * N); j++) for (let i = Math.floor(win.x / 100 * N); i < Math.ceil((win.x + win.s) / 100 * N); i++) { const v = d[(j * N + i) * 4]; if (v == null) continue; n++; if (v > thr) hit++; } return n ? hit / n : 0; } catch (e) { return null; }
  };
  const draw = (view, wins) => { const svg = view.querySelector("svg"); svg.innerHTML = wins.map((w, i) => `<rect class="win ${w.cls}" x="${w.x.toFixed(2)}" y="${w.y.toFixed(2)}" width="${w.s.toFixed(2)}" height="${w.s.toFixed(2)}" vector-effect="non-scaling-stroke" stroke-dasharray="6 4" style="--i:${i}"/>`).join(""); };
  const counterText = () => {   // measured shares typed by the content, in plain words; null = count in the drawing
    const lab = esc(p.counter_label || "windows holding bright structure"), pct = v => isNum(v) ? `<b>${fmt1(v)} %</b>` : `<b>${esc(String(v))}</b>`;
    if (p.finder_values) return `${lab}: ${Object.entries(p.finder_values).map(([k, v]) => `${esc(k)} ${pct(v)}`).join(" · ")}`;
    if (p.counter_values_by_scene) return `${lab}: ${Object.entries(p.counter_values_by_scene).map(([scene, vals]) => `<span class="aw-scene"><b>${esc(scene)}</b>: ${Object.entries(vals || {}).map(([k, v]) => `${esc(SCENE_KEY_PLAIN[k] || k.replace(/_/g, " "))} ${pct(v)}`).join(" · ")}</span>`).join(" ")}`;
    if (p.counter_values) return `${lab}: ${Object.entries(p.counter_values).map(([k, v]) => `${esc(KEY_PLAIN[k] || k)} ${pct(v)}`).join(" · ")}`;
    return null;
  };
  if (p.mode === "two-finders") {   // nothing random to draw: show the picture, grow the two bars, print the finder statistics
    views.forEach(v => v.classList.add("in"));
    const bars = host.querySelector(".aw-bars"); if (bars) { bars.classList.remove("in"); bars.classList.add("anim"); void bars.offsetWidth; requestAnimationFrame(() => bars.classList.add("in")); bindTips(bars); }
    counter.innerHTML = counterText() || ""; return;
  }
  const left = randomWins(""), right = [];
  const imgR = views[1].querySelector("img");
  if (p.mode === "random-vs-regions") { const t = greenTargets(imgR); const want = nW + nS; for (let i = 0; i < want; i++) { const side = i < nW ? 24 + rnd() * 10 : 11 + rnd() * 8; const c = t.length ? t[Math.floor(rnd() * t.length)] : {x: 20 + rnd() * 60, y: 20 + rnd() * 60}; right.push({x: Math.max(0, Math.min(100 - side, c.x - side / 2)), y: Math.max(0, Math.min(100 - side, c.y - side / 2)), s: side, cls: "placed"}); } }
  else right.push(...randomWins(""));
  draw(views[0], left); draw(views[1], right);
  views.forEach(v => { v.classList.remove("in"); void v.offsetWidth; v.classList.add("in"); });
  let text = counterText();
  if (text == null) {   // measured in the drawing: is each window centered on something bright? (the middle third of the window holds bright pixels)
    const centred = (img, wins) => { const sh = wins.map(w => brightShare(img, {x: w.x + w.s / 3, y: w.y + w.s / 3, s: w.s / 3})); return sh.some(x => x == null) ? null : sh.filter(x => x > 0.03).length; };
    const a = centred(views[0].querySelector("img"), left), b = centred(imgR, right);
    text = a == null || b == null ? "" : `In this drawing, windows centered on something bright: random windows (left) <b>${a} of ${left.length}</b> · ${p.mode === "random-vs-regions" ? "windows on the bright blobs" : "windows"} (right) <b>${b} of ${right.length}</b>.`;
  }
  counter.innerHTML = text;
}
function pipelineHTML(p) {
  const fill = p.fill || {}, reps = Math.max(1, +p.repeat || 1);
  return `<div class="pl" style="--reps:${reps}">${(p.lanes || []).map(l => `<div class="pl-lane${l.faded || l.grey ? " ghost" : ""}"><div class="pl-lab">${esc(l.label)}</div><div class="pl-row">${(l.boxes || []).map((b, i) => `${i ? `<span class="pl-arr" aria-hidden="true">→</span>` : ""}<div class="pl-box${l.faded || l.grey ? " ghost" : ""}">${esc(b)}${fill[b] ? `<div class="fill">${esc(fill[b])}</div>` : ""}</div>`).join("")}</div><div class="pl-track" aria-hidden="true"><div class="pl-token"></div></div></div>`).join("")}<div class="pl-conv">${p.converge_label ? `<span>then</span><b>${esc(p.converge_label)}</b>` : ""}<span class="pl-count">repetition 1 of ${reps}</span></div></div>`;
}
function startPipeline(host, p) {
  const reps = Math.max(1, +p.repeat || 1), count = host.querySelector(".pl-count"), tok = host.querySelector(".pl-token"); let k = 1;
  if (!tok || !count) return;
  tok.addEventListener("animationiteration", () => { k = Math.min(reps, k + 1); count.textContent = `repetition ${k} of ${reps}`; });
  tok.addEventListener("animationend", () => { count.textContent = reps === 1 ? "one repetition done" : `all ${WORDS[reps] || reps} repetitions done, then averaged`; });
  if (REDUCED) count.textContent = reps === 1 ? "one repetition" : `${WORDS[reps] || reps} repetitions, then averaged`;
}
function budgetHTML(p) {
  const counts = p.counts || [], labels = p.budget_labels || counts.map(() => ""), total = +p.total || counts.reduce((a, b) => a + b, 0) || 1;
  const cells = counts.map(n => Math.max(1, Math.round(100 * n / total))), shade = ["var(--accent)", "color-mix(in srgb, var(--accent) 65%, var(--surface))", "color-mix(in srgb, var(--accent) 35%, var(--surface))"];
  const cls = i => { for (let k = 0; k < cells.length; k++) if (i < cells[k]) return `s${k + 1}`; return ""; };
  return `<div class="bud"><div class="bud-grid" aria-hidden="true">${Array.from({length: 100}, (_, i) => `<i class="${cls(i)}"></i>`).join("")}</div><div class="bud-lines">${counts.map((n, k) => `<div class="bl"><i style="background:${shade[k] || shade[2]}"></i><b>${num(n)}</b><span>${esc(labels[k] || "")} of the labels${p.nested ? (k ? ", which includes the smaller budget" : "") : ""}</span></div>`).join("")}</div><div class="bud-total">out of ${num(total)} ${esc(p.total_label || "")}; each small square is one hundredth of that pile</div></div>`;
}
function bgVars(c) { return c ? `--bs:${(100 / c.w).toFixed(3)}% ${(100 / c.h).toFixed(3)}%;--bp:${c.w < 1 ? (c.x / (1 - c.w) * 100).toFixed(3) : 0}% ${c.h < 1 ? (c.y / (1 - c.h) * 100).toFixed(3) : 0}%;` : ""; }
function sliderHTML(p) {
  const one = (q, i) => { const bc = q.before_crop || q.crop, ac = q.after_crop || q.crop; return `<div class="sl-wrap"><div class="sl" data-ar-src="${esc(q.before_src)}" data-crop-w="${bc ? bc.w : 1}" data-crop-h="${bc ? bc.h : 1}"><div class="sl-img sl-before" role="img" aria-label="${esc(q.before_label || "before")}" style="background-image:url('${esc(q.before_src)}');${bgVars(bc)}"></div><div class="sl-img sl-after" role="img" aria-label="${esc(q.after_label || "after")}" style="background-image:url('${esc(q.after_src)}');${bgVars(ac)}"></div><div class="sl-bar"></div><span class="sl-tag l">${esc(q.before_label || "before")}</span><span class="sl-tag r">${esc(q.after_label || "after")}</span></div><input type="range" class="sl-range" min="0" max="100" value="50" aria-label="slide to compare ${esc(q.before_label || "before")} with ${esc(q.after_label || "after")}"></div>`; };
  return `<div class="slides">${one(p, 0)}${p.second ? one(p.second, 1) : ""}</div>`;
}
function prepSlider(host) {   // at render time: the box takes the picture's shape (capped to the viewport height) and the range drives the cut
  host.querySelectorAll(".sl-wrap").forEach(w => {
    const sl = w.querySelector(".sl"), range = w.querySelector(".sl-range"), set = v => sl.style.setProperty("--cut", `${v}%`);
    const im = new Image(); im.onload = () => { const ar = (im.naturalWidth * (+sl.dataset.cropW || 1)) / (im.naturalHeight * (+sl.dataset.cropH || 1)); sl.style.setProperty("--ar", ar); sl.style.maxWidth = `calc(72vh * ${ar.toFixed(4)})`; }; im.src = sl.dataset.arSrc;
    range.addEventListener("input", () => set(range.value)); set(50);
  });
}
function startSlider(host) {   // once in view: one slow sweep, then back to the middle (none with reduced motion)
  if (REDUCED) return;
  host.querySelectorAll(".sl-wrap").forEach(w => {
    const sl = w.querySelector(".sl"), range = w.querySelector(".sl-range"), set = v => sl.style.setProperty("--cut", `${v}%`), t0 = performance.now();
    const tick = now => { const t = Math.min(1, (now - t0) / 2600), v = 50 + 48 * Math.sin(t * 2 * Math.PI) * (1 - 0.5 * t); range.value = Math.round(v); set(v); if (t < 1) requestAnimationFrame(tick); else { range.value = 50; set(50); } };
    requestAnimationFrame(tick);
  });
}
function renderAnimation(host, b) {
  const p = b.params || {}; host.classList.add("anim");
  const cap = b.caption ? `<p class="acap">${b.caption}</p>` : "";
  if (b.kind === "windows") {
    host.innerHTML = windowsHTML(p) + cap; const run = () => startWindows(host, p); const imgs = [...host.querySelectorAll("img")];
    let started = false, pending = imgs.filter(i => !i.complete).length;
    const run1 = () => { if (!started) { started = true; run(); } };   // the first start happens once, even if two load events race
    const ready = () => { if (--pending <= 0) run1(); };
    host._onIn = () => { if (pending <= 0) run1(); else imgs.forEach(i => { if (!i.complete) { i.addEventListener("load", ready, {once: true}); i.addEventListener("error", ready, {once: true}); } }); };   // a picture that fails to load still lets the animation start
    const rp = host.querySelector(".replay"); if (rp) rp.addEventListener("click", run);
  }
  else if (b.kind === "pipeline") { host.innerHTML = pipelineHTML(p) + cap; const pl = host.querySelector(".pl"); host._onIn = () => { pl.classList.add("in"); }; startPipeline(host, p); }
  else if (b.kind === "budget") { host.innerHTML = budgetHTML(p) + cap; const bud = host.querySelector(".bud"); host._onIn = () => bud.classList.add("in"); }
  else if (b.kind === "slider") { host.innerHTML = sliderHTML(p) + cap; prepSlider(host); host._onIn = () => startSlider(host); }
  else host.innerHTML = `<p class="sub">unknown animation kind "${esc(b.kind)}"</p>` + cap;
  observe(host);
}

// ---------------------------------------------------------------- the experiment map
function renderMap(host, b, legendElsewhere) {
  const id = uid(), recol = !!b.recoloured, pools = b.pools || [], techs = b.techniques || [], tests = b.tests || [], routes = b.routes || [];
  const chapOf = n => CH_BY_NUM[n];
  const routeLabel = r => { const ns = r.chapter_numbers || []; return ns.length <= 4 ? `ch. ${ns.join(", ")}` : `ch. ${ns[0]} … ${ns[ns.length - 1]} (${ns.length})`; };
  host.classList.add("smap");
  host.innerHTML = `<div class="map-wrap"><div class="map-cols">
      <div class="map-col"><div class="map-h">the unlabelled piles</div>${pools.map(p => `<div class="map-box pool" id="${id}-${esc(p.id)}">${p.thumb ? `<img src="${esc(p.thumb)}" alt="">` : ""}<span>${esc(p.label)}</span></div>`).join("")}</div>
      <div class="map-col"><div class="map-h">what we did to the network</div><div class="map-sub">names you have not met yet are introduced in the chapter on the chip; hover a chip to light up its routes</div>${techs.map((t, ti) => { const nums = (t.chapter_ids || []).map(c => CH_BY_ID[c] ? CH_BY_ID[c].number : c); return `<button type="button" class="map-chip" data-ti="${ti}" data-jump="${esc((t.chapter_ids || [])[0] || "")}" title="${nums.length ? "go to chapter " + esc(nums.join(", ")) : ""}">${esc(t.label)}${nums.length ? ` <span class="sub">ch. ${esc(nums.join(", "))}</span>` : ""}</button>`; }).join("")}</div>
      <div class="map-col"><div class="map-h">the four tests, four rulers</div>${tests.map(t => { const T = TESTS[t.test_id] || {}; return `<div class="map-box test" id="${id}-${esc(t.id)}" style="--tc:${esc(T.colour || "var(--fg3)")}" title="${esc(T.never_mix_note || "")}"><span>${esc(t.label)}</span></div>`; }).join("")}</div>
    </div><svg class="map-svg" aria-hidden="true"></svg></div>
    <details class="map-list"><summary>the routes, as a list (click a chapter number to jump)</summary><ul>${routes.map(r => { const from = pools.find(p => p.id === r.from), to = tests.find(t => t.id === r.to); return `<li>${esc(from ? from.label : r.from)} → ${esc(to ? to.label : r.to)}: ${(r.chapter_numbers || []).map(n => `<button type="button" data-jump="${esc(chapOf(n) ? chapOf(n).id : "")}" title="${esc(chapOf(n) ? chapOf(n).title : "")}">${n}</button>`).join(" ")}${r.label ? ` <span class="sub">(${esc(r.label)})</span>` : ""}</li>`; }).join("")}</ul></details>
    ${recol ? `<div class="scorecard"><span class="lbl">every result chapter, in page order (click to jump):</span>${CHAPTERS.filter(c => c.colour).map(c => `<button type="button" class="dotbtn" data-jump="${esc(c.id)}" title="chapter ${c.number}: ${esc(c.title)} (${esc(colourLabel(c.colour))})" aria-label="chapter ${c.number}: ${esc(c.title)} (${esc(colourLabel(c.colour))})">${dotHTML(c.colour)}</button>`).join("")}</div>` : ""}
    <div class="map-side">${b.rules && b.rules.length ? `<div class="map-rules"><b>The rules every chart keeps</b><ul>${b.rules.map(r => `<li>${esc(r)}</li>`).join("")}</ul></div>` : ""}${b.diagnostics_note ? `<div class="map-diag"><b>${recol ? "How to read this map" : "Measurements that explain but do not score"}</b><p style="margin:6px 0 0">${esc(b.diagnostics_note)}</p></div>` : ""}</div>
    ${b.show_legend && STORY.legend && !legendElsewhere ? `<div class="callout" style="margin-top:14px">${legendBlockHTML()}</div>` : ""}`;
  const wrap = host.querySelector(".map-wrap"), svg = host.querySelector(".map-svg"), list = host.querySelector(".map-list");
  const bez = (p0, p1, p2, p3, t) => { const u = 1 - t; return {x: u * u * u * p0.x + 3 * u * u * t * p1.x + 3 * u * t * t * p2.x + t * t * t * p3.x, y: u * u * u * p0.y + 3 * u * u * t * p1.y + 3 * u * t * t * p2.y + t * t * t * p3.y}; };
  function drawRoutes() {
    const narrow = wrap.clientWidth < 700; list.open = narrow; if (narrow) { svg.innerHTML = ""; return; }
    const R = wrap.getBoundingClientRect(), box = el => { const r = el.getBoundingClientRect(); return {l: r.left - R.left, r: r.right - R.left, t: r.top - R.top, b: r.bottom - R.top, cy: (r.top + r.bottom) / 2 - R.top}; };
    svg.setAttribute("viewBox", `0 0 ${R.width} ${R.height}`);
    const outs = {}, ins = {}; routes.forEach(r => { (outs[r.from] = outs[r.from] || []).push(r); (ins[r.to] = ins[r.to] || []).push(r); });
    let s = "";
    routes.forEach((r, i) => {
      const a = host.querySelector(`#${id}-${CSS.escape(r.from)}`), z = host.querySelector(`#${id}-${CSS.escape(r.to)}`); if (!a || !z) return;
      const A = box(a), Z = box(z), oi = outs[r.from].indexOf(r), on = outs[r.from].length, ii = ins[r.to].indexOf(r), inn = ins[r.to].length;
      const p0 = {x: A.r, y: A.cy + (oi - (on - 1) / 2) * 12}, p3 = {x: Z.l, y: Z.cy + (ii - (inn - 1) / 2) * 12}, dx = (p3.x - p0.x) * 0.45, p1 = {x: p0.x + dx, y: p0.y}, p2 = {x: p3.x - dx, y: p3.y};
      const d = `M${p0.x},${p0.y} C${p1.x},${p1.y} ${p2.x},${p2.y} ${p3.x},${p3.y}`, mid = bez(p0, p1, p2, p3, 0.5), lab = routeLabel(r), lw = lab.length * 6.2 + 12;
      const nums = r.chapter_numbers || [], first = chapOf(nums[0]), faint = !!r.faint || /\bnull\b|no difference found/i.test(String(r.label || ""));   // a route that carried no result is drawn faint and dashed
      s += `<g class="route-g" data-i="${i}"><path class="route${faint ? " faint" : ""}" d="${d}" style="--d:${i}" data-jump="${esc(first ? first.id : "")}"><title>${esc(lab)}${r.label ? ": " + esc(r.label) : ""}</title></path>`;
      if (recol) nums.forEach((n, j) => { const c = chapOf(n), q = bez(p0, p1, p2, p3, (j + 1) / (nums.length + 1)); s += `<circle class="rdot" cx="${q.x}" cy="${q.y}" r="7" fill="${c && c.colour ? COL_VAR[c.colour] : "var(--fg3)"}"/><text class="rdot-n" x="${q.x}" y="${q.y + 3}" fill="${c && c.colour === "yellow" ? "#17181c" : "#fff"}">${n}</text>`; });
      else s += `<rect class="rlab-bg" x="${mid.x - lw / 2}" y="${mid.y - 9}" width="${lw}" height="18"/><text class="rlab" x="${mid.x}" y="${mid.y + 4}" text-anchor="middle">${esc(lab)}</text>`;
      s += `</g>`;
    });
    svg.innerHTML = s;
    svg.querySelectorAll("path.route").forEach((p, i) => {
      const r = routes[+p.closest(".route-g").dataset.i];   // the route comes from the path's own index, not from the loop position
      if (!REDUCED && !wrap.classList.contains("in")) { const L = p.getTotalLength(); p.style.strokeDasharray = p.classList.contains("faint") ? "3 4" : L; p.style.strokeDashoffset = p.classList.contains("faint") ? 0 : L; p.style.transitionDelay = `${i * 0.25}s`; }
      p.addEventListener("mouseenter", () => { p.classList.add("hot"); host.querySelectorAll(".map-box").forEach(x => x.classList.toggle("on", x.id === `${id}-${r.from}` || x.id === `${id}-${r.to}`)); });
      p.addEventListener("mouseleave", () => { p.classList.remove("hot"); host.querySelectorAll(".map-box").forEach(x => x.classList.remove("on")); });
    });
    if (wrap.classList.contains("in")) svg.querySelectorAll("path.route:not(.faint)").forEach(p => p.style.strokeDashoffset = 0);
  }
  // hovering a technique chip lights up every route its chapters travelled, and the piles and tests at their ends
  const highlight = (nums, on) => {
    svg.querySelectorAll(".route-g").forEach(g => { const r = routes[+g.dataset.i], hit = on && r && (r.chapter_numbers || []).some(n => nums.includes(n)); g.querySelector("path.route").classList.toggle("hot", !!hit); if (hit) { const a = host.querySelector(`#${id}-${CSS.escape(r.from)}`), z = host.querySelector(`#${id}-${CSS.escape(r.to)}`); if (a) a.classList.add("on"); if (z) z.classList.add("on"); } });
    if (!on) host.querySelectorAll(".map-box").forEach(x => x.classList.remove("on"));
  };
  host.querySelectorAll(".map-chip").forEach(chip => { const t = techs[+chip.dataset.ti], nums = ((t && t.chapter_ids) || []).map(c => CH_BY_ID[c] ? CH_BY_ID[c].number : null).filter(n => n != null); chip.addEventListener("mouseenter", () => highlight(nums, true)); chip.addEventListener("focus", () => highlight(nums, true)); chip.addEventListener("mouseleave", () => highlight(nums, false)); chip.addEventListener("blur", () => highlight(nums, false)); });
  wrap._onIn = () => { wrap.classList.add("in"); svg.querySelectorAll("path.route:not(.faint)").forEach(p => p.style.strokeDashoffset = 0); };
  requestAnimationFrame(drawRoutes); host.querySelectorAll("img").forEach(im => im.addEventListener("load", drawRoutes));
  observe(wrap);
  host._redraw = drawRoutes; REDRAW.push(host);
}
function legendBlockHTML() {
  const L = STORY.legend || {}, order = L.order || COLOURS, cols = L.colours || {};
  return `<div class="leg-block">${order.map(c => `<div class="k-row">${dotHTML(c)}<div><b>${esc((cols[c] || {}).label || c)}</b><span>${esc((cols[c] || {}).meaning || "")}</span></div></div>`).join("")}</div>${L.badge_note ? `<p class="sub" style="margin:10px 0 0;font-size:13px">${esc(L.badge_note)}</p>` : ""}`;
}

// ---------------------------------------------------------------- finding cards and the detail panel
function badgesHTML(f) { return f.badges && f.badges.length ? `<div class="badges">${f.badges.map(b => `<span class="badge" title="${esc(b.note || "")}">${dotHTML(b.colour)}${esc(b.claim)}${b.note ? ` <span class="sub">(${esc(b.note)})</span>` : ""}</span>`).join("")}</div>` : ""; }
function findingCardHTML(b) {
  const f = FINDINGS[b.finding_id];
  if (!f) return `<div class="blk rv"><div class="callout warning">The finding "${esc(b.finding_id)}" is not in the story data yet.</div></div>`;
  return `<article class="blk rv fcard c-${esc(f.colour)}" id="card-${esc(f.id)}"><div class="fc-head"><button type="button" class="dotbtn" data-open="${esc(f.id)}" aria-label="open the evidence for this finding">${dotHTML(f.colour)}</button><div><div class="fc-eyebrow">Finding · ${esc(colourLabel(f.colour))}${f.colour_note ? ` · ${esc(f.colour_note)}` : ""}</div><h3>${esc(f.plain_title)}</h3><p class="fc-why">${esc(f.one_line_why_colour)}</p>${badgesHTML(f)}</div></div><div class="fc-foot"><span class="fc-status">${esc(f.status || "")}${f.date ? ` · ${esc(f.date)}` : ""}</span><button type="button" class="primary" data-open="${esc(f.id)}">${esc(b.label || "Open the evidence")}</button></div></article>`;
}
// a typed result row that holds one repetition (its metric or label says so) is drawn hollow, so it never looks like a three-repetition mean
const oneRepRow = r => /repetition 1|one repetition/i.test(`${r.metric || ""} ${r.label || ""} ${r.row || ""}`);
function miniBars(rows, test) {
  const W = 620, labelW = 190, gap = 14, cols = 3, panelW = Math.floor((W - labelW - gap * 2) / cols), rowH = 24, top = 20, H = top + rows.length * rowH + 6, right = 40, pid = uid();
  const vmax = Math.max(1, ...rows.flatMap(r => (r.values || []).filter(isNum))), step = niceStep(vmax), xmax = Math.ceil((vmax * 1.04) / step) * step;
  let s = `<svg viewBox="0 0 ${W} ${H}" role="img" aria-label="result numbers"><defs>`;
  const fam = r => { const m = test && r.method_id ? methodOf(test, r.method_id) : null; return m ? {family: m.family || "base", control: !!m.control} : {family: null, control: false}; };
  rows.forEach((r, i) => { const f = fam(r); if (f.control) s += hatch(`mb-${pid}-${i}`, FAM[f.family] || "var(--fg3)"); });
  s += `</defs>`;
  rows.forEach((r, i) => s += svgLines(wrapText(r.row + (r.label ? " " + r.label : ""), 30).slice(0, 2), labelW - 10, top + i * rowH + 11 + (wrapText(r.row + (r.label ? " " + r.label : ""), 30).length > 1 ? 0 : 4), 10.5, "end", "var(--fg)"));
  BUDGETS.forEach((b, k) => {
    const px = labelW + k * (panelW + gap), sx = v => px + (v / xmax) * (panelW - right);
    s += `<text x="${px}" y="12" font-size="11" font-weight="600" fill="var(--fg)">${esc(BUD_LABEL[b])}</text><line x1="${sx(0)}" x2="${sx(0)}" y1="${top}" y2="${H - 4}" stroke="var(--line)"/>`;
    rows.forEach((r, i) => { const v = (r.values || [])[k]; const y = top + i * rowH + 5; if (!isNum(v)) { s += `<text x="${sx(0) + 4}" y="${y + 10}" font-size="10" fill="var(--fg3)">–</text>`; return; } const f = fam(r), colour = f.family ? (f.family === "base" ? "var(--base)" : FAM[f.family]) : "var(--fg3)", fill = f.control ? `url(#mb-${pid}-${i})` : oneRepRow(r) ? "none" : colour; s += barShape(sx(0), y, sx(v) - sx(0), 13, fill, f.control || oneRepRow(r) ? colour : "none") + `<text class="mono" x="${sx(v) + 5}" y="${y + 10.5}" font-size="10.5" fill="var(--fg)">${fmt1(v)}</text>`; });
  });
  return `<div class="mini">${s}</svg></div>`;
}
function miniDiff(rows) {
  const W = 620, labelW = 190, gap = 14, cols = 3, panelW = Math.floor((W - labelW - gap * 2) / cols), rowH = 24, top = 20, H = top + rows.length * rowH + 6;
  const amax = Math.max(1, ...rows.flatMap(r => (r.values || []).filter(isNum).map(Math.abs))), step = niceStep(amax), lim = Math.ceil((amax * 1.08) / step) * step;
  let s = `<svg viewBox="0 0 ${W} ${H}" role="img" aria-label="paired differences">`;
  rows.forEach((r, i) => s += svgLines(wrapText(r.row + (r.label ? " " + r.label : ""), 30).slice(0, 2), labelW - 10, top + i * rowH + 11 + (wrapText(r.row + (r.label ? " " + r.label : ""), 30).length > 1 ? 0 : 4), 10.5, "end", "var(--fg)"));
  BUDGETS.forEach((b, k) => {
    const px = labelW + k * (panelW + gap), sx = v => px + ((v + lim) / (2 * lim)) * (panelW - 10);
    s += `<text x="${px}" y="12" font-size="11" font-weight="600" fill="var(--fg)">${esc(BUD_LABEL[b])}</text><line x1="${sx(0)}" x2="${sx(0)}" y1="${top}" y2="${H - 4}" stroke="var(--ref)"/>`;
    rows.forEach((r, i) => { const v = (r.values || [])[k]; const cy = top + i * rowH + 12; if (!isNum(v)) { s += `<text x="${sx(0) + 4}" y="${cy + 4}" font-size="10" fill="var(--fg3)">–</text>`; return; } const col = v > 0 ? "var(--good)" : v < 0 ? "var(--bad)" : "var(--fg3)", hollow = oneRepRow(r); s += `<rect x="${Math.min(sx(0), sx(v))}" y="${cy - 5}" width="${Math.abs(sx(v) - sx(0))}" height="10" rx="2" fill="${col}" opacity="${hollow ? ".12" : ".3"}"/><circle cx="${sx(v)}" cy="${cy}" r="4" fill="${hollow ? "var(--surface)" : col}" stroke="${hollow ? col : "var(--surface)"}" stroke-width="1.5"/><text class="mono" x="${v >= 0 ? sx(v) + 7 : sx(v) - 7}" y="${cy + 4}" font-size="10.5" text-anchor="${v >= 0 ? "start" : "end"}" fill="${col}">${sgn(v)}</text>`; });
  });
  return `<div class="mini">${s}</svg></div>`;
}
function resultsHTML(f) {
  const groups = []; (f.results || []).forEach(r => { let g = groups.find(x => x.test === r.test); if (!g) groups.push(g = {test: r.test, rows: []}); g.rows.push(r); });
  if (!groups.length) return `<p class="sub">No result numbers typed for this finding; see the links below.</p>`;
  return groups.map(g => {
    const t = TESTS[g.test], diag = g.test === "diagnostic", isDiff = r => /difference/i.test(r.metric || ""), abs = g.rows.filter(r => !isDiff(r)), diff = g.rows.filter(isDiff);
    const repRows = diag && g.rows.every(r => /one value per repetition/i.test(r.metric || ""));
    const heads = repRows ? ["repetition 1", "repetition 2", "repetition 3"] : diag ? ["1st value", "2nd value", "3rd value (the unit column says what each is)"] : ["1 % labels", "3 % labels", "10 % labels"];
    return `<div class="rgroup"><p class="scale" title="${esc(t ? t.never_mix_note || "" : "")}">${t ? `<span class="tdot" style="background:${esc(t.colour)}"></span>` : ""}${esc(diag ? "A diagnostic, not a score" : t ? t.label : g.test)}</p>
      <div class="tw"><table><thead><tr><th>training recipe</th><th>compared with</th>${heads.map(h => `<th class="num">${h}</th>`).join("")}<th>unit</th></tr></thead><tbody>${g.rows.map(r => `<tr><td>${esc(r.row)}</td><td>${esc(r.label || "")}</td>${[0, 1, 2].map(i => { const v = (r.values || [])[i]; return `<td class="num ${isDiff(r) && isNum(v) ? (v > 0 ? "good" : v < 0 ? "bad" : "") : ""}">${!isNum(v) ? "–" : isDiff(r) ? sgn(v) : fmt1(v)}</td>`; }).join("")}<td class="sub">${esc(r.metric || "")}${r.sign_count ? `<br><small>${esc(r.sign_count)}</small>` : ""}${r.splits ? `<br><small>${esc(r.splits)}</small>` : ""}</td></tr>`).join("")}</tbody></table></div>
      ${!diag && abs.length ? miniBars(abs, t) : ""}${!diag && diff.length ? miniDiff(diff) : ""}</div>`;
  }).join("");
}
function panelHTML(f) {
  const ch = CH_BY_ID[f.chapter_id], idx = FIND_ORDER.indexOf(f.id), prev = idx > 0 ? FINDINGS[FIND_ORDER[idx - 1]] : null, next = idx < FIND_ORDER.length - 1 ? FINDINGS[FIND_ORDER[idx + 1]] : null;
  const ds = f.datasets || {};
  return `<div class="p-top"><div class="eyebrow">${ch ? `<button type="button" class="pill" data-jump="${esc(ch.id)}" data-close="1">chapter ${ch.number}</button>` : ""}<span>${esc(colourLabel(f.colour))}</span>${f.colour_note ? `<span>· ${esc(f.colour_note)}</span>` : ""}</div><button type="button" class="close" aria-label="close the panel">close ✕</button></div>
    <h2 id="panel-title">${dotHTML(f.colour)}<span>${esc(f.plain_title)}</span></h2>
    <p class="why"><b>Why this color:</b> ${esc(f.one_line_why_colour)}</p>
    <div class="status">${esc(f.status || "")}${f.date ? ` · ${esc(f.date)}` : ""}</div>
    ${badgesHTML(f)}
    <h4>What we trained on, fine-tuned on, tested on</h4>
    <div class="ds"><span class="k">self-supervised training on</span><span>${esc(ds.ssl_pool || "–")}</span><span class="k">fine-tuned on</span><span>${esc(ds.finetune_set || "–")}</span><span class="k">tested on</span><span>${esc(ds.test_set || "–")}</span></div>
    <h4>Purpose</h4><p>${esc(f.purpose || "")}</p>
    <h4>Compared with what, and why that is fair</h4>
    ${f.compared && f.compared.length ? `<div class="tw"><table class="cmp"><tbody>${f.compared.map(c => `<tr><td>${esc(c.a)}<span class="vs">against</span>${esc(c.b)}</td><td class="sub">${esc(c.why_fair)}</td></tr>`).join("")}</tbody></table></div>` : `<p class="sub">–</p>`}
    <h4>Result numbers</h4>${resultsHTML(f)}
    <h4>Repetition by repetition</h4><p>${esc(f.per_split || "")}</p>
    <h4>Why it worked or did not</h4><p>${esc(f.why || "")}</p>
    <h4>What we concluded</h4><p>${esc(f.concluded || "")}</p>
    <h4>Caveats</h4><p>${esc(f.caveats || "")}</p>${f.how_sure ? `<p><b>How sure:</b> ${esc(f.how_sure)}</p>` : ""}
    <h4>Where others got to</h4>${f.prior_work && f.prior_work.length ? `<ul class="prior">${f.prior_work.map(p => `<li><b>${esc(p.name)}</b>: ${esc(p.what_they_showed)}${p.link ? ` <a href="${esc(p.link)}" target="_blank" rel="noopener">link ↗</a>` : ""}</li>`).join("")}</ul>` : `<p class="sub">no prior work listed</p>`}
    ${f.figures && f.figures.length ? `<h4>Pictures used</h4><div class="thumbs">${f.figures.map(s => `<a href="${esc(s)}" target="_blank" rel="noopener"><img src="${esc(s)}" alt="figure used by this finding" loading="lazy"></a>`).join("")}</div>` : ""}
    <h4>Links</h4><div class="links">${(f.links || []).map(l => `<a href="${esc(l.href)}">${esc(l.text)} →</a>`).join("") || "–"}</div>
    <h4>In our files this is called</h4><div class="internal">${esc(String(f.internal_names || "–").replace(/^In our files (this is called|these are)\s*/i, ""))}</div>
    <div class="nav">${prev ? `<button type="button" data-open="${esc(prev.id)}">← previous finding</button>` : ""}${next ? `<button type="button" data-open="${esc(next.id)}">next finding →</button>` : ""}</div>`;
}
// ---------------------------------------------------------------- picture viewer (click a picture: zoom, drag, close, back where you were)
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
function lightboxFromClick(e) {
  const btn = e.target.closest("[data-lightbox]"); if (btn) { e.preventDefault(); const fig = btn.closest("figure"), cap = fig && fig.querySelector("figcaption"); openLightbox(btn.dataset.lightbox, cap ? cap.textContent : ""); return true; }
  const im = e.target.closest(".fig .frame img, .panel .thumbs img, .fig .crop-wrap img"); if (!im) return false;
  e.preventDefault(); const fig = im.closest("figure"), cap = fig ? fig.querySelector("figcaption") : null;
  openLightbox(im.dataset.full || im.currentSrc || im.src, cap ? cap.textContent : (im.alt || "")); return true;
}
let lastFocus = null, hideTimer = null;
const PAGE_PARTS = () => document.querySelectorAll(".top, .readbar, .story-strip, .story-layout");
function openFinding(id) {
  const f = FINDINGS[id]; if (!f) return false;
  const panel = $("panel"), bg = $("panelbg");
  clearTimeout(hideTimer); hideTimer = null;   // a close still in flight must not hide the panel we are about to show
  if (panel.hidden) lastFocus = document.activeElement;
  panel.innerHTML = panelHTML(f); panel.hidden = false; bg.hidden = false; document.body.classList.add("panel-open");
  PAGE_PARTS().forEach(el => { el.inert = true; });   // the dialog is modal: keyboard focus stays inside it
  requestAnimationFrame(() => { panel.classList.add("show"); bg.classList.add("show"); });
  panel.scrollTop = 0; bindTips(panel);
  panel.querySelector("button.close").addEventListener("click", closePanel);
  panel.querySelectorAll("[data-close]").forEach(b => b.addEventListener("click", closePanel));
  if (location.hash !== "#" + id) history.replaceState(null, "", "#" + id);
  const cl = panel.querySelector("button.close"); if (cl) cl.focus({preventScroll: true});
  return true;
}
function closePanel() {
  const panel = $("panel"), bg = $("panelbg"); if (panel.hidden) return;
  panel.classList.remove("show"); bg.classList.remove("show"); document.body.classList.remove("panel-open");
  PAGE_PARTS().forEach(el => { el.inert = false; });
  const done = () => { hideTimer = null; panel.hidden = true; bg.hidden = true; };
  if (REDUCED) done(); else { clearTimeout(hideTimer); hideTimer = setTimeout(done, 330); }
  if (location.hash && FINDINGS[location.hash.slice(1)]) history.replaceState(null, "", location.pathname + location.search);
  if (lastFocus && lastFocus.focus) lastFocus.focus({preventScroll: true});
}

// ---------------------------------------------------------------- blocks and chapters
let POST = [], REDRAW = [], RECAP = [];
function post(fn) { POST.push(fn); return `data-post="${POST.length - 1}"`; }
function calloutHTML(b) {
  const tone = b.tone || "note";
  if (tone === "numbers") return `<div class="callout numbers rv" ${post(el => el._onIn = () => countUp(el))}>${(b.items || []).map(it => `<div><div class="num" data-count="${esc(it.value)}">${esc(it.value)}</div><div class="lbl">${esc(it.label)}</div></div>`).join("")}${b.html ? `<div class="fn">${b.html}</div>` : ""}${b.footnote ? `<div class="fn">${esc(b.footnote)}</div>` : ""}</div>`;
  if (tone === "legend") return `<div class="callout rv">${legendBlockHTML()}${b.html ? `<div style="margin-top:10px">${b.html}</div>` : ""}</div>`;
  if (tone === "scope") return `<div class="callout scope rv"><b>Scope:</b> ${b.html || ""}${b.footnote ? ` <span class="sub">${esc(b.footnote)}</span>` : ""}</div>`;
  if (tone === "rule") return `<div class="callout rule rv"><b>The rules every chart keeps</b>${b.html || ""}${b.items && b.items.length ? `<ul>${b.items.map(it => `<li>${it.value ? `<b>${esc(it.value)}</b> ` : ""}${esc(it.label)}</li>`).join("")}</ul>` : ""}${b.footnote ? `<p class="sub" style="margin:6px 0 0">${esc(b.footnote)}</p>` : ""}</div>`;
  return `<div class="callout ${tone === "warning" ? "warning" : ""} rv">${b.html || ""}${b.items && b.items.length ? `<ul>${b.items.map(it => `<li><b>${esc(it.value)}</b> ${esc(it.label)}</li>`).join("")}</ul>` : ""}${b.footnote ? `<p class="sub" style="margin:6px 0 0">${esc(b.footnote)}</p>` : ""}</div>`;
}
function countUp(el) {
  el.querySelectorAll(".num").forEach(n => {
    const raw = n.dataset.count || "", m = raw.match(/[\d][\d,]*(\.\d+)?/); if (!m || REDUCED) return;
    const target = parseFloat(m[0].replace(/,/g, "")), dec = (m[0].split(".")[1] || "").length, pre = raw.slice(0, m.index), suf = raw.slice(m.index + m[0].length), t0 = performance.now();
    const tick = now => { const t = Math.min(1, (now - t0) / 1400), v = target * (1 - Math.pow(1 - t, 3)); n.textContent = pre + (dec ? v.toFixed(dec) : Math.round(v).toLocaleString("en-US")) + suf; if (t < 1) requestAnimationFrame(tick); else n.textContent = raw; };
    requestAnimationFrame(tick);
  });
}
function tableHTML(b) { return `<div class="blk rv"><div class="tw stable"><table>${b.caption ? `<caption>${esc(b.caption)}</caption>` : ""}<thead><tr>${(b.columns || []).map(c => `<th>${esc(c)}</th>`).join("")}</tr></thead><tbody>${(b.rows || []).map(r => `<tr>${r.map(c => `<td class="${isNum(c) ? "num" : ""}">${esc(String(c))}</td>`).join("")}</tr>`).join("")}</tbody></table></div>${b.note ? `<p class="note sub" style="font-size:13px;margin-top:6px">${b.note}</p>` : ""}</div>`; }
function recapHTML(b, chapter, isLast) {
  if (isLast) { RECAP = [b.text]; return `<div class="recap rv open" id="recap-${esc(chapter.id)}"><b class="sofar">The whole chain</b> <span class="new">${esc(b.text)}</span></div>`; }
  const older = RECAP.slice(); RECAP.push(b.text);
  return `<div class="recap rv" id="recap-${esc(chapter.id)}"><b class="sofar">So far${older.length ? ` · ${older.length + 1} steps` : ""}</b> ${older.map(t => `<span class="older">${esc(t)}; </span>`).join("")}<span class="new">${esc(b.text)}</span>${older.length ? `<button type="button" class="rc-toggle" aria-expanded="false">show the whole chain</button>` : ""}</div>`;
}
function blockHTML(b, chapter, isLast) {
  switch (b.type) {
    case "text": return `<div class="blk txt rv">${b.beat && BEAT[b.beat] ? `<span class="beat ${esc(b.beat)}">${BEAT[b.beat]}</span>` : ""}${b.html || ""}</div>`;
    case "figure": return figureHTML(b);
    case "chart": return `<div class="blk rv" ${post(el => renderChart(el, b))}></div>`;
    case "animation": return `<div class="blk rv" ${post(el => renderAnimation(el, b))}></div>`;
    case "finding": return findingCardHTML(b);
    case "recap": return recapHTML(b, chapter, isLast);
    case "callout": return calloutHTML(b);
    case "map": { const legendElsewhere = (chapter.blocks || []).some(x => x.type === "callout" && x.tone === "legend"); return `<div class="blk rv" ${post(el => renderMap(el, b, legendElsewhere))}></div>`; }
    case "table": return tableHTML(b);
    default: return `<div class="blk rv"><div class="callout warning">unknown block type "${esc(b.type)}"</div></div>`;
  }
}
function chapterHTML(c, isLast) {
  const L = STORY.legend || {};
  const side = c.colour ? `<button type="button" class="dotbtn" data-open="${esc(c.finding_id || "")}" aria-label="open the finding of this chapter" ${c.finding_id ? "" : "disabled"}>${dotHTML(c.colour)}</button><span class="cname">${esc(c.colour ? colourLabel(c.colour) : c.id === "ch-overview" ? "an overview: every result here is told in full further down" : colourLabel(c.colour))}</span>${c.finding_id ? `<span>click the dot for the evidence</span>` : ""}` : `<span>${c.number === 0 ? "the opening" : c.id === "ch-overview" ? "an overview: every result here is told in full further down" : "a primer: no result yet"}</span>`;
  return `<section class="ch" id="${esc(c.id)}" data-n="${c.number}">
    <div class="ch-head rv"><div><div class="eyebrow"><span class="n">Chapter ${c.number}</span><span>${esc(c.eyebrow || "")}</span></div><h2>${esc(c.title)}</h2>${c.question ? `<p class="q"><b>The question:</b> ${esc(c.question)}</p>` : ""}</div><div class="side">${side}${c.date && !/\d{4}-\d{2}-\d{2}/.test(c.eyebrow || "") ? `<span>${esc(c.date)}</span>` : ""}</div></div>
    ${(c.blocks || []).map(b => blockHTML(b, c, isLast)).join("")}
    ${isLast ? lastChapterExtrasHTML(c) : ""}
    ${c.closing_question ? `<div class="bridge rv"><div class="eyebrow">Next</div>${esc(c.closing_question)}</div>` : ""}
  </section>`;
}
function lastChapterExtrasHTML(c) {
  const byColour = {}; FIND_ORDER.forEach(id => { const f = FINDINGS[id]; (byColour[f.colour] = byColour[f.colour] || []).push(f); });
  const lists = (STORY.legend && STORY.legend.order || COLOURS).filter(col => byColour[col]).map(col => `<div class="cl c-${col}"><h3>${dotHTML(col)}${esc(colourLabel(col))}</h3><ul>${byColour[col].map(f => { const ch = CH_BY_ID[f.chapter_id]; return `<li><button type="button" data-open="${esc(f.id)}">${esc(f.plain_title)}</button>${ch ? `<span class="where">chapter ${ch.number}</span>` : ""}</li>`; }).join("")}</ul></div>`).join("");
  // the chapter's own text may already carry the limits and the next steps (as prose); then the lists are not repeated
  const prose = (c.blocks || []).filter(b => b.type === "text").map(b => String(b.html || "").replace(/<[^>]+>/g, " ")).join(" ").replace(/\s+/g, " ");
  const inProse = arr => Array.isArray(arr) && arr.length > 0 && prose.includes(String(arr[0]).replace(/<[^>]+>/g, " ").replace(/\s+/g, " ").trim().slice(0, 40));
  const hasNumbers = (c.blocks || []).some(b => b.type === "callout" && b.tone === "numbers"), sw = STORY.scale_of_work;
  const scale = !hasNumbers && sw ? calloutHTML({type: "callout", tone: "numbers", items: [{value: String(sw.ssl_runs), label: `completed self-supervised training runs${sw.ssl_runs_detail ? ` (${sw.ssl_runs_detail})` : ""}`}, {value: String(sw.finetunes), label: `completed fine-tuning runs${sw.finetunes_detail ? ` (${sw.finetunes_detail})` : ""}`}, {value: `about ${sw.gpu_hours}`, label: "graphics-card hours of self-supervised training"}, {value: String(sw.finetune_hours), label: "hours of fine-tuning"}], footnote: [sw.hardware, sw.counting_rule, sw.footnote].filter(Boolean).join(" ")}) : "";
  // when the chapter's own text already lists the findings by colour (links to #finding-id), the renderer's list is not repeated, so the page ends on the chain
  const ownLists = (c.blocks || []).some(b => b.type === "text" && /href=["']#/.test(String(b.html || "")));
  return `${lists && !ownLists ? `<div class="blk rv"><div class="eyebrow" style="margin-bottom:8px">Every finding, by color (click one for its evidence)</div><div class="clist">${lists}</div></div>` : ""}
    ${STORY.limits && STORY.limits.length && !inProse(STORY.limits) ? `<div class="blk rv"><div class="eyebrow">The honest limits</div><ol class="limits">${STORY.limits.map(l => `<li>${esc(l)}</li>`).join("")}</ol></div>` : ""}
    ${STORY.next && STORY.next.length && !inProse(STORY.next) ? `<div class="blk rv"><div class="eyebrow">What is next, cheapest first</div><ul class="nextl">${STORY.next.map(l => `<li>${esc(l)}</li>`).join("")}</ul></div>` : ""}
    ${scale ? `<div class="blk">${scale}</div>` : ""}`;
}

// ---------------------------------------------------------------- hero, rail, strip, key, footer
function heroHTML() {
  const m = STORY.meta || {};
  return `<div class="eyebrow">Story</div><h1>${esc(m.title || "The story")}</h1><p class="subtitle">${esc(m.subtitle || "")}</p><div class="intro">${m.intro || ""}</div><div class="metaline">${m.date ? `<span>written ${esc(m.date)}</span>` : ""}${m.reading_time_minutes ? `<span>about ${esc(m.reading_time_minutes)} minutes</span>` : ""}${m.numbers_collected ? `<span>numbers read from the run records collected ${esc(m.numbers_collected)}</span>` : ""}<span>${CHAPTERS.length} chapters · ${FIND_ORDER.length} findings</span></div>`;
}
function railHTML() {
  const threads = STORY.threads || [];
  return `${threads.length ? `<div class="eyebrow">Follow one question</div><select id="thread" aria-label="follow one question through the story"><option value="">all chapters</option>${threads.map(t => `<option value="${esc(t.id)}">${esc(t.title)}</option>`).join("")}</select><div class="thread-story" id="thread-story"></div>` : ""}
    <div class="eyebrow">Chapters</div><ol>${CHAPTERS.map(c => `<li data-ch="${esc(c.id)}"><button type="button" data-jump="${esc(c.id)}"><span class="n">${c.number}</span><span class="cdot" title="${esc(c.colour ? colourLabel(c.colour) : "a primer, no result yet")}" style="background:${c.colour ? COL_VAR[c.colour] : "var(--line)"}"></span><span>${esc(c.title)}</span></button></li>`).join("")}</ol>`;
}
function stripHTML() {
  const L = STORY.legend || {}, order = L.order || COLOURS, cols = L.colours || {};
  return `<select id="strip-jump" aria-label="jump to a chapter"><option value="">jump to a chapter…</option>${CHAPTERS.map(c => `<option value="${esc(c.id)}">${c.number}. ${esc(c.title)}</option>`).join("")}</select><div class="dots">${order.map(c => `<span title="${esc((cols[c] || {}).meaning || "")}">${dotHTML(c)}${esc((cols[c] || {}).label || c)}</span>`).join("")}</div>`;
}
function keyHTML() {
  const L = STORY.legend || {}, order = L.order || COLOURS, cols = L.colours || {};
  return `<div class="eyebrow">Color key</div>${order.map(c => `<div class="k-row">${dotHTML(c)}<div><b>${esc((cols[c] || {}).label || c)}</b><span>${esc((cols[c] || {}).meaning || "")}</span></div></div>`).join("")}${L.badge_note ? `<div class="k-note">${esc(L.badge_note)}</div>` : ""}`;
}
function footHTML() {
  const m = STORY.meta || {}, sw = STORY.scale_of_work || {};
  return `<p>${esc(m.rounding_rule || "")}</p><p>How the charts get their numbers: each bar is read live from our result files; where a bar matches a line of the result tables, its printed average and repetition values are shown as printed, otherwise the stored repetition values are averaged and rounded once. Differences are always computed from the stored repetition values of both networks, then rounded once.</p><p>${m.numbers_collected ? `Numbers are read live from the site's data files (collected ${esc(m.numbers_collected)}).` : ""} ${sw.counting_rule ? esc(sw.counting_rule[0].toUpperCase() + sw.counting_rule.slice(1)) + "." : ""} ${sw.hardware ? esc(sw.hardware[0].toUpperCase() + sw.hardware.slice(1)) + "." : ""}</p><p>Other pages of this site: <a href="index.html">overview</a>, <a href="conclusions.html">conclusions</a>, <a href="classification.html">classification</a>, <a href="detection.html">detection</a>, <a href="chips.html">chips</a>, <a href="fair.html">FAIR-CSAR</a>, <a href="glossary.html">glossary</a>.</p>`;
}

// ---------------------------------------------------------------- scroll: reveal, current chapter, progress
let IO = null;
function observe(el) { if (REDUCED) { el.classList.add("in"); if (el._onIn) el._onIn(); return; } if (!IO) IO = new IntersectionObserver(es => es.forEach(e => { if (e.isIntersecting) { e.target.classList.add("in"); if (e.target._onIn) e.target._onIn(); IO.unobserve(e.target); } }), {threshold: 0.12, rootMargin: "0px 0px -8% 0px"}); IO.observe(el); }
function jumpTo(id) { const el = document.getElementById(id); if (!el) return; closePanel(); el.scrollIntoView({behavior: REDUCED ? "auto" : "smooth", block: "start"}); history.replaceState(null, "", "#" + id); }
function trackScroll() {
  const bar = $("readbar"), rail = $("rail"), key = $("legend"), secs = [...document.querySelectorAll(".ch")];
  const firstColoured = CHAPTERS.find(c => c.colour);
  function update() {
    const y = scrollY + 150; let cur = null; secs.forEach(s => { if (s.offsetTop <= y) cur = s; });
    rail.querySelectorAll("li").forEach(li => li.classList.toggle("cur", !!cur && li.dataset.ch === cur.id));
    if (cur) { const li = rail.querySelector(`li.cur`); if (li && rail.scrollHeight > rail.clientHeight) { const r = li.offsetTop - rail.clientHeight / 2; if (Math.abs(rail.scrollTop - r) > 80) rail.scrollTop = r; } }
    const h = document.documentElement.scrollHeight - innerHeight; bar.style.width = `${h > 0 ? Math.min(100, scrollY / h * 100) : 0}%`;
    if (key && firstColoured) { const el = document.getElementById(firstColoured.id); key.classList.toggle("off", !!el && el.offsetTop > scrollY + innerHeight * 0.6); }
  }
  let t = null; addEventListener("scroll", () => { if (t) return; t = requestAnimationFrame(() => { t = null; update(); }); }, {passive: true}); update();
}
function threadNav() {
  const sel = $("thread"), story = $("thread-story"); if (!sel) return;
  sel.addEventListener("change", () => {
    const th = (STORY.threads || []).find(t => t.id === sel.value), rail = $("rail");
    story.textContent = th ? th.story || "" : "";
    const hit = new Set(); if (th) CHAPTERS.forEach(c => { const ids = [c.finding_id, ...(c.blocks || []).filter(b => b.type === "finding").map(b => b.finding_id)].filter(Boolean); if (ids.some(i => th.finding_ids.includes(i))) hit.add(c.id); });
    rail.querySelectorAll("li").forEach(li => { li.classList.toggle("dim", !!th && !hit.has(li.dataset.ch)); li.classList.toggle("hit", !!th && hit.has(li.dataset.ch)); });
    document.querySelectorAll(".ch").forEach(s => s.style.opacity = th && !hit.has(s.id) && CH_BY_ID[s.id] && CH_BY_ID[s.id].colour ? 0.55 : "");
  });
}
function applyHash() { const h = decodeURIComponent(location.hash.slice(1)); if (!h) return; if (FINDINGS[h]) { const ch = CH_BY_ID[FINDINGS[h].chapter_id]; if (ch) { const el = document.getElementById(ch.id); if (el) el.scrollIntoView({block: "start"}); } openFinding(h); } else if (document.getElementById(h)) document.getElementById(h).scrollIntoView({block: "start"}); }

// ---------------------------------------------------------------- boot
async function main() {
  const story = $("story"), hero = $("hero"), chaps = $("chapters");
  document.body.classList.add("story-page");
  await shell("story.html");
  if (typeof STORY === "undefined" || !STORY || !STORY.chapters) { hero.innerHTML = `<div class="eyebrow">Story</div><h1>The story page is not filled yet</h1><p class="subtitle">tracker/web/story_data.js (the content) is missing or does not define STORY. The renderer (story.js) is in place and waits for it.</p>`; return; }
  CHAPTERS = (STORY.chapters || []).slice().sort((a, b) => a.number - b.number);
  CHAPTERS.forEach(c => { CH_BY_NUM[c.number] = c; CH_BY_ID[c.id] = c; });
  (STORY.findings || []).forEach(f => FINDINGS[f.id] = f);
  FIND_ORDER = CHAPTERS.flatMap(c => [c.finding_id, ...(c.blocks || []).filter(b => b.type === "finding").map(b => b.finding_id)].filter(id => id && FINDINGS[id]));
  (STORY.findings || []).forEach(f => { if (!FIND_ORDER.includes(f.id)) FIND_ORDER.push(f.id); });
  setupTests();
  hero.innerHTML = heroHTML(); $("rail").innerHTML = railHTML(); $("strip").innerHTML = stripHTML(); $("legend").innerHTML = keyHTML(); $("foot").innerHTML = footHTML();
  chaps.innerHTML = `<p class="sub">loading the numbers…</p>`;
  await loadAll();
  POST = []; REDRAW = []; RECAP = [];
  chaps.innerHTML = CHAPTERS.map((c, i) => chapterHTML(c, i === CHAPTERS.length - 1)).join("");
  // post-render hooks (charts, animations, maps) and figure fitting
  chaps.querySelectorAll("[data-post]").forEach(el => { const fn = POST[+el.dataset.post]; if (fn) try { fn(el); } catch (e) { console.error("story block failed", e); el.innerHTML = `<div class="callout warning">This block could not be drawn: ${esc(e.message)}</div>`; } });
  chaps.querySelectorAll("img[data-fig]").forEach(img => { if (img.complete && img.naturalWidth) fitFigure(img); else img.addEventListener("load", () => fitFigure(img), {once: true}); });
  document.querySelectorAll(".rv").forEach(observe);
  chaps.querySelectorAll(".fig .frame.zoom, .fig .frame.pan").forEach(observe);
  // interactions
  document.addEventListener("click", e => {
    if (lightboxFromClick(e)) return;
    const o = e.target.closest("[data-open]"); if (o && o.dataset.open) { e.preventDefault(); openFinding(o.dataset.open); return; }
    const j = e.target.closest("[data-jump]"); if (j && j.dataset.jump) { e.preventDefault(); jumpTo(j.dataset.jump); return; }
    const rc = e.target.closest(".rc-toggle"); if (rc) { const box = rc.closest(".recap"), open = box.classList.toggle("open"); rc.textContent = open ? "show the latest step only" : "show the whole chain"; rc.setAttribute("aria-expanded", String(open)); return; }
    if (e.target === $("panelbg")) closePanel();
  });
  document.addEventListener("keydown", e => { if (e.key === "Escape") { const lb = $("lightbox"); if (lb && !lb.hidden) { closeLightbox(); return; } closePanel(); } });
  const sj = $("strip-jump"); if (sj) sj.addEventListener("change", () => { if (sj.value) jumpTo(sj.value); sj.value = ""; });
  addEventListener("hashchange", applyHash);
  let rt = null; addEventListener("resize", () => { clearTimeout(rt); rt = setTimeout(() => REDRAW.forEach(h => { if (h._redraw) h._redraw(); }), 220); });
  trackScroll(); threadNav();
  requestAnimationFrame(applyHash);
}
main().catch(e => { console.error(e); const hero = $("hero"); if (hero) hero.innerHTML = `<h1>The story page could not start</h1><p class="subtitle">${esc(e.message)}</p>`; });
})();
