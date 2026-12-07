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

function linear(d) {
  const L = d.linear;
  if (!L || !L.rows || !L.rows.length) {
    $("lin").innerHTML = `<h2>1. Frozen classification accuracy</h2>
      <div class="box3"><dl><dt>Frozen model</dt><dd>each SSL model above, plus the ImageNet start (no SSL)</dd>
        <dt>Trained on top</dt><dd>only a straight-line classifier, on 1 %, 3 % or 10 % of the labels: the same labeled images the fine-tunes use</dd>
        <dt>Tests</dt><dd>ATRNet-STAR test chips (29,284), SARDet-100K chips (24,000), FAIR-CSAR chips (4,486): the same test images as the fine-tunes</dd></dl></div>
      <div class="todo"><b>Not run yet.</b> This is the frozen counterpart of every fine-tuned classification score. The script is <code>CropPlacement/analysis/frozen_probe.py</code>; it runs on CRC and its results will appear here.</div>`;
    return;
  }
  // rows: one per test x model x split x budget (frozen_probe.py, scores as fractions); mean over the repeats here
  const LIN_TEST = {atrnet: "ATRNet-STAR test chips (29,284), 40 vehicle types", sardet_chips: "SARDet-100K chips (24,000)", fair_chips: "FAIR-CSAR chips (4,486)"};
  const key = r => [r.test, r.ssl_images, r.crop_placement, r.budget].join("|");
  const agg = {};
  for (const r of L.rows) (agg[key(r)] ||= []).push(r);
  const tests = [...new Set(L.rows.map(r => r.test))], budgets = ["1pct", "3pct", "10pct"];
  const models = [...new Set(L.rows.map(r => `${r.ssl_images}|${r.crop_placement}`))];
  const f = (rs, c) => rs && rs.length ? 100 * mean(rs.map(r => +r[c])) : null;
  $("lin").innerHTML = `<h2>1. Frozen classification accuracy</h2>
    <div class="box3"><dl><dt>Frozen model</dt><dd>each SSL model, plus the ImageNet start (no SSL)</dd>
      <dt>Trained on top</dt><dd>only a straight-line classifier on the frozen features, with 1 %, 3 % or 10 % of the labels: the same labeled images as the fine-tunes; its strength setting is picked on the fine-tunes' validation images</dd>
      <dt>Test</dt><dd>the same test images as the fine-tunes</dd></dl></div>
    <p class="note">Each cell: accuracy / mean per class, in %, mean of the repeats (repeats in the last column).</p>` +
    tests.map(t => `<h3 style="margin-top:14px">Test: ${esc(LIN_TEST[t] || t)}</h3><div class="tw"><table class="ftab"><thead><tr><th>SSL images</th><th>Crops placed by</th>${budgets.map(b => `<th class="num">${bud(b)} labels</th>`).join("")}<th class="num">Repeats</th></tr></thead><tbody>` +
      models.map(m => { const [p, s] = m.split("|"); const n = (agg[[t, p, s, "1pct"].join("|")] || []).length;
        return `<tr class="${s === "-" || s.startsWith("random") ? "ref" : ""}"><td>${esc(p)}</td><td>${esc(s === "-" ? "ImageNet start" : s)}</td>` + budgets.map(b => { const rs = agg[[t, p, s, b].join("|")]; return `<td class="d">${n1(f(rs, "test_accuracy"))} / ${n1(f(rs, "test_mean_per_class_accuracy"))}</td>`; }).join("") + `<td class="d">${n}</td></tr>`; }).join("") +
      `</tbody></table></div>`).join("") + `<p class="key">Source: ${esc(L.source)}</p>`;
}

function looks(d) {
  const L = d.looks;
  if (!L) { $("looks").innerHTML = `<h2>2. What the frozen model looks at</h2><div class="todo">No results yet.</div>`; return; }
  const cols = L.columns;
  $("looks").innerHTML = `<h2>2. What the frozen model looks at, and whether it tells objects from empty ground</h2>
    <div class="box3"><dl><dt>Frozen model</dt><dd>each SSL model (3 repeats) and the ImageNet start; SSL on ATRNet-STAR not included yet</dd>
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
  $("probes").innerHTML = `<h2>3. Frozen-feature probes on SARDet-100K validation images</h2>
    <div class="box3"><dl><dt>Frozen model</dt><dd>SSL on SARDet-100K and on FAIR-CSAR (3 repeats each), and the ImageNet start</dd>
      <dt>Pictures</dt><dd>${P.pictures.toLocaleString("en-US")} SARDet-100K validation scenes; half train each straight-line probe, the other half score it</dd>
      <dt>Made by</dt><dd>the detection jobs, before detection fine-tuning starts (SARDet/shared/probes.py)</dd></dl></div>
    <p class="note">${WIN_NOTE} For mean pairwise cosine, lower is better, so green there means lower than random crops.</p>
    <div class="tw"><table class="ftab"><thead><tr><th>Crops placed by</th><th class="num">Repeats</th>${P.columns.map(c => `<th class="num wrap">${esc(c.label)}</th>`).join("")}</tr></thead><tbody>${rowsHtml(P.lines, P.columns, digits, lower)}</tbody></table></div>
    <p class="key">Source: ${esc(P.source)}. Model check: ${P.checks.length - bad.length} of ${P.checks.length} probe models are the clean SSL runs of the right crop style and repeat.</p>`;
}

(async () => {
  shell("frozen.html");
  const d = await (await fetch("findings/frozen.json", {cache: "no-store"})).json();
  const pc = d.probes ? d.probes.checks : [];
  $("clean").innerHTML = `Only the clean SSL runs (published DINO crops, December 2026) are used: ${d.clean_ssl_runs} finished SSL runs found. ` +
    (pc.length ? `<span class="${pc.every(c => c.clean) ? "ok" : "no"}">${pc.filter(c => c.clean).length} of ${pc.length}</span> probe models match one of them by file hash.` : "");
  linear(d); looks(d); probes(d);
})();
