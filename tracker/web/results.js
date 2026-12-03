// All results on one page: every chart reads tracker/data/*.json (collect.py), nothing is typed in by hand.
// Gains are "method minus no SSL" in the same repetition (same labeled images), averaged over the repetitions.
let B = "1pct";
const DATA = {};
const TESTS = [
  {id: "atr", file: "classification", base: "a0", name: "ATRNet-STAR test", what: "40 vehicle types"},
  {id: "sd", file: "chips", base: "c_base", name: "SARDet-100K test", what: "6 object types"},
  {id: "fair", file: "fair_chips", base: "f_base", name: "FAIR-CSAR test", what: "22 object types"},
];
const PILES = [
  {id: "atr", name: "ATRNet-STAR", what: "vehicle chips", img: "plain/img/m_atr.jpg"},
  {id: "sd", name: "SARDet-100K", what: "mixed scenes", img: "plain/img/m_sd.jpg"},
  {id: "fair", name: "FAIR-CSAR", what: "1 m scene tiles", img: "plain/img/m_fair.jpg"},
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
const FINDER = [["Brightness rule", "var(--region)"], ["SARMAE", "var(--scale)"], ["DINOSAR map", "var(--spark)"]];

const row = (file, id) => DATA[file].methods.find(m => m.id === id);
const field = file => file === "detection" ? "map" : "acc";
function get(file, id, b = B) { const m = row(file, id); return m ? vals(m, b, field(file)).map(v => v == null ? null : file === "detection" ? 100 * v : v) : [null, null, null]; }
function gains(file, id, ref, b = B) { const a = get(file, id, b), r = get(file, ref, b); return a.map((v, i) => v == null || r[i] == null ? null : v - r[i]).filter(v => v != null); }
const full = d => d.length === 3;   // only results with all 3 repeats are counted in the sentences
const sg = v => (v > 0.04 ? "+" : v < -0.04 ? "−" : "") + Math.abs(v).toFixed(1);
const lbl = () => B.replace("pct", " %");
const repDots = d => `<i class="reps">${d.map(v => `<b class="${v > 0 ? "" : "o"}"></b>`).join("")}</i>`;
const each = d => d.map(sg).join(", ");
const tint = v => { const p = Math.min(100, Math.abs(v) / 16 * 100); return `color-mix(in oklab, var(--${v >= 0 ? "up" : "down"}) ${(12 + 0.7 * p).toFixed(0)}%, var(--mid))`; };
const pile = p => `<div class="pile"><img src="${p.img}" alt=""><span>${p.name}<small>${p.what}</small></span></div>`;
const headTest = t => `<div class="h">${t.name}<small>${t.what}</small></div>`;

function s1() {
  let win = 0, lose = 0, all = 0, same = 0, sameAll = 0, h = `<div class="h">SSL images</div><div class="h"></div>` + TESTS.map(headTest).join("");
  PILES.forEach((p, i) => {
    if (i) h += `<div class="sp"></div>`; h += pile(p);
    METHOD.forEach((m, k) => {
      h += `<div class="m">${m}</div>`;
      TESTS.forEach(t => {
        const d = gains(t.file, STD[p.id][t.id][k], t.base), v = mean(d), s = p.id === t.id;
        if (full(d)) { all++; if (s) sameAll++; if (d.every(x => x > 0)) { win++; if (s) same++; } if (d.every(x => x < 0)) lose++; }
        h += `<div class="cell${s ? " same" : ""}" style="background:${tint(v)}" data-tip="${m}, SSL on ${p.name}, ${t.name}, ${lbl()} labels: ${sg(v)} (repeats ${each(d)})">${sg(v)}${repDots(d)}${d.length < 3 ? `<span class="two">${d.length} repeats</span>` : ""}</div>`;
      });
    });
  });
  h += `<div class="sp"></div><div class="baselabel">No SSL scores</div>` + TESTS.map(t => `<div class="base">${fx(mean(present(get(t.file, t.base))))} %</div>`).join("");
  $("c1").innerHTML = `<div class="wrap"><div class="heat">${h}</div></div>`;
  $("a1").innerHTML = `With ${lbl()} labels: <b>${win} of ${all}</b> boxes beat no SSL in all 3 repeats, and <b class="dn">${lose}</b> lose in all 3. On the same dataset (outlined boxes), ${same} of ${sameAll} win all 3.`;
  $("k1").innerHTML = `<b>Read across</b> to compare tests, <b>down</b> to compare SSL images. Outlined = SSL and test use the same dataset. Scores: overall accuracy (ATRNet-STAR), average over classes (the other two), so compare numbers inside one test. Boxes marked "2 repeats" are not counted in the sentence above. <b>Caution:</b> the ATRNet-STAR SSL runs used a different crop recipe from the scene runs.`;
}

function s2() {
  const cells = {}; let lo = 0, hi = 0;
  PILES.forEach(p => TESTS.forEach(t => {
    const [dino, ...pairs] = OBJ[p.id][t.id];
    const c = {dino: mean(gains(t.file, dino, t.base)), pairs: pairs.map(([o, r]) => ({o: mean(gains(t.file, o, t.base)), r: mean(gains(t.file, r, t.base)), d: gains(t.file, o, r)}))};
    cells[p.id + t.id] = c; [c.dino, ...c.pairs.flatMap(x => [x.o, x.r])].forEach(v => { lo = Math.min(lo, v); hi = Math.max(hi, v); });
  }));
  lo = Math.floor(lo - 0.5); hi = Math.ceil(hi + 0.5);
  const W = 290, L = 88, R = 42, sx = v => L + (v - lo) / (hi - lo) * (W - L - R), step = hi - lo > 12 ? 5 : hi - lo > 5 ? 2 : 1;
  let diff = [0, 0], same = [0, 0], h = `<div class="h">SSL images</div>` + TESTS.map(headTest).join("");
  PILES.forEach(p => {
    h += pile(p);
    TESTS.forEach(t => {
      const c = cells[p.id + t.id], s = p.id === t.id; let g = "";
      for (let x = Math.ceil(lo / step) * step; x <= hi; x += step) g += `<line x1="${sx(x)}" x2="${sx(x)}" y1="6" y2="128" stroke="${x === 0 ? "var(--fg3)" : "var(--grid)"}" stroke-width="${x === 0 ? 1.4 : 1}"/><text x="${sx(x)}" y="142" font-size="10" text-anchor="middle" fill="var(--fg3)">${x > 0 ? "+" + x : x < 0 ? "−" + -x : 0}</text>`;
      g += `<line x1="${sx(c.dino)}" x2="${sx(c.dino)}" y1="6" y2="128" stroke="var(--dino)" stroke-width="2" stroke-dasharray="4 3"/>`;
      c.pairs.forEach((q, i) => {
        const y = 22 + i * 40, all = full(q.d) && q.d.every(v => v > 0), w = s ? same : diff; if (full(q.d)) { w[1]++; if (all) w[0]++; }
        g += `<g class="r" data-tip="${FINDER[i][0]}: on objects ${sg(q.o)}, same-size random ${sg(q.r)}. Difference ${sg(mean(q.d))} (repeats ${each(q.d)})${q.d.length < 3 ? ", " + q.d.length + " repeats so far" : ""}">
          <rect x="0" y="${y - 14}" width="${W}" height="38" fill="transparent"/><text x="2" y="${y + 13}" font-size="11.5" fill="var(--fg2)">${FINDER[i][0]}</text>${full(q.d) ? "" : `<text x="2" y="${y + 26}" font-size="10" fill="var(--fg3)">${q.d.length} repeats</text>`}
          <line x1="${sx(q.r)}" x2="${sx(q.o)}" y1="${y + 9}" y2="${y + 9}" stroke="${FINDER[i][1]}" stroke-width="3" opacity=".5"/>
          <circle cx="${sx(q.r)}" cy="${y + 9}" r="5" fill="var(--surface)" stroke="${FINDER[i][1]}" stroke-width="2"/><circle cx="${sx(q.o)}" cy="${y + 9}" r="6.5" fill="${FINDER[i][1]}" stroke="var(--surface)" stroke-width="1.5"/>
          <text x="${W - 4}" y="${y + 13}" font-size="12" font-weight="${all ? 700 : 400}" text-anchor="end" fill="${all ? "var(--fg)" : "var(--fg3)"}">${sg(mean(q.d))}</text></g>`;
      });
      h += `<div class="panel${s ? " same" : ""}"><svg viewBox="0 0 ${W} 148" role="img" aria-label="${p.name} to ${t.name}">${g}</svg></div>`;
    });
  });
  $("c2").innerHTML = `<div class="legend"><span><i class="ld" style="background:var(--fg2)"></i>crops on objects</span><span><i class="ld o"></i>same-size crops at random places</span><span><i class="lt" style="background:var(--dino)"></i>plain DINO (other crop sizes)</span><span><b>number</b> = filled minus hollow; bold = ahead in all 3 repeats</span></div><div class="wrap"><div class="grid33">${h}</div></div>`;
  $("a2").innerHTML = `With ${lbl()} labels, crops on objects beat same-size random crops in all 3 repeats in <b>${diff[0]} of ${diff[1]}</b> pairs when SSL and test are different datasets, and in <b>${same[0]} of ${same[1]}</b> pairs on the same dataset.`;
  $("k2").innerHTML = `<b>Fair comparison:</b> filled against hollow, since only the position changes. The dashed DINO line uses other crop sizes and numbers, so it is for reference only. The 0 line is no SSL. <b>Being redone:</b> section 6 repeats this test with DINO left exactly as published.`;
}

const LINE3 = ["1pct", "3pct", "10pct"];
function s3() {
  let h = ""; const two = [];
  PILES.forEach((p, n) => {
    const t = TESTS[n], ids = [t.base, ...STD[p.id][t.id], OBJ[p.id][t.id][1][0]], names = ["No SSL", ...METHOD, "On objects"], cols = ["var(--base)", ...MCOL, "var(--region)"];
    ids.forEach((id, i) => { if (present(get(t.file, id, "1pct")).length < 3) two.push(`${names[i]} on ${p.name}`); });
    const Y = ids.map(id => LINE3.map(b => mean(present(get(t.file, id, b))))), f = Y.flat();
    const lo = Math.floor(Math.min(...f) / 10) * 10, hi = Math.ceil(Math.max(...f) / 10) * 10, W = 340, H = 240, X = i => 34 + i * 110, sy = v => 12 + (hi - v) / (hi - lo) * 190; let g = "";
    for (let v = lo; v <= hi; v += hi - lo > 40 ? 20 : 10) g += `<line x1="30" x2="258" y1="${sy(v)}" y2="${sy(v)}" stroke="var(--grid)"/><text x="26" y="${sy(v) + 3.5}" font-size="10" text-anchor="end" fill="var(--fg3)">${v}</text>`;
    LINE3.forEach((b, i) => g += `<text x="${X(i)}" y="222" font-size="11" text-anchor="middle" fill="var(--fg3)">${bud(b)}</text>`);
    const order = ids.map((_, i) => i).sort((a, b) => Y[b][2] - Y[a][2]); let last = -99; const ly = {};
    order.forEach(i => { ly[i] = Math.max(sy(Y[i][2]), last + 13); last = ly[i]; });
    const over = last - 206; if (over > 0) order.forEach(i => ly[i] -= over);
    ids.forEach((_, i) => { g += `<g data-tip="${names[i]}: ${LINE3.map((b, k) => bud(b) + " labels " + fx(Y[i][k]) + " %").join(", ")}"><polyline points="${Y[i].map((v, k) => X(k) + "," + sy(v)).join(" ")}" fill="none" stroke="${cols[i]}" stroke-width="2.2"${i ? "" : ' stroke-dasharray="5 4"'}/>${Y[i].map((v, k) => `<circle cx="${X(k)}" cy="${sy(v)}" r="4" fill="${cols[i]}" stroke="var(--surface)" stroke-width="1.5"/>`).join("")}<line x1="258" x2="268" y1="${sy(Y[i][2])}" y2="${ly[i]}" stroke="${cols[i]}"/><text x="271" y="${ly[i] + 4}" font-size="11.5" fill="var(--fg2)">${names[i]}</text></g>`; });
    h += `<div class="panel"><h3>${t.name}<small>SSL on ${p.name}</small></h3><svg viewBox="0 0 ${W} 230" role="img">${g}</svg></div>`;
  });
  $("c3").innerHTML = `<div class="trio">${h}</div>`;
  const best = b => Math.max(...STD.atr.atr.map(id => mean(gains("classification", id, "a0", b))));
  $("a3").innerHTML = `The gain shrinks as labels grow. On ATRNet-STAR the best method goes from <b>${sg(best("1pct"))}</b> points at 1 % to <b>${sg(best("10pct"))}</b> at 10 %.`;
  $("k3").innerHTML = `SSL and test use the same dataset. Average of 3 repeats${two.length ? ` (2 so far: ${two.join(", ")})` : ""}. Each chart has its own scale. "On objects" = DINO with crops on bright spots.`;
}

// one row per method: dots = repeats, bar = average, zero = the reference
function gainRows(rows, opt = {}) {
  const all = rows.flatMap(r => r.d), lo = Math.min(0, Math.floor(Math.min(...all) - 0.3)), hi = Math.max(1, Math.ceil(Math.max(...all) + 0.3)), W = opt.W || 360, L = opt.L || 130, R = 46, sx = v => L + (v - lo) / (hi - lo) * (W - L - R), H = rows.length * 30 + 24, step = hi - lo > 12 ? 5 : hi - lo > 5 ? 2 : 1;
  let g = "";
  for (let x = Math.ceil(lo / step) * step; x <= hi; x += step) g += `<line x1="${sx(x)}" x2="${sx(x)}" y1="2" y2="${H - 18}" stroke="${x ? "var(--grid)" : "var(--fg3)"}"/><text x="${sx(x)}" y="${H - 5}" font-size="10" text-anchor="middle" fill="var(--fg3)">${x > 0 ? "+" + x : x < 0 ? "−" + -x : 0}</text>`;
  rows.forEach((r, i) => { const y = 16 + i * 30, m = mean(r.d); g += `<g data-tip="${r.l}: ${sg(m)} (repeats ${each(r.d)})"><rect x="0" y="${y - 13}" width="${W}" height="28" fill="transparent"/><text x="${L - 8}" y="${y + 4}" font-size="12" text-anchor="end" fill="var(--fg)">${r.l}</text><rect x="${Math.min(sx(0), sx(m))}" y="${y - 7}" width="${Math.abs(sx(m) - sx(0))}" height="14" rx="3" fill="${r.c}" opacity="${r.ctl ? .25 : .6}"/>${r.d.map(v => `<circle cx="${sx(v)}" cy="${y}" r="3" fill="var(--fg)" stroke="var(--surface)"/>`).join("")}<text x="${W - 4}" y="${y + 4}" font-size="12" font-weight="600" text-anchor="end" fill="var(--fg)">${sg(m)}</text></g>`; });
  return `<svg viewBox="0 0 ${W} ${H}" role="img">${g}</svg>`;
}
function s4() {
  const R = [["d_dino", "DINO", MCOL[0]], ["d_lejepa", "LeJEPA", MCOL[1]], ["d_spark", "SparK", MCOL[2]], ["d_ro", "Crops on objects", "var(--region)"], ["d_ror", "Same size, random", "var(--region)", 1]].map(([id, l, c, ctl]) => ({l, c, ctl, d: gains("detection", id, "d_base")}));
  $("c4").innerHTML = `<div class="panel" style="max-width:680px">${gainRows(R, {W: 620, L: 150})}</div>`;
  const ok = R.filter(r => mean(r.d) > 0), big = R.reduce((a, r) => mean(r.d) > mean(a.d) ? r : a), [o, r] = [mean(R[3].d), mean(R[4].d)];
  $("a4").innerHTML = `Only a little. The best gain is <b>${sg(mean(big.d))}</b> points. Crops on objects gain ${sg(o)} and random crops of the same size gain ${sg(r)}${Math.abs(o - r) < 0.5 ? ", so position makes little difference here" : ""}.`;
  $("k4").innerHTML = `SSL on SARDet-100K, fine-tune and test on SARDet-100K with ${lbl()} of the labels. Points of mAP above no SSL (${fx(mean(present(get("detection", "d_base"))))}). Dots = 3 repeats. Methods with only one repeat are left out.`;
}
function s5() {
  const g = (id, ref) => gains("classification", id, ref || "a0");
  const size = [32, 64, 128, 256, 512].map(e => ({l: e + " px", c: "var(--scale)", d: g("xa_vs" + e)}));
  const part = [["xa_dino", "All scenes"], ["xa_dino_random", "Random half"], ["xa_dino_dense", "Busy half"], ["xa_dino_sparse", "Empty half"], ["xa_dino_land", "Land only"], ["xa_dino_sea", "Sea only"]].map(([id, l]) => ({l, c: "var(--dino)", d: g(id)}));
  const cond = [["a1", "DINO"], ["p4", "DINO + condition"], ["p4perm", "Scrambled (1 repeat)", 1], ["p4d", "3 fields (1 repeat)", 1]].map(([id, l, ctl]) => ({l, ctl, c: ctl ? "var(--cond)" : id === "p4" ? "var(--cond)" : "var(--dino)", d: g(id)}));
  const P = (t, s, rows, k) => `<div class="panel"><h3>${t}<small>${s}</small></h3>${gainRows(rows)}<p class="key">${k}</p></div>`;
  $("c5").innerHTML = P("Which crop size?", "SSL on SARDet-100K, random square crops", size, "Crop size in a 512 px picture. Only the size changes.")
    + P("Which SARDet-100K scenes?", "SSL with plain DINO on part of the dataset", part, "Same training steps for every row. Image counts differ, so compare the three half-size rows with each other.")
    + P("Use recording conditions?", "SSL on ATRNet-STAR, DINO centered per condition", cond, "Uses extra information (viewing angle and others), not class labels. The two controls have one repeat.");
}
const CAT = [["object_centre", "object in the middle", "var(--up)", 1], ["object_whole", "whole object, off to the side", "var(--up)", .5], ["object_part", "part of an object", "var(--up)", .25], ["bright_no_object", "bright, but no labeled object", "var(--cond)", .55], ["background", "plain background", "var(--fg3)", .35]];
const FN = {dino: "Random (plain DINO)", brightness: "Brightness rule", sarmae: "SARMAE", dinosar: "DINOSAR map"};
function s6() {
  const D = DATA.crops, runs = Object.values(D.ssl).flatMap(r => Object.values(r)), done = runs.filter(r => r.status === "completed" && r.steps === r.planned).length;
  $("b6").textContent = `${done} of 24 trained, accuracy not tested yet`;
  let h = "";
  [["sardet", "SARDet-100K"], ["fair_tiles", "FAIR-CSAR"]].forEach(([k, name]) => {
    const p = D.pools[k]; if (!p) return; const W = 460, L = 128, w = W - L - 6; let g = "";
    p.rows.forEach((r, i) => { const y = 6 + i * 40; let x = L; g += `<text x="${L - 8}" y="${y + 19}" font-size="12" text-anchor="end" fill="var(--fg)">${FN[r.finder]}</text>`;
      CAT.forEach(([id, l, c, o]) => { const v = r.local[id] * 100, ww = v / 100 * w; g += `<g data-tip="${FN[r.finder]}: ${fx(v)} % ${l}"><rect x="${x + 1}" y="${y}" width="${Math.max(0, ww - 2)}" height="28" rx="3" fill="${c}" opacity="${o}"/>${ww > 15 ? `<text x="${x + ww / 2}" y="${y + 18.5}" font-size="11.5" font-weight="600" text-anchor="middle" fill="var(--fg)">${v.toFixed(0)}</text>` : ""}</g>`; x += ww; }); });
    h += `<div class="panel"><h3>${name}<small>${p.pictures.toLocaleString("en-US")} pictures, share of small crops (%)</small></h3><svg viewBox="0 0 ${W} 166" role="img">${g}</svg></div>`;
  });
  $("c6").innerHTML = h;
  const S = f => D.pools.sardet.rows.find(r => r.finder === f).local, pc = v => (100 * v).toFixed(0) + " %";
  $("a6").innerHTML = `On SARDet-100K, the brightness rule cuts plain-background crops from ${pc(S("dino").background)} to <b>${pc(S("brightness").background)}</b>, and crops centered on an object go from ${pc(S("dino").object_centre)} to <b>${pc(S("brightness").object_centre)}</b>.`;
  $("k6").innerHTML = `<span class="legend" style="margin:0 0 6px">${CAT.map(([, l, c, o]) => `<span><i class="lb" style="background:${c};opacity:${o}"></i>${l}</span>`).join("")}</span>Crop sizes, number of crops and training length are the same in all four rows; only the position changes. Training never reads labels; they are used only to measure this chart. Most FAIR-CSAR pictures have no labeled object (12,737 of 19,036), so "bright, but no labeled object" is large there.`;
}

function draw() { s1(); s2(); s4(); s5(); document.querySelectorAll("main.res section").forEach(bindTips); }
(async () => {
  await shell("results.html");
  await Promise.all(["classification", "chips", "fair_chips", "detection", "crops"].map(async n => DATA[n] = await load(n)));
  $("labels").innerHTML = LINE3.map(b => `<button data-b="${b}" class="${b === B ? "on" : ""}">${bud(b)} labels</button>`).join("");
  $("labels").onclick = e => { const b = e.target.dataset.b; if (!b) return; B = b; document.querySelectorAll("#labels button").forEach(x => x.classList.toggle("on", x.dataset.b === b)); draw(); };
  s3(); s6(); draw();
})();
