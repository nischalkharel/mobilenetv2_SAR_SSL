// Frozen tests: tracker/web/findings/frozen.json, written by CropPlacement/analysis/frozen_tables.py.
const TEST_NAME = {
  sardet: {name: "SARDet-100K test scenes", what: "held-out SARDet-100K test scenes, shown at 512 px, with their labeled boxes"},
  fair: {name: "FAIR-CSAR test tiles", what: "held-out FAIR-CSAR test tiles, 512 px, with their labeled boxes"},
  atrnet: {name: "ATRNet-STAR test chips", what: "held-out ATRNet-STAR test chips (128 px, fed at 224 px), one vehicle box each"},
};
const n1 = (x, d = 1) => x == null ? "–" : x.toFixed(d);

function cell(v, w, d = 1, lowerBetter = false) {
  if (v == null) return `<td class="d">–</td>`;
  let cls = "";
  if (w && w[1]) { const up = w[0] / w[1]; cls = lowerBetter ? (up <= 1 / 3 ? "up" : up >= 2 / 3 ? "down" : "") : (up >= 2 / 3 ? "up" : up <= 1 / 3 ? "down" : ""); }
  const tag = w && w[1] ? `<span class="w">${w[0]}/${w[1]}</span>` : "";
  return `<td class="d ${cls}">${n1(v, d)}${tag}</td>`;
}

function rowsHtml(lines, cols, digits = {}, lower = {}) {
  let last = "";
  return lines.map(l => {
    const grp = l.ssl !== last ? `<tr class="grp"><td colspan="${cols.length + 2}">${l.ssl === "none (ImageNet start)" ? "No SSL" : "SSL on " + esc(l.ssl)}</td></tr>` : "";
    last = l.ssl;
    const ref = l.style === "-" || l.style.startsWith("random");
    return grp + `<tr class="${ref ? "ref" : ""}"><td>${l.style === "-" ? "ImageNet start" : esc(l.style)}</td><td class="d">${l.repeats}</td>` +
      cols.map(c => cell(l.values[c.key], l.wins[c.key], digits[c.key] ?? 1, lower[c.key])).join("") + `</tr>`;
  }).join("");
}

const WIN_NOTE = `Each number is the mean of the repeats. The small x/3 after a crop finder's number counts the repeats in which it scored higher than random crops on the same SSL images and the same repeat; green = at least 2 of 3, red = at most 1 of 3.`;

// ---- linear probe: frozen features + a straight-line classifier, same labeled images and tests as the fine-tunes ----
const LT = [
  {id: "atrnet", name: "ATRNet-STAR test", what: "40 vehicle types, 29,284 test chips", key: "test_accuracy", unit: "% correct", file: "classification", pre: "x", base: "x_cp_base", ds: "V"},
  {id: "sardet_chips", name: "SARDet-100K chips test", what: "6 object types, 24,000 test chips", key: "test_mean_per_class_accuracy", unit: "mean per-class accuracy, %", file: "chips", pre: "c", base: "c_base", ds: "S"},
  {id: "fair_chips", name: "FAIR-CSAR chips test", what: "22 object types, 4,486 test chips", key: "test_mean_per_class_accuracy", unit: "mean per-class accuracy, %", file: "fair_chips", pre: "f", base: "f_base", ds: "F"},
];
const PL = [["V", "ATRNet-STAR"], ["S", "SARDet-100K"], ["F", "FAIR-CSAR"]];
const FD = [[2, "Brightness rule"], [3, "SARMAE"], [4, "DINOSAR map"]];
const LABS = ["1pct", "3pct", "10pct"];
const FT = {}; let LIN = {};
const r1 = v => Math.round(v * 10) / 10;
const sg = v => (v > 0.04 ? "+" : v < -0.04 ? "−" : "±") + Math.abs(v).toFixed(1);
const fz = (t, model, b) => [1, 2, 3].map(s => { const r = LIN[`${t.id}|${model}|${b}|${s}`]; return r ? 100 * +r[t.key] : null; });
const ftv = (t, id, b) => { const m = FT[t.file] && FT[t.file].methods.find(x => x.id === id); return [1, 2, 3].map(s => { const c = m && m.cells[`${b}/${s}`]; return c ? c.acc : null; }); };
// a against r on the same repeats; the printed change is the difference of the two printed scores
function cmp3(A, R) {
  if (A.some(v => v == null) || R.some(v => v == null)) return null;
  const a = r1(mean(A)), r = r1(mean(R)), d = A.map((v, i) => v - R[i]);
  return {a, r, diff: r1(a - r), up: d.filter(x => x > 0).length, d};
}
const lin = (t, p, k, b) => cmp3(fz(t, `cp_${p}${k}`, b), fz(t, `cp_${p}1`, b));
const fin = (t, p, k, b) => cmp3(ftv(t, `${t.pre}_cp_${p}${k}`, b), ftv(t, `${t.pre}_cp_${p}1`, b));
const say = c => c ? `${c.a.toFixed(1)} vs ${c.r.toFixed(1)} (${sg(c.diff)}, higher in ${c.up} of 3 repeats)` : "not run";
function ccell(c, aName, rName) {
  if (!c) return `<td class="cc none">not run</td>`;
  const k = c.up === 3 ? "up" : c.up === 0 ? "down" : "mix";
  return `<td class="cc ${k}" data-tip="${esc(aName)} ${c.a.toFixed(1)}, ${esc(rName)} ${c.r.toFixed(1)}: change ${sg(c.diff)} points. Each repeat: ${c.d.map(v => sg(r1(v))).join(", ")}. Higher in ${c.up} of 3 repeats."><b>${sg(c.diff)}</b><span>${c.a.toFixed(1)} vs ${c.r.toFixed(1)}</span><i>${c.up}/3</i></td>`;
}
const BOXKEY = `<p class="key"><b>How to read a box.</b> Big number = change in points (first score minus second). Small numbers = the two scores, mean of 3 repeats. x/3 = repeats in which the first is higher, each repeat against the same repeat. <span class="kup">green</span> = higher in all 3, <span class="kdn">red</span> = lower in all 3, gray = the repeats disagree. "Same dataset" = SSL and test use the same dataset.</p>`;

function linear(d) {
  const L = d.linear;
  if (!L || !L.rows || !L.rows.length) {
    $("lin").innerHTML = `<h2>1. Frozen classification accuracy</h2><div class="todo"><b>Not run yet.</b> The script is <code>CropPlacement/analysis/frozen_probe.py</code>; it runs on CRC.</div>`;
    return;
  }
  LIN = {}; for (const r of L.rows) LIN[`${r.test}|${r.model}|${r.budget}|${r.split}`] = r;
  const lc = L.checks || [], ok = lc.filter(c => c.clean).length;
  let n = 0, up = 0, dn = 0;
  const tables = LT.map(t => {
    const none = LABS.map(b => fz(t, "imagenet", b));
    let rows = `<tr><th class="rh">No SSL (ImageNet start)<small>score</small></th>${none.map(v => `<td class="cc plain"><b>${r1(mean(v)).toFixed(1)}</b></td>`).join("")}</tr>`;
    PL.forEach(([p, pn]) => {
      rows += `<tr class="grp"><td colspan="4">SSL on ${pn}${p === t.ds ? ` <span class="same">same dataset</span>` : ""}</td></tr>`;
      rows += `<tr><th class="rh">Random crops (plain DINO) vs no SSL</th>${LABS.map(b => ccell(cmp3(fz(t, `cp_${p}1`, b), fz(t, "imagenet", b)), "plain DINO", "no SSL")).join("")}</tr>`;
      FD.forEach(([k, fn]) => rows += `<tr><th class="rh">${fn} vs random crops</th>${LABS.map(b => { const c = lin(t, p, k, b); if (c) { n++; up += c.up === 3; dn += c.up === 0; } return ccell(c, fn, "random crops"); }).join("")}</tr>`);
    });
    return `<h3 style="margin-top:16px">Test: ${esc(t.name)} <small class="tsub">${esc(t.what)}; ${esc(t.unit)}</small></h3>
      <div class="tw"><table class="rtab"><thead><tr><th>Frozen model</th>${LABS.map(b => `<th class="num">${bud(b)} labels</th>`).join("")}</tr></thead><tbody>${rows}</tbody></table></div>`;
  }).join("");
  $("lin").innerHTML = `<h2>1. Frozen classification accuracy (linear probe)</h2>
    <div class="box3"><dl><dt>Frozen model</dt><dd>each SSL model (3 repeats), plus the ImageNet start (no SSL); its weights are never changed</dd>
      <dt>Trained on top</dt><dd>only a straight-line classifier on the frozen features, with 1 %, 3 % or 10 % of the labels: the same labeled images as the fine-tunes; its strength setting is picked on the fine-tunes' validation images</dd>
      <dt>Test</dt><dd>the same test images and the same score as the fine-tunes</dd>
      <dt>Model check</dt><dd><span class="${ok === lc.length && lc.length ? "ok" : "no"}">${ok} of ${lc.length}</span> SSL models read by the probe are the exact files of the clean SSL runs (file hash)</dd></dl></div>
    <p class="ans">A crop finder beats random crops in all 3 repeats in <b class="kup">${up} of ${n}</b> frozen comparisons and loses in all 3 in <b class="kdn">${dn}</b>. Almost all wins are on the ATRNet-STAR test after SSL on SARDet-100K or FAIR-CSAR.</p>` +
    tables + BOXKEY + `<p class="key">Source: ${esc(L.source)}</p>`;
}

// ---- the same comparison (crop finder vs random crops) frozen and after fine-tuning ----
function side() {
  if (!Object.keys(LIN).length) { $("side").innerHTML = ""; return; }
  const cnt = (f, t) => { const cs = PL.flatMap(([p]) => FD.flatMap(([k]) => LABS.map(b => f(t, p, k, b)))).filter(Boolean); return {n: cs.length, u: cs.filter(c => c.up === 3).length, d: cs.filter(c => c.up === 0).length}; };
  const sum = LT.map(t => { const a = cnt(lin, t), b = cnt(fin, t);
    return `<tr><th class="rh">${t.name}<small>${t.unit}</small></th><td class="d kup">${a.u}</td><td class="d kdn">${a.d}</td><td class="d">${a.n}</td><td class="d kup sep">${b.u}</td><td class="d kdn">${b.d}</td><td class="d">${b.n}</td></tr>`; }).join("");
  const A = LT[0];
  let rows = "";
  PL.forEach(([p, pn]) => {
    rows += `<tr class="grp"><td colspan="7">SSL on ${pn}${p === A.ds ? ` <span class="same">same dataset</span>` : ""}</td></tr>`;
    FD.forEach(([k, fn]) => rows += `<tr><th class="rh">${fn} vs random crops</th>${LABS.map(b => ccell(lin(A, p, k, b), fn + ", frozen", "random crops, frozen")).join("")}${LABS.map((b, i) => ccell(fin(A, p, k, b), fn + ", fine-tuned", "random crops, fine-tuned").replace('class="cc', i ? 'class="cc' : 'class="cc sep')).join("")}</tr>`);
  });
  $("side").innerHTML = `<h2>2. Frozen against fine-tuned: does fine-tuning wash out what the crop position put in?</h2>
    <p class="note">The same comparison twice: a crop finder against random crops on the same SSL images. Left: frozen model plus a straight-line classifier (section 1). Right: the whole network fine-tuned (<a href="finetune.html">Fine-tune report</a>). Same labeled images, same test images, same repeats.</p>
    <div class="tw"><table class="rtab tl"><thead><tr><th>Test</th><th class="num">Frozen: higher in 3 of 3</th><th class="num">Frozen: lower in 3 of 3</th><th class="num">Comparisons</th><th class="num sep">Fine-tuned: higher in 3 of 3</th><th class="num">Fine-tuned: lower in 3 of 3</th><th class="num">Comparisons</th></tr></thead><tbody>${sum}</tbody></table></div>
    <h3 style="margin-top:16px">Every comparison on the ATRNet-STAR test <small class="tsub">${A.what}; ${A.unit}</small></h3>
    <div class="tw"><table class="rtab"><thead><tr><th rowspan="2">Crop finder</th><th colspan="3" class="fh">Frozen</th><th colspan="3" class="fh sep">Fine-tuned</th></tr><tr>${LABS.map(b => `<th class="num">${bud(b)}</th>`).join("")}${LABS.map((b, i) => `<th class="num${i ? "" : " sep"}">${bud(b)}</th>`).join("")}</tr></thead><tbody>${rows}</tbody></table></div>${BOXKEY}`;
}

// ---- P6, written 2026-12-04 before looks.py had run (CropPlacement/PREDICTIONS_2026-12-04_note3.md) ----
function p6(d) {
  const t = d.looks && d.looks.tests.find(x => x.test === "sardet"); if (!t) { $("p6").innerHTML = ""; return; }
  const L = s => t.lines.find(l => l.ssl === "SARDet-100K" && l.style.startsWith(s));
  const R = L("random"), B = L("brightness"); if (!R || !B) return;
  const v = (l, k) => r1(l.values[k]), w = k => B.wins[k] ? B.wins[k][0] : null;
  const a = w("mass_in_boxes_pct") === 3, b = v(B, "object_vs_empty_pct") >= v(R, "object_vs_empty_pct");
  const item = (ok, name, txt, res) => `<li><span class="verd ${ok ? "ok" : "no"}">${ok ? "holds" : "fails"}</span><b>${name}.</b> ${txt}<br><small>Result: ${res}</small></li>`;
  $("p6").innerHTML = `<h2>4. Prediction P6, written before this was measured</h2>
    <p class="note">Written and committed on 2026-12-04 before <code>looks.py</code> had run (<code>CropPlacement/PREDICTIONS_2026-12-04_note3.md</code>). Judged exactly as written. SSL on SARDet-100K, SARDet-100K test scenes, frozen models.</p>
    <ul class="preds">
      ${item(a, "P6a", "The brightness-rule model puts a larger share of its response inside the labeled boxes than the random-crop model, in 3 of 3 repeats.", `${v(B, "mass_in_boxes_pct").toFixed(1)} % vs ${v(R, "mass_in_boxes_pct").toFixed(1)} %, larger in ${w("mass_in_boxes_pct")} of 3 repeats.`)}
      ${item(b, "P6b", "Telling a crop with an object from an empty crop works at least as well for the brightness-rule model as for the random-crop model (mean of 3 repeats).", `${v(B, "object_vs_empty_pct").toFixed(1)} % vs ${v(R, "object_vs_empty_pct").toFixed(1)} % (higher in ${w("object_vs_empty_pct")} of 3 repeats).`)}
      <li><span class="verd wait">open</span><b>Open question, no prediction.</b> Does the brightness rule teach "bright = important" and do worse at telling an object from an empty but bright patch?<br><small>Result: ${v(B, "object_vs_bright_empty_pct").toFixed(1)} % vs ${v(R, "object_vs_bright_empty_pct").toFixed(1)} % (higher in ${w("object_vs_bright_empty_pct")} of 3 repeats): no sign that it does worse.</small></li>
    </ul>`;
}

function looks(d) {
  const L = d.looks;
  if (!L) { $("looks").innerHTML = `<h2>3. What the frozen model looks at</h2><div class="todo">No results yet.</div>`; return; }
  const cols = L.columns;
  $("looks").innerHTML = `<h2>3. What the frozen model looks at, and whether it tells objects from empty ground</h2>
    <div class="box3"><dl><dt>Frozen model</dt><dd>each SSL model (3 repeats) and the ImageNet start</dd>
      <dt>Pictures</dt><dd>1,000 held-out test pictures per test, the same pictures for every model</dd>
      <dt>Measures</dt><dd><b>Response in boxes</b>: share of the model's last-layer response that falls inside the labeled boxes (a model with no preference scores the box area). <b>Strongest response in a box</b>: share of pictures whose single strongest response point lies inside a labeled box. <b>Object vs empty</b> and <b>object vs bright empty</b>: a straight-line classifier on frozen features tells a crop around a labeled object from an empty crop of the same size (random, or the brightest of 50); 5-fold cross-validation by picture, 50 % = cannot tell.</dd></dl></div>
    <p class="note">${WIN_NOTE}</p>` +
    L.tests.map(t => {
      const T = TEST_NAME[t.test] || {name: t.test, what: ""};
      const hasProbe = t.lines.some(l => l.values.object_vs_empty_pct != null);
      const cs = hasProbe ? cols : cols.slice(0, 2);
      return `<h3 style="margin-top:16px">Test: ${esc(T.name)}</h3><p class="note">${esc(T.what)}; labeled boxes cover ${n1(t.box_area)} % of a picture on average.${hasProbe ? "" : " Object vs empty is not measured here: a chip holds one vehicle and little empty ground."}</p>
        <div class="tw"><table class="ftab"><thead><tr><th>Crops placed by</th><th class="num">Repeats</th>${cs.map(c => `<th class="num wrap">${esc(c.label)}</th>`).join("")}</tr></thead><tbody>${rowsHtml(t.lines, cs)}</tbody></table></div>`;
    }).join("") + `<p class="key">Source: ${esc(L.source)}</p>`;
}

function probes(d) {
  const P = d.probes;
  if (!P || !P.lines.length) { $("probes").innerHTML = ""; return; }
  const digits = {effective_rank: 0, feature_cosine_mean: 2}, lower = {feature_cosine_mean: true};
  const bad = P.checks.filter(c => !c.clean);
  $("probes").innerHTML = `<h2>5. Frozen-feature probes on SARDet-100K validation images</h2>
    <div class="box3"><dl><dt>Frozen model</dt><dd>SSL on SARDet-100K and on FAIR-CSAR (3 repeats each), and the ImageNet start</dd>
      <dt>Pictures</dt><dd>${P.pictures.toLocaleString("en-US")} SARDet-100K validation scenes; half train each straight-line probe, the other half score it</dd>
      <dt>Made by</dt><dd>the detection jobs, before detection fine-tuning starts (SARDet/shared/probes.py)</dd></dl></div>
    <p class="note">${WIN_NOTE} For mean pairwise cosine, lower is better, so green there means lower than random crops.</p>
    <div class="tw"><table class="ftab"><thead><tr><th>Crops placed by</th><th class="num">Repeats</th>${P.columns.map(c => `<th class="num wrap">${esc(c.label)}</th>`).join("")}</tr></thead><tbody>${rowsHtml(P.lines, P.columns, digits, lower)}</tbody></table></div>
    <p class="key">Source: ${esc(P.source)}. Model check: ${P.checks.length - bad.length} of ${P.checks.length} probe models are the clean SSL runs of the right crop style and repeat.</p>`;
}

function tldr(d) {
  if (!Object.keys(LIN).length) { $("tldr").innerHTML = ""; return; }
  const A = LT[0], t = d.looks && d.looks.tests.find(x => x.test === "atrnet");
  const pk = (ssl, s) => { const l = t && t.lines.find(x => x.ssl === ssl && x.style.startsWith(s)); return l ? r1(l.values.peak_in_box_pct).toFixed(1) : "–"; };
  $("tldr").innerHTML = `<div class="answer tl"><h2>TL;DR</h2>
    <p><b>What we tested and why.</b> The fine-tunes showed only small gains from placing DINO's crops. Fine-tuning retrains the whole network, so it could hide what SSL put into the model. Here the SSL models stay frozen and only a straight-line classifier is trained on top, with the same labeled and test images as the fine-tunes.</p>
    <p><b>What we found.</b></p><ul>
      <li><b>On the ATRNet-STAR test, after SSL on the scene datasets, placing the crops clearly helps the frozen model,</b> in all 3 repeats at every label amount for the brightness rule and the DINOSAR map. SSL on SARDet-100K, 10 % labels: brightness rule ${say(lin(A, "S", 2, "10pct"))}, DINOSAR map ${say(lin(A, "S", 4, "10pct"))}. SSL on FAIR-CSAR, 10 % labels: brightness rule ${say(lin(A, "F", 2, "10pct"))}. SARMAE helps less (SSL on SARDet-100K, 10 %: ${say(lin(A, "S", 3, "10pct"))}).</li>
      <li><b>Fine-tuning washes most of it out.</b> The same brightness-rule models after fine-tuning: ${say(fin(A, "S", 2, "10pct"))} with 10 % labels, ${say(fin(A, "S", 2, "1pct"))} with 1 %. Frozen, the gap grows with more labels; fine-tuned, it shrinks.</li>
      <li><b>Where the gain comes from, a likely part:</b> the frozen models from placed crops respond more on the vehicle. On ATRNet-STAR test chips, the strongest response falls inside the vehicle's box in ${pk("SARDet-100K", "brightness")} % (brightness rule) and ${pk("SARDet-100K", "DINOSAR")} % (DINOSAR map) of the pictures, against ${pk("SARDet-100K", "random")} % for random crops (SSL on SARDet-100K).</li>
      <li><b>No gain elsewhere.</b> After SSL on ATRNet-STAR itself, placement does not help the frozen model (SARMAE is lower in all 3 repeats at every label amount: 10 % ${say(lin(A, "V", 3, "10pct"))}). On the SARDet-100K and FAIR-CSAR chip tests, placed crops mostly tie with random crops or score slightly lower, frozen and fine-tuned, with a few small wins and losses in all 3 repeats either way (section 2 counts them).</li>
      <li>P6a and P6b hold, and there is no sign that the brightness rule mistakes bright empty ground for objects.</li></ul>
    <p><b>How good or bad for the story.</b> Better than the fine-tune report alone suggested. Placing crops on objects, found by a free brightness rule, makes a compact model's SSL features clearly better at telling 40 vehicle types apart when SSL runs on wide scenes that are mostly empty ground. This is measured without fine-tuning, in all 3 repeats, and the cheap rule matches the DINOSAR map and beats the large SARMAE model. The limits are just as clear: full fine-tuning erases most of it, it does not show on the two chip tests, and it does not help when the SSL images are already object-centered chips. A defensible claim is "placement improves frozen features for object-level transfer from scene datasets", not "placement improves fine-tuned accuracy".</p>
    <p><b>What is next.</b> Find out why the two chip tests do not benefit (their classes are coarse, and the context around the object may already separate them; not tested yet). Check whether a gentler fine-tune (lower learning rate for the backbone, or fewer epochs) keeps the frozen gain. Detection after SSL on ATRNet-STAR once /ihome has space.</p>
    <p class="key">Written 2026-12-07 from the scores above. The sentences are written by hand; every number in them is read from the data.</p></div>`;
}

(async () => {
  shell("frozen.html");
  const d = await (await fetch("findings/frozen.json", {cache: "no-store"})).json();
  await Promise.all(["classification", "chips", "fair_chips"].map(async n => { try { FT[n] = await load(n); } catch (e) { FT[n] = null; } }));
  const pc = d.probes ? d.probes.checks : [];
  $("clean").innerHTML = `Only the clean SSL runs (published DINO crops, December 2026) are used: ${d.clean_ssl_runs} finished SSL runs found. ` +
    (pc.length ? `<span class="${pc.every(c => c.clean) ? "ok" : "no"}">${pc.filter(c => c.clean).length} of ${pc.length}</span> probe models match one of them by file hash.` : "");
  linear(d); side(); looks(d); p6(d); probes(d); tldr(d);
  document.querySelectorAll("main.fd section").forEach(bindTips);
})();
