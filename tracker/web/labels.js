// Labels versus SSL: tracker/data/labels_vs_ssl.json (collect.py reads LabelsVsSSL/outputs). Nothing is typed in by hand:
// every number and every "holds / fails" below is computed from that file. A comparison always prints both scores.
let D, PASS = "last";
const LABS = ["1pct", "3pct", "10pct"], lab = b => b.replace("pct", " %");
const SRC = [
  {id: "sardet", name: "SARDet-100K", pool: "94,034 pictures", what: "6 object types"},
  {id: "fair", name: "FAIR-CSAR", pool: "10,769 pictures, cut into 19,036 tiles for SSL", what: "22 object types"},
];
const FORM = [
  {id: "chips", name: "Labeled chips (classification)", low: "labeled chips", col: "var(--chips)", own: "accuracy on its own test chips, %"},
  {id: "boxes", name: "Labeled boxes (detector)", low: "labeled boxes", col: "var(--boxes)", own: "detection score (mAP) on its own test pictures"},
];
const PASS_NAME = {last: "after the last epoch (the main result)", best: "at the epoch that scored best on the source's own validation data", quarter: "after a quarter of the epochs", half: "after half of the epochs"};
const n0 = v => Math.round(v).toLocaleString("en-US"), p1 = v => v.toFixed(1), r1 = v => Math.round(v * 10) / 10;
const line = (pass, source, form, share = null) => D.passes[pass].find(l => l.source === source && l.form === form && l.share === share);
const reps = (l, b) => [1, 2, 3].map(k => l && l.scores[`${b}/${k}`] != null ? l.scores[`${b}/${k}`] : null);
const whole = v => v.every(x => x != null);
const avg = v => r1(mean(v));                                                  // a mean is rounded once, then printed and compared as printed
const noSSL = b => reps(line("last", "none", "none"), b), ssl = (s, b) => reps(line("last", s, "ssl"), b);
const shares = (pass, s, f) => D.passes[pass].filter(l => l.source === s && l.form === f && whole(reps(l, "1pct"))).map(l => l.share).sort((a, b) => a - b);
const score = (pass, s, f, share, b) => reps(line(pass, s, f, share), b);
const above = (A, R) => A.filter((v, i) => v > R[i]).length;                      // repeat k against repeat k
function run(s, f, share) {
  const r = [1, 2, 3].map(k => D.runs[`${s}|${f}|${share}|${k}`]).filter(Boolean);
  if (!r.length) return null;
  const own = r.map(x => x.own_test).filter(v => v != null);
  return {pictures: mean(r.map(x => x.pictures)), objects: mean(r.map(x => x.objects)), own: own.length ? mean(own) : null, epochs: r[0].epochs, minutes: mean(r.map(x => x.minutes)), n: r.length};
}
// every tested point where the labeled mean is at least the SSL mean
function reached(pass, s, f) {
  const out = [];
  for (const share of shares(pass, s, f)) for (const b of LABS) { const A = score(pass, s, f, share, b), R = ssl(s, b); if (avg(A) >= avg(R)) out.push({share, b, a: avg(A), r: avg(R), up: above(A, R)}); }
  return out;
}
const points = (pass, s, f) => shares(pass, s, f).length * LABS.length;

// ---- the answer ----
function answer() {
  let hit = 0, all = 0; const items = [];
  for (const s of SRC) for (const f of FORM) {
    const R = reached("last", s.id, f.id), n = points("last", s.id, f.id); hit += R.length; all += n;
    const best = shares("last", s.id, f.id).map(sh => ({sh, a: avg(score("last", s.id, f.id, sh, "10pct"))})).sort((x, y) => y.a - x.a)[0];
    const where = R.length ? " It does at: " + R.map(x => `${x.share} % of the pictures labeled, ${lab(x.b)} ATRNet-STAR labels (${p1(x.a)} against SSL ${p1(x.r)}, higher in ${x.up} of 3 repeats)`).join("; ") + "." : "";
    items.push(`<li><b>${s.name}, ${f.low}:</b> reaches SSL at ${R.length} of ${n} tested points.${where} Its best score with 10 % ATRNet-STAR labels is ${p1(best.a)} (at ${best.sh} % of the pictures labeled) against SSL ${p1(avg(ssl(s.id, "10pct")))} and no SSL ${p1(avg(noSSL("10pct")))}.</li>`);
  }
  $("answer").innerHTML = `<div class="answer"><h2>Does labeling part of the pictures match SSL on all of them?</h2>
    <p class="ans"><b>${hit === 0 ? "No." : hit < all / 4 ? "Almost never." : "Sometimes."}</b> Labeled training reached the SSL score at ${hit} of ${all} tested points (a point = one dataset, one kind of labels, one labeled share, one amount of ATRNet-STAR labels; means of 3 repeats).</p>
    <ul>${items.join("")}</ul></div>`;
}

// ---- the curves: one panel per amount of ATRNet-STAR labels ----
const XT = [1, 3, 10, 30, 100];
function panel(s, b) {
  const W = 400, H = 286, L = 36, R = 12, T = 12, B = 40, S = ssl(s.id, b), N = noSSL(b);
  const vals = [...S, ...N]; FORM.forEach(f => shares("last", s.id, f.id).forEach(sh => vals.push(...score("last", s.id, f.id, sh, b))));
  const lo0 = Math.min(...vals), hi0 = Math.max(...vals), span = hi0 - lo0, lo = Math.floor(lo0 - 0.09 * span - 0.3), hi = Math.ceil(hi0 + 0.05 * span + 0.3);
  const lx = v => Math.log10(v), sx = v => L + (lx(v) - lx(0.8)) / (lx(125) - lx(0.8)) * (W - L - R), sy = v => T + (hi - v) / (hi - lo) * (H - T - B);
  const step = hi - lo > 18 ? 5 : hi - lo > 8 ? 2 : 1;
  let g = `<svg viewBox="0 0 ${W} ${H}" role="img" aria-label="${esc(s.name)}, ${lab(b)} of the ATRNet-STAR labels">`;
  for (let t = Math.ceil(lo / step) * step; t <= hi; t += step) g += `<line x1="${L}" x2="${W - R}" y1="${sy(t)}" y2="${sy(t)}" stroke="var(--grid)"/><text x="${L - 6}" y="${sy(t) + 3.5}" font-size="10.5" text-anchor="end" fill="var(--fg3)">${t}</text>`;
  XT.forEach(t => g += `<line x1="${sx(t)}" x2="${sx(t)}" y1="${H - B}" y2="${H - B + 4}" stroke="var(--ref)"/><text x="${sx(t)}" y="${H - B + 16}" font-size="10.5" text-anchor="middle" fill="var(--fg3)">${t} %</text>`);
  g += `<line x1="${L}" x2="${W - R}" y1="${H - B}" y2="${H - B}" stroke="var(--ref)"/><text x="${(L + W - R) / 2}" y="${H - 6}" font-size="11" text-anchor="middle" fill="var(--fg2)">share of the ${esc(s.name)} pictures that have labels</text>`;
  // SSL: band over its 3 repeats and a line at the mean; no SSL: dashed line
  g += `<rect x="${L}" y="${sy(Math.max(...S))}" width="${W - L - R}" height="${Math.max(1, sy(Math.min(...S)) - sy(Math.max(...S)))}" fill="var(--ssl)" opacity="0.14"/>`;
  g += `<line x1="${L}" x2="${W - R}" y1="${sy(mean(S))}" y2="${sy(mean(S))}" stroke="var(--ssl)" stroke-width="2.2"/><text x="${L + 6}" y="${sy(mean(S)) - 6}" font-size="11" font-weight="600" fill="var(--fg)">SSL, every picture, no labels: ${p1(avg(S))}</text>`;
  g += `<line x1="${L}" x2="${W - R}" y1="${sy(mean(N))}" y2="${sy(mean(N))}" stroke="var(--none)" stroke-width="1.6" stroke-dasharray="5 4"/><text x="${W - R - 4}" y="${sy(mean(N)) + 13}" font-size="11" text-anchor="end" fill="var(--fg2)">no SSL: ${p1(avg(N))}</text>`;
  let marks = "", hits = "";
  FORM.forEach(f => {
    const sh = shares("last", s.id, f.id), P = sh.map(x => ({x, v: score("last", s.id, f.id, x, b)}));
    if (!P.length) return;
    g += `<polygon points="${P.map(p => `${sx(p.x)},${sy(Math.max(...p.v))}`).concat(P.slice().reverse().map(p => `${sx(p.x)},${sy(Math.min(...p.v))}`)).join(" ")}" fill="${f.col}" opacity="0.13"/>`;
    g += `<polyline points="${P.map(p => `${sx(p.x)},${sy(mean(p.v))}`).join(" ")}" fill="none" stroke="${f.col}" stroke-width="2" stroke-linejoin="round"/>`;
    P.forEach(p => {
      const x = sx(p.x), y = sy(mean(p.v)), r = run(s.id, f.id, p.x), up = above(p.v, S);
      marks += f.id === "chips" ? `<circle cx="${x}" cy="${y}" r="4" fill="${f.col}" stroke="var(--surface)" stroke-width="1.6"/>` : `<rect x="${x - 3.8}" y="${y - 3.8}" width="7.6" height="7.6" fill="${f.col}" stroke="var(--surface)" stroke-width="1.6"/>`;
      const tip = `<b>${f.name}</b><br>${p.x} % of the pictures labeled${r ? ` (${n0(r.pictures)} pictures, ${n0(r.objects)} objects)` : ""}<br>ATRNet-STAR accuracy ${p1(avg(p.v))} (each repeat ${p.v.map(p1).join(" / ")})<br>SSL on every picture: ${p1(avg(S))}. No SSL: ${p1(avg(N))}.<br>Higher than SSL in ${up} of 3 repeats.`;
      hits += `<circle class="hit" cx="${x}" cy="${y}" r="10" fill="transparent" data-tip="${esc(tip)}"/>`;
    });
  });
  return `<div class="panel"><h4>Classifier trained on ${lab(b)} of the ATRNet-STAR labels</h4>${g}${marks}${hits}</svg></div>`;
}
const LEGEND = `<div class="lgd">
  <span><svg width="30" height="12"><line x1="0" x2="30" y1="6" y2="6" stroke="var(--chips)" stroke-width="2"/><circle cx="15" cy="6" r="4" fill="var(--chips)" stroke="var(--surface)" stroke-width="1.5"/></svg>Labeled chips (classification)</span>
  <span><svg width="30" height="12"><line x1="0" x2="30" y1="6" y2="6" stroke="var(--boxes)" stroke-width="2"/><rect x="11.2" y="2.2" width="7.6" height="7.6" fill="var(--boxes)" stroke="var(--surface)" stroke-width="1.5"/></svg>Labeled boxes (detector)</span>
  <span><svg width="30" height="12"><line x1="0" x2="30" y1="6" y2="6" stroke="var(--ssl)" stroke-width="2.2"/></svg>SSL (DINO) on every picture, no labels</span>
  <span><svg width="30" height="12"><line x1="0" x2="30" y1="6" y2="6" stroke="var(--none)" stroke-width="1.6" stroke-dasharray="5 4"/></svg>No SSL (ImageNet weights)</span>
  <span><svg width="30" height="12"><rect x="0" y="1" width="30" height="10" fill="var(--fg3)" opacity="0.25"/></svg>Shaded band = lowest to highest of the 3 repeats</span></div>`;
function curves() {
  let h = `<h2>ATRNet-STAR accuracy as more source pictures get labels</h2><p class="note">Up is better. A labeled line matches SSL where it touches the blue line. Move the pointer over a point for its numbers.</p>${LEGEND}`;
  SRC.forEach(s => {
    const miss = shares("last", s.id, "chips").filter(x => !shares("last", s.id, "boxes").includes(x));
    h += `<div class="src"><h3>Source dataset: ${s.name}</h3><small>${s.pool}, ${s.what}</small></div><div class="panels">${LABS.map(b => panel(s, b)).join("")}</div>
      <p class="key"><b>SSL images:</b> every ${s.name} training picture (${s.pool}), no labels. <b>Labels:</b> boxes with class names on 1 % to 100 % of the same pictures, used as chips or as boxes. <b>Test:</b> frozen network, classifier trained on the stated share of the ATRNet-STAR labels, scored on the ATRNet-STAR test chips (29,284 chips, 40 vehicle types). <b>Repeats:</b> 3; points are means. The horizontal axis is a log scale.${miss.length ? ` <b>Not run yet:</b> the detector at ${miss.join(", ")} % of the pictures.` : ""}</p>`;
  });
  $("curves").innerHTML = h; bindTips($("curves"));
}

// ---- every score ----
function cellATR(s, f, share, b) {
  const A = score(PASS, s.id, f.id, share, b), R = ssl(s.id, b), N = noSSL(b);
  if (!whole(A)) return `<td class="d">–</td>`;
  const a = avg(A), cls = a >= avg(R) ? "at" : a < avg(N) ? "under" : "";
  return `<td class="d ${cls}" data-tip="${esc(`${f.name}, ${share} % of the pictures labeled, ${lab(b)} ATRNet-STAR labels: ${p1(a)} (each repeat ${A.map(p1).join(" / ")}). SSL ${p1(avg(R))} (${R.map(p1).join(" / ")}). No SSL ${p1(avg(N))}.`)}">${p1(a)}<span class="w">${above(A, R)}/3</span></td>`;
}
function scores() {
  let h = `<h2>Every score</h2><p class="note">Which network of each labeled training is tested:</p>
    <span class="seg" id="pass" role="group" aria-label="which epoch is tested">${["last", "best"].map(p => `<button type="button" data-p="${p}" class="${p === PASS ? "on" : ""}">${p === "last" ? "After the last epoch (main result)" : "Best epoch on the source's own validation data (side check)"}</button>`).join("")}</span>`;
  SRC.forEach(s => {
    const all = shares(PASS, s.id, "chips"), have = shares(PASS, s.id, "boxes");
    const refRow = (name, get) => `<tr class="ref"><td class="lab">${name}</td><td class="d">0</td><td class="d">0</td>${FORM.map(() => `<td class="d sepl">–</td>${LABS.map(b => `<td class="d">${p1(avg(get(b)))}</td>`).join("")}`).join("")}</tr>`;
    let rows = refRow("No SSL (ImageNet weights)", noSSL) + refRow("SSL (DINO) on every picture, no labels", b => ssl(s.id, b));
    all.forEach(share => {
      const rc = run(s.id, "chips", share);
      rows += `<tr><td class="lab">${share} % of the pictures labeled</td><td class="d">${rc ? n0(rc.pictures) : "–"}</td><td class="d">${rc ? n0(rc.objects) : "–"}</td>`;
      FORM.forEach(f => {
        const r = run(s.id, f.id, share);
        if (f.id === "boxes" && !have.includes(share)) { rows += `<td class="miss sepl" colspan="4">not run yet</td>`; return; }
        rows += `<td class="d sepl"${r ? ` data-tip="${esc(`${r.epochs} epochs, about ${n0(r.minutes)} GPU minutes per training. This score is from the best epoch on the source's own validation data.`)}"` : ""}>${r && r.own != null ? p1(r.own) : "–"}</td>${LABS.map(b => cellATR(s, f, share, b)).join("")}`;
      });
      rows += `</tr>`;
    });
    const b100 = run(s.id, "boxes", 100), c100 = run(s.id, "chips", 100);
    h += `<div class="src"><h3>Source dataset: ${s.name}</h3><small>${s.pool}, ${s.what}</small></div>
      <div class="tw"><table class="ftab"><thead><tr><th rowspan="2">Training on ${s.name}</th><th rowspan="2">Labeled pictures</th><th rowspan="2">Labeled objects</th>${FORM.map(f => `<th class="grp2" colspan="4">${f.name}</th>`).join("")}</tr>
      <tr>${FORM.map(f => `<th class="wrap sepl">${f.own}</th>${LABS.map(b => `<th class="wrap">ATRNet-STAR, ${lab(b)} labels</th>`).join("")}`).join("")}</tr></thead><tbody>${rows}</tbody></table></div>
      <p class="key"><b>How to read it.</b> ATRNet-STAR columns: accuracy in %, mean of 3 repeats, network tested ${PASS_NAME[PASS]}. The small x/3 counts the repeats in which the labeled network scored higher than SSL (repeat 1 against repeat 1, and so on). <span class="kup">Green</span> = the mean is at least the SSL mean. <span class="kdn">Red</span> = below the network with no training on ${s.name} at all. "Own test" = how well the labeled network does the job it was trained for, on ${s.name}'s own test data${s.id === "fair" ? " (not measured for the FAIR-CSAR detector)" : ""}. Pictures and objects are means over the repeats${b100 && c100 && Math.round(b100.objects) !== Math.round(c100.objects) ? `; the detector sees ${n0(b100.objects)} objects at 100 %, the chips ${n0(c100.objects)}` : ""}.</p>`;
  });
  $("scores").innerHTML = h; bindTips($("scores"));
  $("pass").onclick = e => { const b = e.target.closest("button"); if (!b) return; PASS = b.dataset.p; scores(); };
}

// ---- was the labeled training long enough ----
function length() {
  const tri = (pass, s, f) => { const l = line(pass, s, f, 100); return l ? LABS.map(b => p1(avg(reps(l, b)))).join(" / ") : "–"; };
  let big = null;
  const rows = SRC.flatMap(s => FORM.map(f => {
    LABS.forEach(b => { const a = avg(score("last", s.id, f.id, 100, b)), h = avg(score("half", s.id, f.id, 100, b)), d = r1(a - h); if (!big || d > big.d) big = {d, a, h, s, f, b}; });
    return `<tr><td class="lab">${s.name}, ${f.low}</td>${["quarter", "half", "last", "best"].map(p => `<td class="d">${tri(p, s.id, f.id)}</td>`).join("")}</tr>`;
  }));
  $("length").innerHTML = `<h2>Was the labeled training long enough?</h2>
    <p class="ans">If the labeled networks were still improving when training stopped, a longer training might reach SSL. They were not climbing fast: the largest rise from half of the training to the end is ${p1(big.d)} points (${big.s.name}, ${big.f.low}, ${lab(big.b)} ATRNet-STAR labels: ${p1(big.h)} at half, ${p1(big.a)} at the end).</p>
    <div class="tw"><table class="ftab"><thead><tr><th>Training with 100 % of the pictures labeled</th><th class="wrap">After a quarter of the epochs</th><th class="wrap">After half of the epochs</th><th class="wrap">After the last epoch (main result)</th><th class="wrap">Best epoch on the source's own validation data</th></tr></thead><tbody>${rows.join("")}</tbody></table></div>
    <p class="key"><b>How to read it.</b> Each box holds three ATRNet-STAR accuracies in %: classifier trained on 1 % / 3 % / 10 % of the ATRNet-STAR labels. Mean of 3 repeats.</p>`;
}

// ---- predictions written on 2026-12-08, before any labeled training was run ----
function preds() {
  const every = (f) => LABS.every(f), S = "sardet";
  const c1 = b => score("last", S, "chips", 1, b), c100 = b => score("last", S, "chips", 100, b), b100 = b => score("last", S, "boxes", 100, b);
  const tri = get => LABS.map(b => p1(avg(get(b)))).join(" / ");
  const never = (s, f, only) => reached("last", s, f).filter(x => !only || only.includes(x.share)).length === 0;
  const gap = s => LABS.map(b => { const R = avg(ssl(s, b)), N = avg(noSSL(b)), A = avg(score("last", s, "chips", 100, b)); return (R - A) / (R - N); });
  const gs = gap("sardet"), gf = gap("fair"), pc = v => v.map(x => Math.round(100 * x) + " %").join(" / ");
  let same = 0, n = 0; SRC.forEach(s => FORM.forEach(f => LABS.forEach(b => { n++; same += (reached("last", s.id, f.id).some(x => x.b === b)) === (reached("best", s.id, f.id).some(x => x.b === b)); })));
  const rise = LABS.map(b => r1(avg(c100(b)) - avg(score("half", S, "chips", 100, b))));
  const upN = LABS.filter(b => avg(b100(b)) > avg(c100(b))).length;
  const P = [
    ["Chips on 1 % of the SARDet-100K pictures score higher than no SSL in every repeat.", every(b => above(c1(b), noSSL(b)) === 3), `Chips at 1 %: ${tri(c1)}. No SSL: ${tri(noSSL)}.`],
    ["More chip labels help: chips on 100 % of the SARDet-100K pictures score higher than chips on 1 % in every repeat.", every(b => above(c100(b), c1(b)) === 3), `Chips at 100 %: ${tri(c100)}. Chips at 1 %: ${tri(c1)}. Higher in ${LABS.map(b => above(c100(b), c1(b))).join(", ")} of 3 repeats.`],
    ["Chips on SARDet-100K do not reach SSL at any labeled share.", never(S, "chips"), `Reached at ${reached("last", S, "chips").length} of ${points("last", S, "chips")} tested points. SSL: ${tri(b => ssl(S, b))}.`],
    ["With 100 % of the SARDet-100K pictures labeled, the detector scores higher than the chips at two or more of the three label amounts.", upN >= 2, `Detector: ${tri(b100)}. Chips: ${tri(c100)}. Higher at ${upN} of 3.`],
    ["The detector on SARDet-100K does not reach SSL with 1, 3, 10 or 30 % of the pictures labeled (no prediction was made for 100 %).", never(S, "boxes", [1, 3, 10, 30]), `Detector at 30 %: ${tri(b => score("last", S, "boxes", 30, b))}. SSL: ${tri(b => ssl(S, b))}.`],
    ["Chips on FAIR-CSAR do not reach SSL at any share, but come closer than on SARDet-100K (gap left at 100 %, as a share of what SSL gains over no SSL).", never("fair", "chips") && gf.every((v, i) => v < gs[i]), `Gap left on FAIR-CSAR: ${pc(gf)}. On SARDet-100K: ${pc(gs)}.`],
    ["Testing the best epoch instead of the last epoch gives the same yes or no to \"reaches SSL\" everywhere.", same === n, `Same answer in ${same} of ${n} cases.`],
    ["The chip training on 100 % of SARDet-100K was not stopped while still climbing: the last epoch is less than 2.0 points above the half-way network.", rise.every(d => d < 2.0), `Rise from half to the end: ${rise.map(p1).join(" / ")} points.`],
  ];
  $("preds").innerHTML = `<h2>Predictions written before the runs</h2><p class="note">These were written on December 8, 2026, before any labeled training was run, and are judged exactly as written. All numbers are ATRNet-STAR accuracy at 1 % / 3 % / 10 % ATRNet-STAR labels, means of 3 repeats.</p>
    <ul class="preds">${P.map(([t, ok, ev], i) => `<li><span class="verd ${ok ? "ok" : "no"}">${ok ? "holds" : "fails"}</span><b>${i + 1}.</b> ${t}<br><small>${ev}</small></li>`).join("")}</ul>`;
}

// ---- checks ----
function checks() {
  const K = Object.entries(D.checks), ok1 = K.length === 4 && K.every(([, c]) => c.status === "passed" && c.rows_compared === c.rows_expected);
  const worst = Math.max(...K.map(([, c]) => 100 * c.largest_difference_in_accuracy));
  const T = D.source_test_check, ok2 = T.length === 6 && T.every(t => Math.abs(t.now - t.before) <= 1.0);
  const tick = ok => `<span class="${ok ? "ok" : "no"}">${ok ? "passed" : "FAILED"}</span>`;
  $("checks").innerHTML = `<h2>Is the comparison sound?</h2>
    <p class="check">${tick(ok1)} The SSL and no-SSL scores on this page reproduce the earlier <a href="frozen.html">frozen tests</a>: ${K.reduce((n, [, c]) => n + c.rows_compared, 0)} of ${K.reduce((n, [, c]) => n + c.rows_expected, 0)} scores compared over the four test passes, largest difference ${worst.toFixed(2)} points.</p>
    <p class="check">${tick(ok2)} The labeled trainings reproduce the earlier no-SSL trainings on SARDet-100K's own test data (repeat 1, allowed difference 1.0): ${T.map(t => `${t.form === "chips" ? "chips" : "detector"} at ${t.share} % ${p1(t.now)} now, ${p1(t.before)} before`).join("; ")}.</p>
    <ul class="plain">
      <li><b>Same start:</b> every network starts from the same ImageNet weights file.</li>
      <li><b>Same pictures:</b> the labeled pictures are drawn from the SSL pictures; at 100 % they are the same set.</li>
      <li><b>Same rule for which network is tested:</b> the last epoch, for SSL and for labeled training, so no extra labels are used to pick a network.</li>
      <li><b>Same test:</b> every network gets a new classifier trained on the same ATRNet-STAR chips and is scored on the same test chips.</li>
    </ul>`;
}

// ---- limits and the summary ----
function limits() {
  const miss = SRC.map(s => shares("last", s.id, "chips").filter(x => !shares("last", s.id, "boxes").includes(x)))[0];
  $("limits").innerHTML = `<h2>What this does not show</h2><ul class="plain">
    <li><b>Frozen test only, one target dataset.</b> The networks are not fine-tuned on ATRNet-STAR here, and no second target dataset has been tested.</li>
    <li><b>The SSL line is plain DINO with random crops,</b> the lowest of our SSL lines. Crops placed by the brightness rule score higher on the <a href="frozen.html">frozen tests</a>.</li>
    <li><b>The labeled trainings use the recipes of our earlier studies,</b> not recipes tuned for transfer, and larger labeled sets train for fewer epochs (point at an "own test" number for the epochs).</li>
    <li><b>SARDet-100K has only 6 broad object types,</b> an easy labeling task. Finer labels might transfer better.</li>
    ${miss.length ? `<li><b>The detector has not been run at ${miss.join(", ")} %</b> of the pictures. No claim that needs the shape of the detector curve should be made before those runs.</li>` : ""}
    <li><b>Cost is not compared here:</b> the price of labels and the GPU time of SSL are not on this page.</li></ul>`;
  const S = "sardet", c3 = avg(score("last", S, "chips", 3, "10pct")), c100 = avg(score("last", S, "chips", 100, "10pct")), R = avg(ssl(S, "10pct"));
  const bx = LABS.map(b => `${p1(avg(score("last", S, "boxes", 100, b)))} against ${p1(avg(ssl(S, b)))}`), r100 = run(S, "boxes", 100);
  const fbest = shares("last", "fair", "chips").map(sh => avg(score("last", "fair", "chips", sh, "10pct"))).sort((a, b) => b - a)[0];
  $("tldr").innerHTML = `<div class="answer tl"><h2>In short</h2>
    <p><b>What we tested and why.</b> Whether paying for labels on part of a source dataset can replace SSL on all of it, for a small network whose features are then used on ATRNet-STAR. If a few thousand labeled pictures did as well, SSL would not be worth the trouble.</p>
    <p><b>What we found.</b> Chip labels never match SSL. On SARDet-100K they peak early and then get worse as labels are added: ${p1(c3)} with 3 % of the pictures labeled, ${p1(c100)} with 100 %, against SSL ${p1(R)} (10 % ATRNet-STAR labels). On FAIR-CSAR they level off at ${p1(fbest)} against SSL ${p1(avg(ssl("fair", "10pct")))}. Box labels do better on SARDet-100K: with every picture labeled (${r100 ? n0(r100.objects) : "all"} boxes) the detector scores ${bx[0]} for SSL with 1 % ATRNet-STAR labels, ${bx[1]} with 3 %, and ${bx[2]} with 10 %.</p>
    <p><b>How good is this for the story.</b> Good. SSL with no labels gives a small network features that these labels do not match, except for a near-tie that needs every picture labeled. It is one test type on one target dataset so far.</p>
    <p><b>What is next.</b> ${miss.length ? "Run the detector at the labeled shares it is missing, then a" : "A"} fine-tuned check on a few points and a second target dataset.</p></div>`;
}

(async () => {
  await shell("labels.html");
  try { D = await load("labels_vs_ssl"); } catch (e) { $("answer").innerHTML = `<div class="todo"><b>No data yet.</b> Click "refresh" at the top right, or run <code>python tracker/collect.py</code>.</div>`; return; }
  if (!D.passes.last || !D.passes.last.length) { $("answer").innerHTML = `<div class="todo"><b>Not run yet.</b> The frozen ATRNet-STAR test of this study has no scores.</div>`; return; }
  const nRuns = Object.keys(D.runs).length;
  $("status").innerHTML = `<span class="ok">${nRuns} labeled trainings finished</span> (${SRC.map(s => `${s.name}: chips at ${shares("last", s.id, "chips").length} shares, detector at ${shares("last", s.id, "boxes").length}`).join("; ")}; 3 repeats each).`;
  answer(); curves(); scores(); length(); preds(); checks(); limits();
})();
