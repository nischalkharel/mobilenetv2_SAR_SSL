// All results on one page: every chart reads tracker/data/*.json (collect.py), nothing is typed in by hand.
// Every comparison shows both scores; a printed difference is the difference of the two printed scores (same repeats on both sides).
let B = "1pct";
const DATA = {};
const TESTS = [
  {id: "atr", file: "classification", base: "a0", name: "ATRNet-STAR test", what: "40 vehicle types", ft: "the ATRNet-STAR training chips", test: "ATRNet-STAR test chips (29,284)"},
  {id: "sd", file: "chips", base: "c_base", name: "SARDet-100K test", what: "6 object types", ft: "object chips cut from the SARDet-100K training images", test: "object chips cut from the SARDet-100K test images (24,000)"},
  {id: "fair", file: "fair_chips", base: "f_base", name: "FAIR-CSAR test", what: "22 object types", ft: "object chips cut from the FAIR-CSAR training images", test: "object chips cut from the FAIR-CSAR test images (4,486)"},
];
const PILES = [
  {id: "atr", name: "ATRNet-STAR", what: "vehicle chips", n: "about 65,000", img: "plain/img/m_atr.jpg"},
  {id: "sd", name: "SARDet-100K", what: "mixed scenes", n: "94,034", img: "plain/img/m_sd.jpg"},
  {id: "fair", name: "FAIR-CSAR", what: "1 m scene tiles", n: "19,036", img: "plain/img/m_fair.jpg"},
];
// [SSL images][test] -> row ids in the data files
const STD = {
  atr: {atr: ["a1", "a2", "a3"], sd: ["c_a_dino", "c_a_lejepa", "c_a_spark"], fair: ["f_a_dino", "f_a_lejepa", "f_a_spark"]},
  sd: {atr: ["xa_dino", "xa_lejepa", "xa_spark"], sd: ["c_dino", "c_lejepa", "c_spark"], fair: ["f_sd_dino", "f_sd_lejepa", "f_sd_spark"]},
  fair: {atr: ["xf_dino", "xf_lejepa", "xf_spark"], sd: ["c_f_dino", "c_f_lejepa", "c_f_spark"], fair: ["f_dino_t5", "f_lejepa_t5", "f_spark_t5"]},
};
// plain DINO, then [on objects, same-size windows at random places] for the brightness rule, SARMAE and the DINOSAR map
const OBJ = {
  atr: {atr: ["xi_dino", ["xi_ro", "xi_ror"], ["xi_rot", "xi_rotr"], ["xi_rog", "xi_rogr"]], sd: ["c_i_dino", ["c_i_ro", "c_i_ror"], ["c_i_rot", "c_i_rotr"], ["c_i_rog", "c_i_rogr"]], fair: ["f_i_dino", ["f_i_ro", "f_i_ror"], ["f_i_rot", "f_i_rotr"], ["f_i_rog", "f_i_rogr"]]},
  sd: {atr: ["xa_dino", ["xa_ro", "xa_ror"], ["xa_rot", "xa_rotr"], ["xa_rog", "xa_rogr"]], sd: ["c_dino", ["c_ro", "c_ror"], ["c_rot", "c_rotr"], ["c_rog", "c_rogr"]], fair: ["f_sd_dino", ["f_sd_ro", "f_sd_ror"], ["f_sd_rot", "f_sd_rotr"], ["f_sd_rog", "f_sd_rogr"]]},
  fair: {atr: ["xf_dino", ["xf_ro", "xf_ror"], ["xf_rot", "xf_rotr"], ["xf_rog", "xf_rogr"]], sd: ["c_f_dino", ["c_f_ro", "c_f_ror"], ["c_f_rot", "c_f_rotr"], ["c_f_rog", "c_f_rogr"]], fair: ["f_dino_t5", ["f_ro_t5", "f_ror_t5"], ["f_rot_t5", "f_rotr_t5"], ["f_rog_t5", "f_rogr_t5"]]},
};
const METHOD = ["DINO", "LeJEPA", "SparK"], MCOL = ["var(--dino)", "var(--lejepa)", "var(--spark)"];
const FINDER = [["Brightness rule"], ["SARMAE"], ["DINOSAR map"]];

const row = (file, id) => DATA[file].methods.find(m => m.id === id);
function get(file, id, b = B) { const m = row(file, id); return m ? vals(m, b, file === "detection" ? "map" : "acc").map(v => v == null ? null : file === "detection" ? 100 * v : v) : [null, null, null]; }
const r1 = v => Math.round(v * 10) / 10;
// one comparison: a = score of the method, r = score of what it is compared with (same repeats), diff = a - r as printed, d = per repeat
function cmp(file, id, ref, b = B) {
  const A = get(file, id, b), R = get(file, ref, b), k = [0, 1, 2].filter(i => A[i] != null && R[i] != null);
  if (!k.length) return null;
  const a = r1(mean(k.map(i => A[i]))), r = r1(mean(k.map(i => R[i])));
  return {a, r, diff: r1(a - r), d: k.map(i => A[i] - R[i]), reps: k.map(i => A[i]), n: k.length};
}
const full = c => c && c.n === 3;                              // only results with all 3 repeats are counted in the sentences
const better = c => full(c) && c.d.every(x => x > 0), worse = c => full(c) && c.d.every(x => x < 0);
const sg = v => (v > 0.04 ? "+" : v < -0.04 ? "−" : "±") + Math.abs(v).toFixed(1);
const pct = v => v.toFixed(1) + " %";
const lbl = () => B.replace("pct", " %");
const repDots = d => `<i class="reps">${d.map(v => `<b class="${v > 0 ? "" : "o"}"></b>`).join("")}</i>`;
const each = d => d.map(v => sg(r1(v))).join(", ");
const tint = v => { const p = Math.min(100, Math.abs(v) / 16 * 100); return `color-mix(in oklab, var(--${v >= 0 ? "up" : "down"}) ${(12 + 0.7 * p).toFixed(0)}%, var(--mid))`; };
const pile = p => `<div class="pile"><img src="${p.img}" alt=""><span><small class="pre">SSL on</small>${p.name}<small>${p.n} ${p.what}, no labels</small></span></div>`;
const headTest = t => `<div class="h">${t.name}<small>${t.what}</small>${t.ft ? `<small class="path"><b>Fine-tune:</b> ${lbl()} of the labels of ${t.ft}<br><b>Test:</b> ${t.test}</small>` : ""}</div>`;
const example = h => `<p class="ex"><b>How to read it.</b> ${h}</p>`;

function s1() {
  let win = 0, lose = 0, all = 0, same = 0, sameAll = 0, h = `<div class="h">SSL images</div><div class="h"></div>` + TESTS.map(t => `<div class="h">${t.name}<small>${t.what}. No SSL scores <b>${pct(mean(present(get(t.file, t.base))))}</b></small></div>`).join("");
  PILES.forEach((p, i) => {
    if (i) h += `<div class="sp"></div>`; h += pile(p);
    METHOD.forEach((m, k) => {
      h += `<div class="m">${m}</div>`;
      TESTS.forEach(t => {
        const c = cmp(t.file, STD[p.id][t.id][k], t.base), s = p.id === t.id;
        if (full(c)) { all++; if (s) sameAll++; if (better(c)) { win++; if (s) same++; } if (worse(c)) lose++; }
        h += c ? `<div class="cell${s ? " same" : ""}" style="background:${tint(c.diff)}" data-tip="${m}, SSL on ${p.name}, ${t.name}, ${lbl()} labels: ${pct(c.a)}. No SSL: ${pct(c.r)}. Difference ${sg(c.diff)} points (each repeat: ${each(c.d)})"><span class="big">${pct(c.a)}</span><span class="vs">${sg(c.diff)} vs ${c.r.toFixed(1)} ${repDots(c.d)}</span>${c.n < 3 ? `<span class="two">${c.n} repeats</span>` : ""}</div>` : `<div class="cell none">not run</div>`;
      });
    });
  });
  const e = cmp("classification", "a1", "a0");
  $("c1").innerHTML = example(`Top left box: DINO trained on ATRNet-STAR images scores <b>${pct(e.a)}</b> on the ATRNet-STAR test. No SSL scores ${pct(e.r)}. So DINO is ${Math.abs(e.diff).toFixed(1)} points ${e.diff > 0 ? "higher" : "lower"}: <b>${sg(e.diff)} vs ${e.r.toFixed(1)}</b>.`) + `<div class="wrap"><div class="heat">${h}</div></div>`;
  $("a1").innerHTML = `With ${lbl()} labels, <b>${win} of ${all}</b> boxes score higher than no SSL in all 3 repeats, and <b class="dn">${lose}</b> score lower in all 3. On the same dataset (outlined), ${same} of ${sameAll} score higher in all 3.`;
  $("k1").innerHTML = `<b>Compared:</b> each method against no SSL, with the same labeled images. <b>Score:</b> share of test images classified correctly (ATRNet-STAR), or the average over object types (the other two). Boxes marked "2 repeats" are not counted in the sentence. <b>Caution:</b> the ATRNet-STAR SSL runs used different crop settings from the scene runs.`;
}

// one small table per test: name | random-crop score | object-crop score | change (bar and number). Bars share one scale per section.
function scorePanel(rows, refs, max, aHead) {
  const bar = d => `<span class="cb"><i class="${d >= 0 ? "up" : "down"}" style="${d >= 0 ? "left" : "right"}:50%;width:${Math.min(50, 50 * Math.abs(d) / max)}%"></i></span>`;
  return `<p class="refs">${refs.filter(Boolean).map(x => `${x[0]} <b>${x[1]}</b>`).join("<span>·</span>")}</p><table class="cmp"><thead><tr><th></th><th>random</th><th>${aHead}</th><th colspan="2">change</th></tr></thead><tbody>${rows.map(q => q.c
    ? `<tr class="${better(q.c) || worse(q.c) ? "" : "soft"}" data-tip="${q.l}: random ${q.c.r.toFixed(1)}, ${aHead} ${q.c.a.toFixed(1)}, change ${sg(q.c.diff)} points (each repeat: ${each(q.c.d)})${q.c.n < 3 ? ". Only " + q.c.n + " repeats so far" : ""}"><td>${q.l}${q.c.n < 3 ? `<small>${q.c.n} repeats</small>` : ""}</td><td>${q.c.r.toFixed(1)}</td><td><b>${q.c.a.toFixed(1)}</b></td><td>${bar(q.c.diff)}</td><td class="ch">${sg(q.c.diff)}</td></tr>`
    : `<tr class="soft"><td>${q.l}</td><td colspan="4">not run yet</td></tr>`).join("")}</tbody></table>`;
}
const range = v => { const a = v.filter(Number.isFinite); if (!a.length) return [0, 100]; const lo = Math.min(...a), hi = Math.max(...a), p = Math.max(1, (hi - lo) * 0.16); return [Math.floor(lo - p), Math.ceil(hi + p)]; };

function s2() {
  const P = {}; let max = 1;
  PILES.forEach(p => TESTS.forEach(t => { const [dino, ...pairs] = OBJ[p.id][t.id], rows = pairs.map(([o, r], i) => ({l: FINDER[i][0], c: cmp(t.file, o, r)})); P[p.id + t.id] = {dino: r1(mean(present(get(t.file, dino)))), rows}; rows.forEach(q => { if (q.c) max = Math.max(max, Math.abs(q.c.diff)); }); }));
  const diff = [0, 0], same = [0, 0]; let h = `<div class="h">SSL images</div>` + TESTS.map(headTest).join("");
  PILES.forEach(p => { h += pile(p); TESTS.forEach(t => { const c = P[p.id + t.id], s = p.id === t.id, w = s ? same : diff;
    c.rows.forEach(q => { if (full(q.c)) { w[1]++; if (better(q.c)) w[0]++; } });
    h += `<div class="panel${s ? " same" : ""}">${scorePanel(c.rows, [["No SSL", r1(mean(present(get(t.file, t.base)))).toFixed(1)], ["Plain DINO", c.dino.toFixed(1)]], max, "on objects")}</div>`; }); });
  const e = cmp("classification", "xa_ro", "xa_ror");
  $("c2").innerHTML = example(`SSL on SARDet-100K, ATRNet-STAR test, brightness rule: random crops score ${pct(e.r)}, crops on objects score <b>${pct(e.a)}</b>. Change = <b>${sg(e.diff)}</b> points.`)
    + `<div class="legend"><span>All numbers are test scores in %</span><span><b>random</b> = crops at random places</span><span><b>on objects</b> = same-size crops on objects</span><span>Faded row = the 3 repeats disagree, or only 2 repeats</span></div><div class="wrap"><div class="grid33">${h}</div></div>`;
  $("a2").innerHTML = `With ${lbl()} labels, crops on objects score higher than random crops in all 3 repeats in <b>${diff[0]} of ${diff[1]}</b> comparisons when SSL and test use different datasets, and in <b>${same[0]} of ${same[1]}</b> on the same dataset.`;
  $("k2").innerHTML = `<b>Compared:</b> crops on objects against random crops of the same size, so only the position changes. Brightness rule, SARMAE and DINOSAR map are three ways to find objects without labels. Plain DINO uses other crop sizes, so it is only there for reference. <b>Being redone:</b> the clean runs on the All results page repeat this with DINO exactly as published.`;
}

const LINE3 = ["1pct", "3pct", "10pct"];
function s3() {
  let h = ""; const two = [];
  PILES.forEach((p, n) => {
    const t = TESTS[n], ids = [t.base, ...STD[p.id][t.id], OBJ[p.id][t.id][1][0]], names = ["No SSL", ...METHOD, "On objects"], cols = ["var(--base)", ...MCOL, "var(--region)"];
    ids.forEach((id, i) => { if (present(get(t.file, id, "1pct")).length < 3) two.push(`${names[i]} on ${p.name}`); });
    const Y = ids.map(id => LINE3.map(b => r1(mean(present(get(t.file, id, b)))))), f = Y.flat();
    const lo = Math.floor(Math.min(...f) / 10) * 10, hi = Math.ceil(Math.max(...f) / 10) * 10, W = 360, X = i => 36 + i * 105, sy = v => 12 + (hi - v) / (hi - lo) * 190; let g = "";
    for (let v = lo; v <= hi; v += hi - lo > 40 ? 20 : 10) g += `<line x1="30" x2="250" y1="${sy(v)}" y2="${sy(v)}" stroke="var(--grid)"/><text x="28" y="${sy(v) + 3.5}" font-size="10" text-anchor="end" fill="var(--fg3)">${v}%</text>`;
    LINE3.forEach((b, i) => g += `<text x="${X(i)}" y="222" font-size="11" text-anchor="middle" fill="var(--fg3)">${bud(b)} labels</text>`);
    const order = ids.map((_, i) => i).sort((a, b) => Y[b][2] - Y[a][2]); let last = -99; const ly = {};
    order.forEach(i => { ly[i] = Math.max(sy(Y[i][2]), last + 14); last = ly[i]; });
    const over = last - 204; if (over > 0) order.forEach(i => ly[i] -= over);
    ids.forEach((_, i) => { g += `<g data-tip="${names[i]}: ${LINE3.map((b, k) => bud(b) + " labels " + pct(Y[i][k])).join(", ")}"><polyline points="${Y[i].map((v, k) => X(k) + "," + sy(v)).join(" ")}" fill="none" stroke="${cols[i]}" stroke-width="2.2"${i ? "" : ' stroke-dasharray="5 4"'}/>${Y[i].map((v, k) => `<circle cx="${X(k)}" cy="${sy(v)}" r="4" fill="${cols[i]}" stroke="var(--surface)" stroke-width="1.5"/>`).join("")}<line x1="250" x2="260" y1="${sy(Y[i][2])}" y2="${ly[i]}" stroke="${cols[i]}"/><text x="263" y="${ly[i] + 4}" font-size="11.5" fill="var(--fg2)">${names[i]} <tspan font-weight="700" fill="var(--fg)">${Y[i][2].toFixed(1)}</tspan></text></g>`; });
    h += `<div class="panel"><h3>${t.name}<small>SSL on ${p.name}. The numbers are the scores at 10 % labels.</small></h3><svg viewBox="0 0 ${W} 230" role="img">${g}</svg></div>`;
  });
  $("c3").innerHTML = `<div class="trio">${h}</div>`;
  const best = b => STD.atr.atr.map((id, i) => ({m: METHOD[i], ...cmp("classification", id, "a0", b)})).reduce((x, y) => y.a > x.a ? y : x), p = best("1pct"), q = best("10pct");
  $("a3").innerHTML = `The help from SSL shrinks as labels grow. On ATRNet-STAR with 1 % labels: no SSL ${pct(p.r)}, ${p.m} <b>${pct(p.a)}</b> (${sg(p.diff)} points). With 10 % labels: no SSL ${pct(q.r)}, ${q.m} <b>${pct(q.a)}</b> (${sg(q.diff)} points).`;
  $("k3").innerHTML = `<b>Compared:</b> each method against no SSL (dashed). SSL and test use the same dataset. Average of 3 repeats${two.length ? ` (2 so far: ${two.join(", ")})` : ""}. Each chart has its own scale. "On objects" = DINO with crops on bright spots.`;
}

// one row per method: bar from the reference score to the method's score; text = score and difference
function scoreRows(rows, ref, refName, unit, opt = {}) {
  rows = rows.filter(r => r.c); const [lo, hi] = range([ref, ...rows.flatMap(r => r.c.reps)]), W = opt.W || 380, L = opt.L || 124, R = 96, sx = v => L + (v - lo) / (hi - lo) * (W - L - R), H = rows.length * 30 + 44, step = hi - lo > 24 ? 10 : hi - lo > 10 ? 5 : hi - lo > 4 ? 2 : 1;
  let g = "";
  for (let x = Math.ceil(lo / step) * step; x <= hi; x += step) g += `<line x1="${sx(x)}" x2="${sx(x)}" y1="20" y2="${H - 18}" stroke="var(--grid)"/><text x="${sx(x)}" y="${H - 5}" font-size="10" text-anchor="middle" fill="var(--fg3)">${x}</text>`;
  g += `<line x1="${sx(ref)}" x2="${sx(ref)}" y1="18" y2="${H - 18}" stroke="var(--fg2)" stroke-width="1.6"/><text x="${sx(ref)}" y="12" font-size="11" font-weight="700" text-anchor="middle" fill="var(--fg2)">${refName} ${ref.toFixed(1)}${unit}</text>`;
  rows.forEach((r, i) => { const y = 36 + i * 30, c = r.c; g += `<g data-tip="${r.l}: ${c.a.toFixed(1)}${unit}. ${refName} (same repeats): ${c.r.toFixed(1)}${unit}. Difference ${sg(c.diff)} points (each repeat: ${each(c.d)})"><rect x="0" y="${y - 14}" width="${W}" height="28" fill="transparent"/><text x="${L - 8}" y="${y + 4}" font-size="12" text-anchor="end" fill="var(--fg)">${r.l}</text><rect x="${Math.min(sx(ref), sx(c.a))}" y="${y - 7}" width="${Math.abs(sx(ref) - sx(c.a))}" height="14" rx="3" fill="${r.col}" opacity="${r.ctl ? .25 : .6}"/>${c.reps.map(v => `<circle cx="${sx(v)}" cy="${y}" r="3" fill="var(--fg)" stroke="var(--surface)"/>`).join("")}<text x="${W - 44}" y="${y + 4}" font-size="12" font-weight="700" text-anchor="end" fill="var(--fg)">${c.a.toFixed(1)}${unit}</text><text x="${W - 4}" y="${y + 4}" font-size="12" text-anchor="end" fill="var(--fg2)">${sg(c.diff)}</text></g>`; });
  return `<svg viewBox="0 0 ${W} ${H}" role="img">${g}</svg>`;
}
function s4() {
  const R = [["d_dino", "DINO", MCOL[0]], ["d_lejepa", "LeJEPA", MCOL[1]], ["d_spark", "SparK", MCOL[2]], ["d_ro", "Crops on objects", "var(--region)"], ["d_ror", "Same size, random", "var(--region)", 1]].map(([id, l, col, ctl]) => ({l, col, ctl, c: cmp("detection", id, "d_base")}));
  const base = r1(mean(present(get("detection", "d_base")))), big = R.reduce((a, r) => r.c.a > a.c.a ? r : a), [o, r] = [R[3].c, R[4].c];
  $("c4").innerHTML = `<div class="panel" style="max-width:720px">${scoreRows(R, base, "No SSL", "", {W: 660, L: 150})}</div>`;
  $("a4").innerHTML = `Only a little. With ${lbl()} labels, no SSL scores ${base.toFixed(1)} mAP and the best method scores <b>${big.c.a.toFixed(1)}</b>. Crops on objects score ${o.a.toFixed(1)} and random crops of the same size score ${r.a.toFixed(1)}${Math.abs(o.a - r.a) < 0.5 ? ", so position makes little difference here" : ""}.`;
  $("k4").innerHTML = `<b>Compared:</b> each method against no SSL. SSL, labels and test all come from SARDet-100K. mAP runs from 0 to 100, higher is better. Bold = score, next to it = score minus no SSL. Dots = 3 repeats. Methods with one repeat are left out.`;
}
function s5() {
  const g = id => cmp("classification", id, "a0"), base = r1(mean(present(get("classification", "a0"))));
  const size = [32, 64, 128, 256, 512].map(e => ({l: e + " px", col: "var(--scale)", c: g("xa_vs" + e)}));
  const part = [["xa_dino", "All scenes"], ["xa_dino_random", "Random half"], ["xa_dino_dense", "Busy half"], ["xa_dino_sparse", "Empty half"], ["xa_dino_land", "Land only"], ["xa_dino_sea", "Sea only"]].map(([id, l]) => ({l, col: "var(--dino)", c: g(id)}));
  const cond = [["a1", "DINO"], ["p4", "DINO + condition"], ["p4perm", "Scrambled*", 1], ["p4d", "3 fields*", 1]].map(([id, l, ctl]) => ({l, ctl, col: id === "a1" ? "var(--dino)" : "var(--cond)", c: g(id)}));
  const P = (t, s, rows, k) => `<div class="panel"><h3>${t}<small>${s}</small></h3>${scoreRows(rows, base, "No SSL", "%")}<p class="key">${k}</p></div>`;
  $("c5").innerHTML = P("Which crop size?", "SSL on SARDet-100K, random square crops", size, "Crop size in a 512 px picture. Only the size changes.")
    + P("Which SARDet-100K scenes?", "SSL with plain DINO on part of the dataset", part, "Same training steps for every row. Image counts differ, so compare the three half-size rows with each other.")
    + P("Use recording conditions?", "SSL on ATRNet-STAR, DINO centered per condition", cond, "Uses extra information (viewing angle and others), not class labels. *One repeat only, compared with no SSL in that same repeat.");
}
// four groups, checked in this order: crop center inside an object's box; at least half of an object's box inside;
// less than half of an object's box inside; no object at all (bright and plain background together)
const CAT = [["object_centre", "object in the center", "var(--up)", 1], ["object_whole", "at least half an object", "var(--up)", .55], ["object_part", "less than half an object", "var(--up)", .25], ["no_object", "no object", "var(--fg3)", .35]];
const share = (r, id) => id === "no_object" ? r.local.bright_no_object + r.local.background : r.local[id];
const FN = {dino: "Random (plain DINO)", brightness: "Brightness rule", sarmae: "SARMAE", dinosar: "DINOSAR map"};
const CPN = {1: "Random crops", 2: "Brightness rule", 3: "SARMAE", 4: "DINOSAR map"};
const CPT = [...TESTS.map(t => ({...t, pre: t.id === "atr" ? "x" : t.id === "sd" ? "c" : "f", base: t.id === "atr" ? "x_cp_base" : t.base})), {id: "det", file: "detection", base: "d_base", name: "SARDet-100K detection", what: "find and label objects (mAP)", ft: "the SARDet-100K training images", test: "SARDet-100K test images (11,613)", pre: "d"}];
const CPR = [["V", PILES[0]], ["S", PILES[1]], ["F", PILES[2]]];
function chg(c) { return c ? `<td class="ch ${better(c) ? "hi" : worse(c) ? "lo" : "soft"}" data-tip="${c.a.toFixed(1)} against ${c.r.toFixed(1)} (each repeat: ${each(c.d)})${c.n < 3 ? ". Only " + c.n + " repeats so far" : ""}">${sg(c.diff)}</td>` : `<td class="ch soft">–</td>`; }
let FIND = 2;
// one color grid: rows = SSL images, columns = tests; each box = score of A, score of B, change, 3 repeat dots
function grid(a, b, aName, bName) {
  let n = 0, up = 0, down = 0, h = `<div class="h">SSL images</div>` + CPT.map(headTest).join("");
  CPR.forEach(([r, p]) => { h += pile(p); CPT.forEach(t => {
    const c = cmp(t.file, a(t, r), b(t, r)), same = p.id === t.id || (t.id === "det" && p.id === "sd");
    if (!c) { h += `<div class="cell none${same ? " same" : ""}">${t.id === "det" ? "detection not finished" : "not tested yet"}</div>`; return; }
    if (full(c)) { n++; up += better(c); down += worse(c); }
    h += `<div class="cell${same ? " same" : ""}" style="background:${tint(c.diff * (t.id === "atr" ? 3 : 4))}" data-tip="${aName} ${c.a.toFixed(1)}, ${bName} ${c.r.toFixed(1)}. Change ${sg(c.diff)} points (each repeat: ${each(c.d)})"><span class="big">${sg(c.diff)}</span><span class="vs">${c.a.toFixed(1)} vs ${c.r.toFixed(1)} ${repDots(c.d)}</span>${c.n < 3 ? `<span class="two">${c.n} repeats</span>` : ""}</div>`; }); });
  return {html: `<div class="wrap"><div class="heat2">${h}</div></div>`, n, up, down};
}
function sQ() {
  $("finder").innerHTML = [2, 3, 4].map(k => `<button data-k="${k}" class="${k === FIND ? "on" : ""}">${CPN[k]}</button>`).join("");
  const fn = CPN[FIND], g = grid((t, r) => `${t.pre}_cp_${r}${FIND}`, (t, r) => `${t.pre}_cp_${r}1`, fn, "random");
  $("cQ1").innerHTML = g.html;
  $("aQ1").innerHTML = `With ${lbl()} labels, ${fn.toLowerCase().replace("sarmae", "SARMAE").replace("dinosar", "DINOSAR")} crops score higher than random crops in all 3 repeats in <b>${g.up} of ${g.n}</b> boxes, and lower in all 3 in <b class="dn">${g.down}</b>.`;
  $("kQ1").innerHTML = `<b>Big number</b> = ${fn} score minus random-crop score, in points. <b>Small numbers</b> = the two scores (${fn} first). Everything else is the same: crop sizes, number of crops, training length, labels and test images. Darker = bigger change (the scale is stretched so small changes still show).`;
  const q = grid((t, r) => `${t.pre}_cp_${r}1`, t => t.base, "plain DINO", "no SSL");
  $("cQ2").innerHTML = q.html;
  $("aQ2").innerHTML = `With ${lbl()} labels, plain DINO scores higher than no SSL in all 3 repeats in <b>${q.up} of ${q.n}</b> boxes, and lower in all 3 in <b class="dn">${q.down}</b>.`;
  $("kQ2").innerHTML = `<b>Big number</b> = plain DINO score minus no-SSL score. <b>Small numbers</b> = plain DINO score vs no-SSL score. Outlined = SSL and test use the same dataset.`;
}
function sA() {
  let done = 0, total = 0, up = 0, n = 0, uo = 0, no = 0, h = `<div class="h">SSL images</div>` + CPT.map(headTest).join("");
  CPR.forEach(([r, p]) => { h += pile(p); CPT.forEach(t => {
    const b = present(get(t.file, t.base)), id = k => `${t.pre}_cp_${r}${k}`;
    const rows = [1, 2, 3, 4].map(k => { const v = present(get(t.file, id(k))), c0 = cmp(t.file, id(k), t.base), c1 = k > 1 ? cmp(t.file, id(k), id(1)) : null;
      LINE3.forEach(x => { total += 3; done += present(get(t.file, id(k), x)).length; });
      if (full(c0)) { n++; up += better(c0); } if (full(c1)) { no++; uo += better(c1); }
      return `<tr><td>${CPN[k]}${v.length && v.length < 3 ? `<small>${v.length} repeats</small>` : ""}</td><td><b>${v.length ? r1(mean(v)).toFixed(1) : "–"}</b></td>${chg(c0)}${k > 1 ? chg(c1) : "<td></td>"}</tr>`; }).join("");
    const same = p.id === t.id || (t.id === "det" && p.id === "sd");
    if (![1, 2, 3, 4].some(k => present(get(t.file, id(k))).length)) {
      h += `<div class="panel empty${same ? " same" : ""}"><p>${t.id === "det" ? "Detection not finished" : "Not tested yet"}</p></div>`; return; }
    h += `<div class="panel${same ? " same" : ""}"><table class="cmp cp4"><thead><tr><th></th><th>score</th><th>vs no SSL</th><th>vs random</th></tr></thead><tbody><tr><td>No SSL</td><td><b>${b.length ? r1(mean(b)).toFixed(1) : "–"}</b></td><td></td><td></td></tr>${rows}</tbody></table></div>`; }); });
  const ex = cmp("classification", "x_cp_S2", "x_cp_S1"), e0 = cmp("classification", "x_cp_S2", "x_cp_base");
  const how = ex && e0 ? example(`Box: SSL on SARDet-100K, ATRNet-STAR test, row "Brightness rule". With ${lbl()} labels it scores <b>${pct(ex.a)}</b>. No SSL scores ${pct(e0.r)}, so <b>vs no SSL</b> = ${sg(e0.diff)}. Random crops score ${pct(ex.r)}, so <b>vs random</b> = ${sg(ex.diff)}.`) : "";
  $("c6b").innerHTML = done ? how + `<div class="wrap"><div class="grid33 four">${h}</div></div>` : `<p class="none6">No scores yet. These models have not been fine-tuned or tested.</p>`;
  $("aA").innerHTML = n ? `With ${lbl()} labels, <b>${up} of ${n}</b> SSL models score higher than no SSL in all 3 repeats, and object crops beat random crops in all 3 repeats in <b>${uo} of ${no}</b> cases.` : "";
  $("kA").innerHTML = done ? `<b>Score</b> = % correct (mAP for detection), average of 3 repeats. <b>vs no SSL</b> = score minus the no-SSL score. <b>vs random</b> = score minus the random-crop score. Blue or orange = all 3 repeats agree. Gray = they disagree, or fewer than 3. Outlined = SSL and test use the same dataset.` : "";
  const runs = Object.values(DATA.crops.ssl).flatMap(x => Object.values(x)), ok = runs.filter(x => x.status === "completed" && x.steps === x.planned).length;
  const st = (i, t, txt, k) => `<span class="stp ${k}"><b>${i}. ${t}</b>${txt}</span>`;
  $("newsteps").innerHTML = st(1, "SSL training", `${ok} of 36 models done`, ok >= 36 ? "ok" : "half") + st(2, "Fine-tuning and testing", done ? `${done} of ${total} done` : "not started", done >= total ? "ok" : done ? "half" : "no") + st(3, "Scores", done ? "shown below" : "none yet", done ? "half" : "no");
}
function sV() {
  const v = DATA.crops.verify; if (!v) { $("aV").textContent = "The check has not been run yet."; return; }
  const C = Object.entries(v.checks), f = C.reduce((a, [, c]) => a + c.fail, 0), p = C.reduce((a, [, c]) => a + c.pass, 0);
  $("aV").innerHTML = f ? `<b class="dn">${f}</b> checks failed, ${p} passed. Failed ones are listed below.` : `<b>All ${p} checks passed</b> on what has finished so far (${v.ssl_done} of ${v.ssl_total} SSL runs, ${Object.values(v.finetunes).reduce((a, t) => a + t.done, 0)} of ${Object.values(v.finetunes).reduce((a, t) => a + t.total, 0)} fine-tunes).`;
  const part = k => C.filter(([n]) => n.startsWith(k)).map(([n, c]) => `<li class="${c.fail ? "bad" : ""}"><span>${c.fail ? "✗" : "✓"}</span>${esc(n.slice(k.length + 2))}<small>${c.pass} of ${c.pass + c.fail}</small>${c.fail ? `<em>${c.failed.slice(0, 3).map(esc).join("<br>")}</em>` : ""}</li>`).join("");
  $("cV").innerHTML = `<div class="duo"><div class="panel"><h3>SSL training</h3><ul class="vl">${part("SSL")}</ul></div><div class="panel"><h3>Fine-tuning and testing</h3><ul class="vl">${part("Test") || "<p>Nothing to check yet.</p>"}</ul></div></div>`;
}
function s6() {
  const D = DATA.crops;
  let h = "";
  [["atrnet", "ATRNet-STAR"], ["sardet", "SARDet-100K"], ["fair_tiles", "FAIR-CSAR"]].forEach(([k, name]) => {
    const p = D.pools[k]; if (!p) return; const W = 460, L = 128, w = W - L - 6; let g = "";
    p.rows.forEach((r, i) => { const y = 6 + i * 40; let x = L; g += `<text x="${L - 8}" y="${y + 19}" font-size="12" text-anchor="end" fill="var(--fg)">${FN[r.finder]}</text>`;
      CAT.forEach(([id, l, c, o]) => { const v = share(r, id) * 100, ww = v / 100 * w; g += `<g data-tip="${FN[r.finder]}: ${fx(v)} % ${l}"><rect x="${x + 1}" y="${y}" width="${Math.max(0, ww - 2)}" height="28" rx="3" fill="${c}" opacity="${o}"/>${ww > 15 ? `<text x="${x + ww / 2}" y="${y + 18.5}" font-size="11.5" font-weight="600" text-anchor="middle" fill="var(--fg)">${v.toFixed(0)}</text>` : ""}</g>`; x += ww; }); });
    h += `<div class="panel"><h3>SSL images: ${name}<small>${p.pictures.toLocaleString("en-US")} pictures. Share of the small SSL training crops (%). No fine-tuning, no test.</small></h3><svg viewBox="0 0 ${W} 166" role="img">${g}</svg></div>`;
  });
  $("c6").innerHTML = h;
  const pc = v => (100 * v).toFixed(0) + " %", row = (k, f) => D.pools[k].rows.find(x => x.finder === f), none = (k, f) => pc(share(row(k, f), "no_object"));
  $("a6").innerHTML = `<span class="nofine">Not a test score: this counts what the crops show that SSL trains on, before any fine-tuning or testing.</span> Small crops with <b>no object</b>, random vs brightness rule: SARDet-100K ${none("sardet", "dino")} vs <b>${none("sardet", "brightness")}</b>, ATRNet-STAR ${none("atrnet", "dino")} vs <b>${none("atrnet", "brightness")}</b>, FAIR-CSAR ${none("fair_tiles", "dino")} vs <b>${none("fair_tiles", "brightness")}</b>.`;
  $("k6").innerHTML = `<span class="legend" style="margin:0 0 6px">${CAT.map(([, l, c, o]) => `<span><i class="lb" style="background:${c};opacity:${o}"></i>${l}</span>`).join("")}</span>Crop sizes, number of crops and training length are the same in all four rows; only the position changes. Each crop gets the first group that fits: its center is inside an object's labeled box; else at least half of a box is inside it; else a smaller piece; else no object. Small crops only (8 of the 10 per picture). Training never reads labels; they are used only to measure this chart. <b>FAIR-CSAR caution:</b> 12,737 of its 19,036 pictures have no labeled object, because only some object types are labeled, so its "no object" share is too high.`;
}

const NEW = !!document.getElementById("c6b");
function draw() { if (NEW) { sQ(); sA(); } else { s1(); s2(); s4(); s5(); } document.querySelectorAll("main.res section").forEach(bindTips); }
(async () => {
  await shell("results.html");
  await Promise.all(["classification", "chips", "fair_chips", "detection", "crops"].map(async n => DATA[n] = await load(n)));
  $("labels").innerHTML = LINE3.map(b => `<button data-b="${b}" class="${b === B ? "on" : ""}">${bud(b)} labels</button>`).join("");
  $("labels").onclick = e => { const b = e.target.dataset.b; if (!b) return; B = b; document.querySelectorAll("#labels button").forEach(x => x.classList.toggle("on", x.dataset.b === b)); draw(); };
  if (NEW) { s6(); sV(); $("finder").onclick = e => { const k = +e.target.dataset.k; if (k) { FIND = k; draw(); } }; } else s3();
  draw();
})();
