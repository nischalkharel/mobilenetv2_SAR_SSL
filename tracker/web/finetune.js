// Fine-tune report: every clean run (published DINO, only the crop positions differ) after fine-tuning.
// Reads tracker/data/{classification,chips,fair_chips,detection,crops}.json (collect.py); no score is typed in by hand.
// A printed change is the difference of the two printed (rounded) scores, as on All results. "x/3" = in how many of the
// 3 repeats the first score is higher, each repeat compared with the same repeat (same labeled images) on the other side.
const DATA = {};
const TESTS = [
  {id: "atr", file: "classification", pre: "x", base: "x_cp_base", name: "ATRNet-STAR test", unit: "% correct", what: "40 vehicle types, 29,284 test chips", ds: "V"},
  {id: "sd", file: "chips", pre: "c", base: "c_base", name: "SARDet-100K chips test", unit: "mean per-class accuracy, %", what: "6 object types, 24,000 test chips", ds: "S"},
  {id: "fair", file: "fair_chips", pre: "f", base: "f_base", name: "FAIR-CSAR chips test", unit: "mean per-class accuracy, %", what: "22 object types, 4,486 test chips", ds: "F"},
  {id: "det", file: "detection", pre: "d", base: "d_base", name: "SARDet-100K detection", unit: "mAP, %", what: "find and label 6 object types, 11,613 test scenes", ds: "S"},
];
const POOLS = [{k: "V", name: "ATRNet-STAR", what: "about 65,000 vehicle chips"}, {k: "S", name: "SARDet-100K", what: "94,034 mixed scenes"}, {k: "F", name: "FAIR-CSAR", what: "19,036 1 m scene tiles"}];
const FINDERS = [[2, "Brightness rule"], [3, "SARMAE"], [4, "DINOSAR map"]];
const LAB = ["1pct", "3pct", "10pct"];
const r1 = v => Math.round(v * 10) / 10;
const sg = v => (v > 0.04 ? "+" : v < -0.04 ? "−" : "±") + Math.abs(v).toFixed(1);
const POOLNAME = Object.fromEntries(POOLS.map(p => [p.k, p.name]));

function get(file, id, b) {
  const m = DATA[file].methods.find(x => x.id === id);
  return [1, 2, 3].map(s => { const c = m && m.cells[`${b}/${s}`]; const v = c ? (file === "detection" ? c.map : c.acc) : null; return v == null ? null : file === "detection" ? 100 * v : v; });
}
// a against r on the same repeats; only complete (3-repeat) comparisons are returned
function cmp(file, a, r, b) {
  const A = get(file, a, b), R = get(file, r, b);
  if (A.some(v => v == null) || R.some(v => v == null)) return null;
  const am = r1(mean(A)), rm = r1(mean(R)), d = A.map((v, i) => v - R[i]);
  return {a: am, r: rm, diff: r1(am - rm), up: d.filter(x => x > 0).length, d};
}
const cls = c => c.up === 3 ? "up" : c.up === 0 ? "down" : "mix";
const each = c => c.d.map(v => sg(r1(v))).join(", ");
function cell(c, aName, rName, missing = "not run") {
  if (!c) return `<td class="cc none">${missing}</td>`;
  return `<td class="cc ${cls(c)}" data-tip="${esc(aName)} ${c.a.toFixed(1)}, ${esc(rName)} ${c.r.toFixed(1)}: change ${sg(c.diff)} points. Each repeat: ${each(c)}. Higher in ${c.up} of 3 repeats."><b>${sg(c.diff)}</b><span>${c.a.toFixed(1)} vs ${c.r.toFixed(1)}</span><i>${c.up}/3</i></td>`;
}
// one comparison as a sentence fragment: "26.1 vs 23.3 (+2.8, higher in 3 of 3 repeats)"
const say = c => c ? `${c.a.toFixed(1)} vs ${c.r.toFixed(1)} (${sg(c.diff)}, higher in ${c.up} of 3 repeats)` : "not run";
const place = (t, p, k, b) => cmp(t.file, `${t.pre}_cp_${p}${k}`, `${t.pre}_cp_${p}1`, b);
const plain = (t, p, b) => cmp(t.file, `${t.pre}_cp_${p}1`, t.base, b);
const T = id => TESTS.find(t => t.id === id);
const rowHead = (p, t, n) => `<th class="rh">${t.name}${p === t.ds ? ` <span class="same">same dataset</span>` : ""}<small>${t.unit}</small></th>`;
const KEY = `<p class="key"><b>How to read a box.</b> Big number = change in points (first score minus second). Small numbers = the two scores, mean of 3 repeats. x/3 = repeats in which the first is higher (each repeat compared with the same repeat). <span class="kup">green</span> = higher in all 3 repeats, <span class="kdn">red</span> = lower in all 3, gray = the repeats disagree. Hover a box for every repeat. "Same dataset" = SSL and test use the same dataset.</p>`;

function sSSL() {
  let n = 0, up = 0, dn = 0, rows = "";
  POOLS.forEach(p => {
    rows += `<tr class="grp"><td colspan="4">SSL on ${p.name} <small>${p.what}, no labels</small></td></tr>`;
    TESTS.forEach(t => {
      rows += `<tr>${rowHead(p.k, t)}` + LAB.map(b => { const c = plain(t, p.k, b); if (c) { n++; up += c.up === 3; dn += c.up === 0; }
        return cell(c, "plain DINO", "no SSL", t.id === "det" ? "detection not run yet (deferred)" : "not run"); }).join("") + `</tr>`;
    });
  });
  $("ssl").innerHTML = `<h2>1. Does SSL help at all? Plain DINO against no SSL</h2>
    <div class="box3"><dl><dt>First score</dt><dd>plain DINO (random crop positions, as published), SSL on the dataset named in the group, then fine-tuned</dd>
      <dt>Second score</dt><dd>no SSL: the ImageNet start fine-tuned with the same labeled images, settings and script</dd>
      <dt>Repeats</dt><dd>3 (each repeat has its own SSL seed and its own labeled images, shared by both sides)</dd></dl></div>
    <p class="ans">Plain DINO scores higher than no SSL in all 3 repeats in <b>${up} of ${n}</b> comparisons, and lower in all 3 in <b>${dn}</b>.</p>
    <div class="tw"><table class="rtab"><thead><tr><th>Test</th>${LAB.map(b => `<th class="num">${bud(b)} labels</th>`).join("")}</tr></thead><tbody>${rows}</tbody></table></div>${KEY}`;
}

function sTally() {
  let body = "";
  const all = {};
  FINDERS.forEach(([k, fn]) => {
    POOLS.forEach((p, i) => {
      const cs = TESTS.flatMap(t => LAB.map(b => place(t, p.k, k, b))).filter(Boolean);
      (all[k] ||= []).push(...cs);
      body += tallyRow(i === 0 ? `<td rowspan="4" class="fn">${fn}</td>` : "", `SSL on ${p.name}`, cs);
    });
    body += tallyRow("", "<b>All three</b>", all[k], "tot");
  });
  $("tally").innerHTML = `<h2>2. Does placing the crops help? The count</h2>
    <div class="box3"><dl><dt>First score</dt><dd>DINO with its crops placed by a crop finder (brightness rule, SARMAE or DINOSAR map), then fine-tuned</dd>
      <dt>Second score</dt><dd>plain DINO with random crop positions on the same SSL images, same crop sizes, same number of crops, same training length, then the same fine-tuning</dd>
      <dt>Counted over</dt><dd>every test and label amount below (${TESTS.length} tests × 3 label amounts; SSL on ATRNet-STAR has no detection yet)</dd></dl></div>
    <div class="tw"><table class="rtab tl"><thead><tr><th>Crop finder</th><th>SSL images</th><th class="num">Comparisons</th><th class="num">Higher in 3 of 3</th><th class="num">Lower in 3 of 3</th><th class="num">Repeats disagree</th><th class="num">Average change (points)</th></tr></thead><tbody>${body}</tbody></table></div>
    <p class="key">Average change = mean of the printed changes over the comparisons in that line. It mixes tests with different scales, so it only shows the direction.</p>`;
  return all;
}
function tallyRow(first, label, cs, extra = "") {
  const u = cs.filter(c => c.up === 3).length, d = cs.filter(c => c.up === 0).length, avg = cs.length ? mean(cs.map(c => c.diff)) : NaN;
  return `<tr class="${extra}">${first}<td>${label}</td><td class="d">${cs.length}</td><td class="d kup">${u}</td><td class="d kdn">${d}</td><td class="d">${cs.length - u - d}</td><td class="d">${Number.isNaN(avg) ? "–" : sg(r1(avg))}</td></tr>`;
}

function sPlace() {
  let rows = "";
  POOLS.forEach(p => {
    rows += `<tr class="grp"><td colspan="${1 + 3 * FINDERS.length}">SSL on ${p.name} <small>${p.what}, no labels</small></td></tr>`;
    TESTS.forEach(t => {
      rows += `<tr>${rowHead(p.k, t)}` + FINDERS.map(([k, fn]) => LAB.map(b => cell(place(t, p.k, k, b), fn, "random crops", t.id === "det" ? "deferred" : "not run")).join("")).join("") + `</tr>`;
    });
  });
  $("place").innerHTML = `<h2>3. Every comparison: each crop finder against random crops</h2>
    <p class="note">Same comparison as section 2, one box each. First score = the crop finder, second = random crops (plain DINO) on the same SSL images.</p>
    <div class="tw"><table class="rtab wide"><thead><tr><th rowspan="2">Test</th>${FINDERS.map(([, fn]) => `<th colspan="3" class="fh">${fn} vs random</th>`).join("")}</tr>
      <tr>${FINDERS.map(() => LAB.map(b => `<th class="num">${bud(b)}</th>`).join("")).join("")}</tr></thead><tbody>${rows}</tbody></table></div>${KEY}`;
}

// ---- predictions written on 2026-12-04, before these scores existed (CropPlacement/PREDICTIONS_2026-12-04*.md) ----
function srcGroup(id, b, names) {   // pooled share of chips right over a group of SARDet-100K sources, per repeat
  const m = DATA.chips.methods.find(x => x.id === id);
  return [1, 2, 3].map(s => { const c = m && m.cells[`${b}/${s}`]; if (!c || !c.per_source_n) return null;
    const n = names.reduce((a, k) => a + c.per_source_n[k], 0); return names.reduce((a, k) => a + c.per_source[k] * c.per_source_n[k], 0) / n; });
}
function sPred() {
  const A = T("atr"), v = k => place(A, "V", k, "1pct"), det = place(T("det"), "S", 2, "1pct");
  const BIG = ["HRSID", "Shipdataset", "MSAR", "SSDD"], SMALL = ["SADD", "SAR-AIRcraft", "SIVED", "OGSOD"];
  const grp = names => { const a = srcGroup("c_cp_S2", "1pct", names), r = srcGroup("c_cp_S1", "1pct", names); if (a.some(x => x == null) || r.some(x => x == null)) return null;
    const am = r1(mean(a)), rm = r1(mean(r)), d = a.map((x, i) => x - r[i]); return {a: am, r: rm, diff: r1(am - rm), up: d.filter(x => x > 0).length, d}; };
  const big = grp(BIG), small = grp(SMALL);
  const P = [
    ["P1 (main)", "SSL on ATRNet-STAR, ATRNet-STAR test, 1 % labels: the brightness rule beats random crops by less than +1.8 points, because ATRNet-STAR's random crops waste the fewest crops on empty ground of the three datasets.", v(2), c => c.diff < 1.8],
    ["P1b", "Same setting: the gain falls between +1.8 and +2.8 (the rival measure, share of crops on an object). P1 and P1b cannot both hold.", v(2), c => c.diff >= 1.8 && c.diff <= 2.8],
    ["P2", "Same setting with the DINOSAR map: less than +2.5 points.", v(4), c => c.diff < 2.5],
    ["P3", "Same setting with SARMAE: between −1.0 and +1.0 points.", v(3), c => c.diff >= -1.0 && c.diff <= 1.0],
    ["P4", "SARDet-100K detection, SSL on SARDet-100K, 1 % labels: the brightness rule scores at least as high as random crops.", det, c => c.diff >= 0],
  ];
  let h = P.map(([n, txt, c, ok]) => { const res = c ? ok(c) : null;
    return `<li><span class="verd ${res == null ? "wait" : res ? "ok" : "no"}">${res == null ? "not run" : res ? "holds" : "fails"}</span><b>${n}.</b> ${txt}<br><small>Result: ${say(c)}.</small></li>`; }).join("");
  const p5 = big && small ? big.diff > small.diff : null;
  h += `<li><span class="verd ${p5 == null ? "wait" : p5 ? "ok" : "no"}">${p5 == null ? "not run" : p5 ? "holds" : "fails"}</span><b>P5.</b> SARDet-100K chips test, SSL on SARDet-100K, 1 % labels: the brightness rule gains more over random crops on chips from the sources where it removes the most empty crops (HRSID, Shipdataset, MSAR, SSDD) than on chips from the sources where it removes the fewest (SADD, SAR-AIRcraft, SIVED, OGSOD). Score = share of that group's chips classified right.<br><small>Result: big-drop sources ${say(big)}; small-drop sources ${say(small)}.</small></li>`;
  h += `<li><span class="verd wait">later</span><b>P6.</b> What the frozen models look at (no fine-tuning). Judged on <a href="frozen.html">Frozen tests</a> once the frozen job is back.</li>`;
  $("pred").innerHTML = `<h2>4. Predictions written before these scores existed</h2>
    <p class="note">Written and committed on 2026-12-04, before any score from SSL on ATRNet-STAR or from detection existed (<code>CropPlacement/PREDICTIONS_2026-12-04*.md</code>). They are judged exactly as written. The idea behind them: placing crops should help more when random crops waste more of their training on empty ground.</p>
    <ul class="preds">${h}</ul>`;
  return {p5big: big, p5small: small};
}

function sShort(all) {
  const tot = TESTS.flatMap(t => POOLS.flatMap(p => LAB.map(b => plain(t, p.k, b)))).filter(Boolean);
  const line = ([k, fn]) => { const cs = all[k], u = cs.filter(c => c.up === 3).length, d = cs.filter(c => c.up === 0).length;
    return `<li><b>${fn}</b> vs random crops: higher in all 3 repeats in <b class="kup">${u}</b> of ${cs.length} comparisons, lower in all 3 in <b class="kdn">${d}</b>.</li>`; };
  $("short").innerHTML = `<div class="answer"><h2>Short answer</h2><ul>
    <li><b>SSL helps.</b> Plain DINO beats no SSL in all 3 repeats in <b class="kup">${tot.filter(c => c.up === 3).length}</b> of ${tot.length} comparisons and never loses in all 3 (${tot.filter(c => c.up === 0).length}).</li>
    ${FINDERS.map(line).join("")}
    <li><b>Placing the crops is a small, conditional effect</b>, not a general gain. Details and the plain-words summary are at the bottom.</li></ul></div>`;
}

function sTLDR(pr) {
  const A = T("atr"), D = T("det"), Fr = T("fair");
  $("tldr").innerHTML = `<div class="answer tl"><h2>TL;DR</h2>
    <p><b>What we tested and why.</b> Whether moving DINO's training crops onto likely objects (found without labels by the brightness rule, SARMAE or the DINOSAR map) teaches a compact MobileNetV2 better than DINO's random crops. Everything else is the published DINO recipe. SSL on three datasets, four tests, three label amounts, three repeats, all checked by <code>verify.py</code>.</p>
    <p><b>What we found.</b> SSL itself clearly helps (section 1), most on the ATRNet-STAR test after SSL on ATRNet-STAR: ${say(plain(A, "V", "1pct"))} with 1 % labels. Placing the crops helps only in some places:</p>
    <ul>
      <li>Clear gains: SSL on SARDet-100K, ATRNet-STAR test, 1 % labels: brightness rule ${say(place(A, "S", 2, "1pct"))}, DINOSAR map ${say(place(A, "S", 4, "1pct"))}. SSL on FAIR-CSAR, same test, 1 % labels: DINOSAR map ${say(place(A, "F", 4, "1pct"))}. SARDet-100K detection with the brightness rule at every label amount (10 %: ${say(place(D, "S", 2, "10pct"))}).</li>
      <li>Clear losses: SARMAE after SSL on ATRNet-STAR on its own test (1 %: ${say(place(A, "V", 3, "1pct"))}), and, after SSL on FAIR-CSAR, the FAIR-CSAR test itself, where all three crop finders score lower than random crops on average with 3 % and 10 % labels (10 %: brightness rule ${say(place(Fr, "F", 2, "10pct"))}, SARMAE ${say(place(Fr, "F", 3, "10pct"))}, DINOSAR map ${say(place(Fr, "F", 4, "10pct"))}).</li>
      <li>The gains shrink as labels grow. With 10 % labels on the ATRNet-STAR test, no crop finder beats random crops in all 3 repeats for any SSL dataset.</li>
      <li>The wasted-crops idea: P1 and P2 hold (ATRNet-STAR, whose random crops waste the least, gains the least on its own test at 1 %), but P3 fails (SARMAE is worse, not even) and P5 fails (inside SARDet-100K, the big-drop sources gain ${pr.p5big ? sg(pr.p5big.diff) : "–"} and the small-drop sources ${pr.p5small ? sg(pr.p5small.diff) : "–"}). P4 holds.</li>
    </ul>
    <p><b>How good or bad for the story.</b> "SSL helps compact models on SAR" is solid. "Placing crops on objects helps" is weak: a gain of 1 to 3 points that shows up mainly with few labels and when SSL and test use different datasets, plus a small gain in detection. It is not a general improvement, and SARMAE, the big learned model, is the worst finder. The wasted-crops idea orders the three datasets correctly for the brightness rule at 1 % labels, but fails inside SARDet-100K, so it is a hint, not a rule.</p>
    <p><b>What is next.</b> The frozen report when the frozen job finishes; detection for SSL on ATRNet-STAR once /ihome has 20 GB free; equal numbers of SSL images per dataset for a fair cross-dataset comparison; and, if the wasted-crops idea is kept, a test that changes the amount of empty ground on purpose.</p>
    <p class="key">Written 2026-12-07 from the scores above. The sentences are written by hand; every number in them is read from the data.</p></div>`;
}

(async () => {
  await shell("finetune.html");
  await Promise.all(["classification", "chips", "fair_chips", "detection", "crops"].map(async n => DATA[n] = await load(n)));
  const v = DATA.crops.verify;
  if (v) { const C = Object.values(v.checks), f = C.reduce((a, c) => a + c.fail, 0), p = C.reduce((a, c) => a + c.pass, 0), ft = Object.values(v.finetunes);
    $("clean").innerHTML = `Run check (<code>CropPlacement/verify.py</code>, ${esc(v.written.replace("T", " "))}): <span class="${f ? "no" : "ok"}">${f ? f + " checks failed" : `all ${C.length} kinds of check passed on every run (${p.toLocaleString("en-US")} passes)`}</span>. ${v.ssl_done} of ${v.ssl_total} SSL runs; ${ft.reduce((a, t) => a + t.done, 0)} of ${ft.reduce((a, t) => a + t.total, 0)} fine-tunes scored (detection after SSL on ATRNet-STAR is deferred). Details on <a href="results.html">All results</a>.`; }
  sSSL(); const all = sTally(); sPlace(); const pr = sPred(); sShort(all); sTLDR(pr);
  document.querySelectorAll("main.fd section").forEach(bindTips);
})();
