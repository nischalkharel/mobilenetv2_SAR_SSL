// Paper milestones: the study as the five points the paper will make, each with a 3 x 3 grid
// (SSL on ATRNet-STAR / SARDet-100K / FAIR-CSAR, tested on each of the three), close-ups and what is missing.
// Every number is a mean of 3 repetitions at 1 % labels unless a cell says otherwise; gains are "minus no SSL"
// on that test (no SSL: ATRNet-STAR 20.7 %, SARDet-100K chips 81.0 % mean per-class, FAIR-CSAR 24.9 % mean per-class; classification only, detection waits).
// Source: tracker/data/*.json and story_data.js.

const PILES = [
  {id: "atr", name: "ATRNet-STAR chips", what: "65,387 vehicle chips, 128 px", img: "plain/img/m_atr.jpg"},
  {id: "sd", name: "SARDet-100K scenes", what: "94,034 mixed scenes, 9 sources", img: "plain/img/m_sd.jpg"},
  {id: "fair", name: "FAIR-CSAR tiles", what: "19,036 tiles, 1 m, one satellite", img: "plain/img/m_fair.jpg"},
];
const TESTS = [
  {id: "atr", name: "ATRNet-STAR chip test", unit: "accuracy points", what: "40 vehicle types"},
  {id: "sd", name: "SARDet-100K chip test", unit: "mean per-class points", what: "6 classes, objects cut from test scenes"},
  {id: "fair", name: "FAIR-CSAR chip test", unit: "mean per-class points", what: "22 classes, objects cut from test scenes"},
];

// ---- grid data: cell[pile][test] = {bars: [{l, v, k, hatch}], gap: "what is missing", note} ----
const G_PLAIN = {
  atr: {atr: {bars: [{l: "DINO", v: 14.4, k: "dino"}, {l: "LeJEPA", v: 15.5, k: "lejepa"}, {l: "SparK", v: 3.9, k: "spark"}]},
        sd: {gap: "Queued on CRC (grid fill, 2026-11-29): the same DINO, LeJEPA and SparK backbones fine-tuned on SARDet-100K chips."},
        fair: {gap: "Queued on CRC (grid fill, 2026-11-29): the same backbones fine-tuned on FAIR-CSAR chips."}},
  sd: {atr: {bars: [{l: "DINO", v: -3.0, k: "dino"}, {l: "LeJEPA", v: -8.5, k: "lejepa"}, {l: "SparK", v: 1.9, k: "spark"}]},
       sd: {bars: [{l: "DINO", v: 1.3, k: "dino"}, {l: "LeJEPA", v: 0.3, k: "lejepa"}, {l: "SparK", v: 1.4, k: "spark"}], note: "test near its ceiling (no SSL 81 %); all within 1.5 points"},
       fair: {bars: [{l: "DINO", v: -2.2, k: "dino"}], gap: "LeJEPA and SparK: queued on CRC (grid fill, 2026-11-29) (fine-tunes only)."}},
  fair: {atr: {bars: [{l: "DINO", v: 1.8, k: "dino"}], gap: "LeJEPA and SparK on FAIR-CSAR: queued on CRC (grid fill, 2026-11-29) (SSL about a day, then fine-tunes)."},
         sd: {bars: [{l: "DINO", v: 0.1, k: "dino"}], gap: "LeJEPA and SparK on FAIR-CSAR: queued on CRC (grid fill, 2026-11-29)."},
         fair: {bars: [{l: "DINO", v: 2.4, k: "dino"}], gap: "LeJEPA and SparK on FAIR-CSAR: queued on CRC (grid fill, 2026-11-29)."}},
};
const G_OBJ = {
  atr: {atr: {bars: [{l: "DINO", v: 13.3, k: "dino"}, {l: "object windows", v: 11.3, k: "region"}, {l: "control", v: 9.4, k: "region", hatch: true}], note: "on chips, object windows are 2 points below DINO"},
        sd: {gap: "Queued on CRC (grid fill, 2026-11-29): fine-tunes of the existing backbones."}, fair: {gap: "Queued on CRC (grid fill, 2026-11-29): fine-tunes of the existing backbones."}},
  sd: {atr: {bars: [{l: "DINO", v: -3.0, k: "dino"}, {l: "object windows", v: 6.4, k: "region"}, {l: "control", v: 0.2, k: "region", hatch: true}]},
       sd: {bars: [{l: "DINO", v: 1.3, k: "dino"}, {l: "object windows", v: 1.5, k: "region"}, {l: "control", v: -0.5, k: "region", hatch: true}], note: "test near its ceiling (no SSL 81 %)"},
       fair: {bars: [{l: "DINO", v: -2.2, k: "dino"}, {l: "object windows", v: 1.7, k: "region"}, {l: "control", v: 0.9, k: "region", hatch: true}]}},
  fair: {atr: {bars: [{l: "DINO", v: 1.8, k: "dino"}, {l: "object windows", v: 6.1, k: "region"}, {l: "control", v: 3.2, k: "region", hatch: true}]},
         sd: {bars: [{l: "DINO", v: 0.1, k: "dino"}, {l: "object windows", v: 1.5, k: "region"}, {l: "control", v: 1.0, k: "region", hatch: true}]},
         fair: {bars: [{l: "DINO", v: 2.4, k: "dino"}, {l: "object windows", v: 3.7, k: "region"}, {l: "control", v: 3.9, k: "region", hatch: true}]}},
};
const F = (rule, sarmae, map, cr, cs, cm) => [
  {l: "brightness rule", v: rule, k: "region"}, {l: "its control", v: cr, k: "region", hatch: true},
  {l: "SARMAE", v: sarmae, k: "scale"}, {l: "its control", v: cs, k: "scale", hatch: true},
  {l: "DINOSAR map", v: map, k: "spark"}, {l: "its control", v: cm, k: "spark", hatch: true}].filter(b => b.v != null);
const G_FIND = {
  atr: {atr: {gap: "Queued on CRC (grid fill, 2026-11-29): both finders and their controls on the ATRNet-STAR chips (12 SSL runs of about 6 GPU-hours), then fine-tunes."},
        sd: {gap: "Queued on CRC (grid fill, 2026-11-29): same runs, then SARDet-100K chip fine-tunes."}, fair: {gap: "Queued on CRC (grid fill, 2026-11-29): same runs, then FAIR-CSAR chip fine-tunes."}},
  sd: {atr: {bars: F(6.5, 4.6, 5.9, 0.2, -2.3, -0.6)},
       sd: {bars: F(1.5, 1.1, 0.8, -0.5, -0.6, 0.9), note: "test near its ceiling (no SSL 81 %)"},
       fair: {gap: "Queued on CRC (grid fill, 2026-11-29): fine-tunes of the existing backbones."}},
  fair: {atr: {bars: F(6.1, 5.7, 6.9, 3.2, 2.3, 2.8)},
         sd: {bars: F(1.5, 0.0, -0.4, 1.0, 0.5, -0.3)},
         fair: {bars: F(3.7, 3.6, 4.0, 3.9, 0.1, 1.4)}},
};

function divBars(bars, max) {
  const w = v => Math.min(50, 50 * Math.abs(v) / max);
  return `<div class="dbars">${bars.map(b => `<div class="db"><span class="dl">${esc(b.l)}</span><span class="dt"><i class="z"></i><span class="df k-${b.k}${b.hatch ? " hatch" : ""}" style="${b.v >= 0 ? `left:50%;width:${w(b.v)}%` : `right:50%;width:${w(b.v)}%`}"></span></span><b class="dv ${b.v < 0 ? "neg" : ""}">${b.v > 0 ? "+" : b.v < 0 ? "−" : ""}${Math.abs(b.v).toFixed(1)}</b></div>`).join("")}</div>`;
}
function gridHTML(G, max, caption) {
  const head = `<div class="gh corner"><span>SSL practice on ↓</span><span>tested on →</span></div>` + TESTS.map(t => `<div class="gh"><b>${esc(t.name)}</b><small>${esc(t.what)}</small></div>`).join("");
  const rows = PILES.map(p => `<div class="gr"><img src="${esc(p.img)}" alt="${esc(p.name)}" data-zoom="${esc(p.img)}"><b>${esc(p.name)}</b><small>${esc(p.what)}</small></div>` +
    TESTS.map(t => { const c = G[p.id][t.id] || {}; const diag = p.id === t.id;
      return `<div class="gc${diag ? " diag" : ""}${c.bars ? "" : " empty"}">${diag ? `<span class="tag">same dataset</span>` : ""}${c.bars ? divBars(c.bars, max) : ""}${c.note ? `<p class="cn">${esc(c.note)}</p>` : ""}${c.gap ? `<p class="gap${/queued on CRC/i.test(c.gap) ? " queued" : ""}"><b>${/queued on CRC/i.test(c.gap) ? "Queued" : "Missing"}</b>${esc(c.gap)}</p>` : ""}</div>`; }).join("")).join("");
  return `<div class="gridwrap"><div class="grid3" role="table" aria-label="${esc(caption)}">${head}${rows}</div></div>`;
}
const gridKey = (extra) => `<div class="pkey"><span><b>Each bar</b>gain over no SSL on that test, at 1 % labels, mean of 3 repetitions${extra ? "; " + esc(extra) : ""}</span><span><b>Units</b>accuracy points (ATRNet-STAR), mean per-class points (SARDet-100K chips, FAIR-CSAR chips)</span><span><b>No SSL</b>20.7 % / 81.0 % / 24.9 %</span><span><b>Tests</b>classification only; detection waits for the detection study</span><span><b>Labels</b>1 % of each test dataset's labeled training set</span></div>`;
const ideaHTML = (t, kind) => `<div class="callout ${kind}"><b>${kind === "gap" ? "Missing" : kind === "idea" ? "Idea" : "Note"}</b><p>${t}</p></div>`;

const MILESTONES = [
  {
    id: "m1", n: 1, title: "SSL helps a small network on radar pictures",
    status: "known", statusText: "Done, not new",
    q: "Does self-supervised practice on unlabeled radar pictures help MobileNetV2 when labels are scarce?",
    verdict: "yes", answer: "Yes on every dataset when the practice pictures match the test, by very different amounts.",
    charts: [
      {title: "ATRNet-STAR chip test, 1 % labels (% correct), SSL on its own chips", max: 40, ref: 20.7, rows: [
        {l: "no SSL", v: 20.7, k: "base"}, {l: "SparK", v: 24.7, k: "spark"}, {l: "DINO", v: 35.1, k: "dino"}, {l: "LeJEPA", v: 36.2, k: "lejepa"}]},
      {title: "FAIR-CSAR chip test, 1 % labels (mean per-class %), SSL on its own tiles (500 passes)", max: 40, ref: 24.9, refLabel: "no SSL (24.9)", rows: [
        {l: "no SSL", v: 24.9, k: "base"}, {l: "DINO", v: 27.3, k: "dino"}]},
      {title: "SARDet-100K chip test, 1 % labels (mean per-class %), SSL on its own scenes", max: 90, ref: 81.0, refLabel: "no SSL (81.0)", rows: [
        {l: "no SSL", v: 81.0, k: "base"}, {l: "LeJEPA", v: 81.3, k: "lejepa"}, {l: "DINO", v: 82.2, k: "dino"}, {l: "SparK", v: 82.4, k: "spark"}]},
    ],
    key: {ssl: "each dataset's own unlabeled pictures", ft: "1 % of that dataset's labels", test: "that dataset's official test", reps: "3 (mean shown)"},
    pics: [{src: "plain/img/q1_chip_looks.jpg", cap: "Why it helps on chips: after practice the network's strongest response sits on the vehicle (87 % of test chips, against 47 % for the ImageNet start)."}],
    bullets: [
      "Big on ATRNet-STAR (+14 to +16 points), modest on FAIR-CSAR (+2.4, and only after 500 passes), tiny on the SARDet-100K chip test (+0.3 to +1.4, on a test where no SSL already gets 81 %).",
      "Other groups have shown this with larger networks, so on its own it is the baseline, not the contribution. What is new is the compact network with 1 / 3 / 10 % label curves on three radar datasets.",
    ],
    callouts: [["gap", "LeJEPA and SparK were never trained on FAIR-CSAR, so the FAIR-CSAR line has only DINO."]],
  },
  {
    id: "m2", n: 2, title: "Same dataset against another dataset: the 3 x 3 grid",
    status: "partly", statusText: "7 of 9 cells, rest queued",
    q: "Does practicing on one radar dataset help on another?",
    verdict: "partly", answer: "It depends on the source: SARDet-100K hurts both other tests, FAIR-CSAR helps ATRNet-STAR.",
    grid: G_PLAIN, gridMax: 16, gridExtra: "",
    surprise: "The biggest, most varied archive (SARDet-100K, 94,034 scenes) is the worst source: DINO and LeJEPA land below no SSL on both chip tests. The smaller, single-satellite FAIR-CSAR helps.",
    pics: [{src: "plain/img/q10_archives.jpg", cap: "The two scene archives. SARDet-100K mixes nine collections (0.1 to 25 m per pixel, much near-empty sea, three quarters of its pictures enlarged from 256 px); FAIR-CSAR is one satellite at 1 m."}],
    bullets: [
      "Diagonal (same dataset): always positive, though small on the SARDet-100K chip test (near its ceiling).",
      "SARDet-100K row: negative on both chip tests for DINO and LeJEPA; only SparK survives (+1.9 on ATRNet-STAR).",
      "FAIR-CSAR row: positive on ATRNet-STAR (+1.8), so scene archives are not bad sources in general.",
      "What about SARDet-100K causes the loss is open: picking its busier, emptier, land or sea halves changes nothing (all 15.6 to 17.4 against 20.7).",
    ],
    callouts: [
      ["gap", "Queued on CRC (2026-11-29): the ATRNet-STAR row off the diagonal (fine-tunes only) and LeJEPA / SparK on FAIR-CSAR (SSL runs, about a day). After that every cell holds DINO, LeJEPA and SparK."],
      ["gap", "The SARDet-100K column is weak evidence: its chip test is near its ceiling (81 % with no SSL), so every method lands within about 2 points. A harder SARDet-100K classification test (fewer labels, or only the hard classes) would separate methods better."],
      ["gap", "The piles differ in size and passes (94,034 scenes x 100 passes against 19,036 tiles x 500), so 'which archive' is not yet size-controlled."],
    ],
  },
  {
    id: "m3", n: 3, title: "The same grid with object windows",
    status: "partly", statusText: "7 of 9 cells, rest queued",
    q: "Does cutting the practice windows around bright things fix cross-dataset practice?",
    verdict: "yes", answer: "Yes across datasets; on the same dataset placement adds little over random windows of the same sizes.",
    grid: G_OBJ, gridMax: 16, gridExtra: "striped = control: windows of the same sizes at random spots",
    surprise: "A clean pattern none of us predicted: placement beats random only when the practice pictures and the test differ (+6.3 SARDet-100K to ATRNet-STAR, +2.9 FAIR-CSAR to ATRNet-STAR). On the same dataset placement adds little: on FAIR-CSAR chips random windows do just as well (+3.9 against +3.7); on the SARDet-100K chip test object windows lead their control by 2 points, but that test sits near its ceiling. On ATRNet-STAR chips the windows hurt.",
    pics: [{src: "plain/img/q4_windows.jpg", cap: "What changes: plain DINO cuts windows at random spots (left); object windows are cut around bright blobs found with no labels (right)."},
           {src: "plain/img/q4_fix_looks.jpg", cap: "Practiced on SARDet-100K scenes, then shown ATRNet-STAR chips: with object windows the strongest response is back on the vehicle (56 to 62 % of chips, against 18 % for DINO)."}],
    bullets: [
      "Two levers: smaller windows help on every test (the control is above DINO almost everywhere); placing them on bright things helps further only across datasets.",
      "Object windows rescue the worst source: from SARDet-100K, +6.4 on ATRNet-STAR and +1.7 on FAIR-CSAR, where DINO was negative.",
      "On a pile that is already chips (ATRNet-STAR) the windows only cut away context.",
    ],
    callouts: [
      ["gap", "Queued on CRC (2026-11-29): the ATRNet-STAR row off the diagonal (fine-tunes of the existing backbones)."],
      ["idea", "Write the paper's method claim as this pattern: placement on bright structure matters when transferring across datasets, window size matters everywhere. It is narrower than 'object windows help', and every cell supports it."],
    ],
  },
  {
    id: "m4", n: 4, title: "Better finders for the windows",
    status: "partly", statusText: "5 of 9 cells, rest queued",
    q: "Does a smarter object finder (SARMAE, DINOSAR's map) give better windows than the brightness rule?",
    verdict: "no", answer: "No. All three land within about 2 points (SARMAE slightly below); each beats its own random control where placement matters.",
    grid: G_FIND, gridMax: 8, gridExtra: "each finder next to its own size-matched random control (striped)",
    pics: [{src: "plain/img/m_finders_airport.jpg", cap: "An airport: the smart finders box the aircraft; the rule also boxes buildings and clutter."},
           {src: "plain/img/q11_finders.jpg", cap: "A noisy sea scene: the rule fires on speckle; SARMAE and the DINOSAR map mostly box only the ship."}],
    puzzle: true,
    bullets: [
      "SARDet-100K to ATRNet-STAR: rule +6.5, DINOSAR map +5.9, SARMAE +4.6, all far above their controls (+0.2, −0.6, −2.3).",
      "FAIR-CSAR to ATRNet-STAR: +6.1 / +6.9 / +5.7, again above controls (+2.3 to +3.2).",
      "FAIR-CSAR to FAIR-CSAR: all three tie each other and the rule's control (same-dataset, as in milestone 3).",
      "SARDet-100K chip test: all within 1.5 points of each other and of no SSL from either pile (test near its ceiling).",
    ],
    callouts: [
      ["gap", "No oracle finder (windows on the true annotated boxes) and no 'bright but not object' finder were run. These two are the direct test of the puzzle below."],
      ["gap", "Queued on CRC (2026-11-29): both finders and their controls on the ATRNet-STAR chips (new SSL runs), and SARDet-100K finders on FAIR-CSAR chips (fine-tunes only)."],
    ],
  },
];

// ---- milestone 4's puzzle: why does a rule that also boxes speckle tie the precise finders? ----
const WIN_ROWS = [   // RegionSSL/window_content.py on 300 annotated SARDet-100K scenes, 5,400 wide training windows per method
  ["ATRNet-STAR accuracy, 1 % labels", ["27.2", "20.9", "25.3", "18.4", "26.6", "20.1"], true],
  ["finder boxes on an object (counting every box, the old figure)", ["7 %", "–", "13 %", "–", "24 %", "–"]],
  ["regions training actually draws that sit on an object", ["37 %", "4 %", "18 %", "4 %", "47 %", "4 %"]],
  ["training windows holding an object", ["47 %", "26 %", "15 %", "4 %", "51 %", "13 %"]],
  ["training windows with bright structure", ["47 %", "11 %", "34 %", "12 %", "80 %", "14 %"]],
  ["near-empty training windows", ["9 %", "33 %", "24 %", "46 %", "2 %", "38 %"]],
  ["plain background (no object, no bright structure)", ["39 %", "68 %", "64 %", "87 %", "16 %", "78 %"]],
];
const PUZZLE_HTML = `<div class="puzzle">
  <h3>The puzzle: the rule boxes speckle everywhere, so why does it tie the precise finders, and why do random windows not?</h3>
  <div class="ans v-explains"><span class="chip">Mostly explained</span><span>Count the windows training actually cuts, not the boxes a finder draws.</span></div>
  <ol class="pz">
    <li><b>The boxes in the pictures are not what training sees.</b> Training ignores regions under 12 pixels and draws only 3 regions per picture, favoring big ones (weight = square root of the area). Most of the rule's speckle boxes are tiny and crowded into a few noisy scenes (37 % of all its boxes sit in the 10 % most crowded scenes), so they win few draws.</li>
    <li><b>Counted that way, the rule is not imprecise.</b> The regions training draws from the rule sit on a real object 37 % of the time (counting every box said 7 %). For the DINOSAR map it is 47 %; for SARMAE only 18 %. SARMAE is the least precise finder in practice: its boxes are tiny, so its windows stay at the 48-pixel floor and rarely hold a whole object.</li>
    <li><b>What every finder has and random windows lack: no empty background.</b> Finder windows land on bright scatterers and are rarely near-empty (2 to 24 %). Random windows of the same sizes are near-empty 33 to 46 % of the time and plain background 68 to 87 % of the time.</li>
    <li><b>Past that bar, more object content buys nothing we can measure.</b> The share of windows holding an object varies three-fold across finders (15 to 51 %), yet accuracy stays within noise (25.3 to 27.2), and each finder beats its own control by about 6 to 7 points. It looks like a threshold: get the windows off empty background onto compact bright structure, object or not.</li>
    <li><b>FAIR-CSAR agrees.</b> There the finder windows hold annotated objects barely more often than random ones (3 to 10 % against 2 to 8 %), but they are near-empty far less often, and placement still adds about 3 points on ATRNet-STAR.</li>
  </ol>
  <div class="tablewrap"><table class="ntable wtable"><thead><tr><th>Measured on 300 SARDet-100K scenes</th><th>rule</th><th>its control</th><th>SARMAE</th><th>its control</th><th>DINOSAR map</th><th>its control</th></tr></thead><tbody>
  ${WIN_ROWS.map(([l, v, bold]) => `<tr><td>${esc(l)}</td>${v.map(x => `<td>${bold ? `<b>${x}</b>` : x}</td>`).join("")}</tr>`).join("")}
  </tbody></table></div>
  <div class="pkey"><span><b>Windows</b>the wide (object-global) views training cuts, replayed with the real sampling code and seeds 0 to 2, no training (5,400 per method)</span><span><b>Object</b>an annotated SARDet-100K box (labels read only to measure)</span><span><b>Control</b>windows of the finder's sizes at random spots</span><span><b>Accuracy row</b>SSL on SARDet-100K, 1 % ATRNet-STAR labels, mean of 3 repetitions</span></div>
  ${picHTML({src: "plain/img/m_windows_ship.jpg", cap: "One ship-at-sea scene: the 30 wide windows training really cuts (orange = holds the ship, pink = does not). The rule and the DINOSAR map put all 30 on the ship; SARMAE puts 10; the random controls put 0 to 4 and spend the rest on empty sea."})}
  <p class="pzc"><b>Careful with "tie":</b> checked repetition by repetition, SARMAE is slightly but consistently below the rule at 1 % labels (−1.7, −2.6, −1.4 points), which fits its lower object content; the DINOSAR map is within noise of the rule.</p>
  ${ideaHTML("These numbers are correlations: object content, bright content and not-empty rise together. Also, 'no annotated object' is not the same as speckle: SARDet-100K labels only six classes, and finders box real unlabeled structures (see the airport above). The direct test is the placement ladder: an <b>oracle finder</b> (windows on the annotated boxes), a <b>bright-but-not-object finder</b> (the rule's regions away from every annotated box), and <b>random windows that are never empty</b>. If all three tie the rule, the claim becomes 'avoid empty views'. About 70 GPU-hours. Script and numbers: <code>RegionSSL/window_content.py</code>, <code>research_notes/milestones_2026-11-28/finder_windows.md</code>.", "idea")}
</div>`;


// ---- milestone 5: novelty against current research (research agent, 2026-11-28; two links spot-checked) ----
const NOVELTY_ROWS = [
  ["SARDet-100K scenes make a compact network worse than no SSL, FAIR-CSAR scenes make it better; no part of SARDet-100K fixes it", "new", "New in SAR", "Optical precedent: DINO-type methods degrade on scene-centric data (__A__, CVPR 2025; __B__). DINOSAR compares two SAR archives, but both help.", "The first SAR case where the same recipe flips sign between two archives, and the subset tests (dense, sparse, land, sea, random half)."],
  ["SparK (masked filling-in) is the one method that survives scene practice", "partly", "Partly known", "__A__ finds MAE is not hurt by scene data; __B__ finds masked methods robust to the data type.", "The SAR confirmation, on two chip tests."],
  ["Cutting views around bright regions and dropping whole-scene views repairs the transfer", "known", "Idea published", "DINOSAR (Nov 2026, __D__) published content-aware crops for SAR SSL, with no size-matched control.", "The size-matched random control (+6.3 over it), dropping the scene views, the repair of a below-no-SSL result, and the scope: it matters across datasets, not within."],
  ["A big radar model (SARMAE) or DINOSAR's map as window finder is no better than a brightness rule", "new", "New", "Nobody else uses a foundation model to choose another model's training windows.", "The precision puzzle: finders two to four times more precise give no extra accuracy (word it as 'no better', since SARMAE is slightly worse)."],
  ["Same-dataset SSL beats cross-dataset SSL (the 3 x 3 grid)", "known", "Expected", "The direction is what everyone assumes.", "Use the grid as the frame and results table, not as a claim."],
  ["DINO's running average kept per recording condition (+5.7 at 1 % on ATRNet-STAR)", "new", "New mechanism", "Metadata-aware SSL exists in optical work (SeCo, GASSL); SARFormer feeds acquisition parameters to the model; nobody conditions DINO's centering on them.", "Needs more repetitions of its controls (only one so far), and it needs the viewing angle."],
  ["A compact CNN (MobileNetV2) with 1 / 3 / 10 % label curves on three SAR datasets", "new", "New setting", "Closest: SparK on a 27.8 M ConvNeXt for Sentinel-1 land cover (__C__), with no ImageNet baseline or label curves.", "The compact-model angle and its CPU cost, once a foundation-model comparison is added."],
];
const NOV_LINKS = {"__A__": "<a href=\"https://arxiv.org/abs/2503.06960\" target=\"_blank\" rel=\"noopener\">arXiv 2503.06960 ↗</a>", "__B__": "<a href=\"https://arxiv.org/abs/2112.10740\" target=\"_blank\" rel=\"noopener\">arXiv 2112.10740 ↗</a>", "__C__": "<a href=\"https://arxiv.org/abs/2610.21993\" target=\"_blank\" rel=\"noopener\">arXiv 2610.21993 ↗</a>", "__D__": "<a href=\"https://github.com/kenanking/DINOSAR\" target=\"_blank\" rel=\"noopener\">code and results ↗</a>"};
const linkify = t => esc(t).replace(/__[A-D]__/g, k => NOV_LINKS[k]);
const NOVELTY_HTML = `<p class="mq">A research agent checked each claim against papers up to late November 2026 (notes with every link: <code>research_notes/milestones_2026-11-28/novelty_2026-11-28.md</code>).</p>
<div class="tablewrap"><table class="ntable"><thead><tr><th>Our claim</th><th>Verdict</th><th>Closest published work</th><th>What stays ours</th></tr></thead><tbody>
${NOVELTY_ROWS.map(([c, k, v, w, o]) => `<tr><td>${esc(c)}</td><td><span class="chip c-${k === "new" ? "yes" : k === "partly" ? "partly" : "no"}">${esc(v)}</span></td><td>${linkify(w)}</td><td>${esc(o)}</td></tr>`).join("")}
</tbody></table></div>
${surpriseHTML("Two independent agents (the novelty check and the skeptical reviewer) reached the same advice: lead the paper with the diagnosis, not the grid. Scene archives can make a compact radar network worse; small practice windows placed on bright structure repair it; the archive decides the sign; masked SSL resists it. The grid becomes one results table.")}
${ideaHTML('New since the last check: <a href="https://arxiv.org/abs/2611.22273" target="_blank" rel="noopener">SARVIA (arXiv 2611.22273, Nov 17) ↗</a> adapts multimodal-model encoders to SAR in about 2 GPU-hours and beats SARMAE on SARDet-100K detection (no classification). A reviewer may ask for it; our answer is CPU cost.', "note")}
${ideaHTML("Most important gap for novelty: no published SAR foundation model (SARMAE, SARATR-X, DINOSAR) has been fine-tuned on our 1 / 3 / 10 % splits with its CPU cost next to MobileNetV2. Without it the compact-model claim has no reference point. About 3 GPU-hours plus a day of code.", "gap")}`;

// ---- what the reviewer and ideas agents found (research_notes/milestones_2026-11-28/reviewer.md, ideas_experiments.md) ----
const RISKS = [
  ["ATRNet-STAR's test has near-copies in its own training pictures (checked 2026-11-29: does not change any conclusion, see above)", "12,779 of 15,321 pose groups (same vehicle, band, angle) appear in both official training and test (our own SUBSETS.md). The unlabeled chip pile therefore holds near-copies of about 83 % of test pose groups, so the same-dataset ATRNet-STAR results are partly 'seen before'. Our old note said this affects all methods equally; for SSL on the chips it does not."],
  ["The statistics are thinner than the wording (checked 2026-11-29, see above: large claims 9 / 9, small ones not shown)", "Three repetitions that each reuse one SSL run, with a fixed fine-tune seed. Some FAIR-CSAR gains have 95 % intervals that include zero; SARMAE is slightly below the rule, not tied."],
  ["The SARDet-100K column cannot separate methods", "Its chip test is near its ceiling (81 % with no SSL); every method lands within about 2 points."],
  ["The archive comparison changes many things at once", "Sensor and resolution mix, upscaling (78 % of SARDet-100K pictures are 256 px stretched to 512), classes, pile size, passes. The subset test only varied content, and every subset was still 72 to 88 % upscaled."],
  ["The finder tie may come from the window recipe, not finder quality", "All finders reach 56 to 62 % of objects; no oracle, no bright-but-not-object control."],
];
const RUN_NEXT = [
  ["Free checks first (done 2026-11-29 except the frozen k-NN)", "Paired bootstrap from the per-chip predictions every fine-tune already saved; re-score ATRNet-STAR fine-tunes on test chips whose pose group never appears in training (evaluation only); count how often the random control's own windows are empty; frozen k-NN of every backbone.", "no GPU to 3 GPU-h"],
  ["Check the 1 % fine-tune recipe", "The 1 % fine-tune is only about 300 steps with one learning rate. Try linear-probe-then-fine-tune or a lower backbone learning rate, chosen on the validation set, before adding seeds.", "about 3 GPU-h"],
  ["The placement ladder", "Windows on the annotated boxes (oracle), bright-but-not-object windows, and random windows that are never empty, all from SARDet-100K and tested on ATRNet-STAR. Settles the finder puzzle.", "about 70 GPU-h"],
  ["A foundation model on our splits, with CPU cost", "SARMAE (and SARATR-X or DINOSAR if time) fine-tuned at 1 / 3 / 10 % on ATRNet-STAR and FAIR-CSAR, plus an ImageNet ResNet-50, with a CPU latency and size table against MobileNetV2.", "about 3 GPU-h + a day of code"],
  ["Fill the classification grid (queued 2026-11-29)", "54 fine-tunes of existing backbones, LeJEPA and SparK SSL on FAIR-CSAR, both finders on the ATRNet-STAR chips, then 54 fine-tunes of the new backbones (crc/grid_fill_stage1.sh, stage2.sh). Detection cells wait.", "about 270 GPU-h"],
  ["Test the upscaling explanation", "Shrink FAIR-CSAR tiles to 256 px and stretch back to 512, then plain DINO; and plain DINO on SAR-AIRcraft alone (one satellite, native 512 px). Only 20,587 of SARDet-100K's 94,034 pool pictures are natively 512 px or larger.", "about 43 GPU-h"],
];
const BETTER = [
  ["Archive first, then the chips", "Start in-domain DINO on the ATRNet-STAR chips from the object-window SARDet-100K backbone instead of ImageNet (needs a small init option).", "about 18 GPU-h"],
  ["More context around each window", "Widen the object-global zoom from 1.4-2.2 to about 1.4-5 times the region; most windows sit at the 48-px floor, while bigger random windows helped up to 256 px.", "about 16 GPU-h, config only"],
  ["SparK plus object windows", "SparK is the only plain method that survives scenes; start object-window DINO from the SparK backbone, or run SparK on windows centered on bright regions.", "16 to 48 GPU-h"],
  ["LeJEPA plus object windows", "LeJEPA is best on chips (36.2) and worst from scenes (12.2); if object windows rescue it too, the fix is general.", "about 30 GPU-h + porting"],
];

// ---- free checks, done 2026-11-29 on the PC from saved predictions (PaperChecks/clean_atr_test.py, paired_stats.py) ----
const CLEAN_ROWS = [   // gain over no SSL at 1 % labels: all 29,284 test chips / the 663 with no near-copy in training
  ["DINO on ATRNet-STAR chips", "+14.4", "+13.7"], ["LeJEPA on ATRNet-STAR chips", "+15.5", "+14.7"], ["SparK on ATRNet-STAR chips", "+3.9", "+4.1"],
  ["DINO on SARDet-100K", "−3.0", "−4.0"], ["LeJEPA on SARDet-100K", "−8.5", "−10.4"], ["SparK on SARDet-100K", "+1.9", "+2.8"],
  ["DINO on FAIR-CSAR", "+1.8", "+2.4"], ["object windows on SARDet-100K, over its DINO", "+9.4", "+10.5"], ["object windows on FAIR-CSAR, over its DINO", "+4.2", "+3.3"],
];
const STAT_ROWS = [   // [comparison, test, 1 % gain, wins over 9 repetition x budget pairs, reading]
  ["SSL on ATRNet-STAR chips (DINO, LeJEPA, SparK) vs no SSL", "ATRNet-STAR", "+3.9 to +15.5", "9 / 9 each", "solid"],
  ["LeJEPA on SARDet-100K vs no SSL", "ATRNet-STAR", "−8.5", "0 / 9", "solid (worse)"],
  ["DINO on SARDet-100K vs no SSL", "ATRNet-STAR", "−3.0", "3 / 9", "solid at 1 and 3 %, gone at 10 %"],
  ["Object windows vs DINO, SSL on SARDet-100K", "ATRNet-STAR", "+9.4", "9 / 9", "solid"],
  ["Object windows vs DINO, SSL on FAIR-CSAR", "ATRNet-STAR", "+4.2", "9 / 9", "solid"],
  ["Object windows vs DINO, SSL on ATRNet-STAR chips", "ATRNet-STAR", "−2.0", "0 / 9", "solid (worse)"],
  ["SARMAE finder vs brightness rule", "ATRNet-STAR", "−1.9", "3 / 9", "below at 1 %, tied at 3 and 10 %"],
  ["DINOSAR-map finder vs brightness rule", "ATRNet-STAR", "−0.6", "7 / 9", "tie"],
  ["Each finder vs its own random control", "ATRNet-STAR and FAIR-CSAR", "+2.6 to +6.9", "0 or 1 / 9 for the control", "solid"],
  ["DINO on FAIR-CSAR vs no SSL", "FAIR-CSAR", "+2.4", "8 / 9", "likely (repetitions 5.7, 1.5, 0.0)"],
  ["Object windows vs DINO, both on FAIR-CSAR", "FAIR-CSAR", "+1.3", "6 / 9", "not shown"],
  ["DINO, LeJEPA, SparK on SARDet-100K vs no SSL", "SARDet-100K chips", "+0.3 to +1.4", "4 to 7 / 9", "not shown (test near its ceiling)"],
];
const FREE_HTML = `<h3>Free checks, done 2026-11-29</h3>
<p class="src">No GPU: every fine-tune had already saved its per-chip test predictions. Scripts and full tables: <code>PaperChecks/clean_atr_test.py</code>, <code>PaperChecks/paired_stats.py</code>, <code>PaperChecks/outputs/paired_stats.md</code>.</p>
<div class="ans v-yes"><span class="chip">Reviewer worry 1 answered</span><span>The near-copies do not explain the ATRNet-STAR results.</span></div>
${surpriseHTML("Worse than the reviewer thought: 28,621 of the 29,284 official test chips (98 %) have a training picture of the same vehicle at the same angle in the same scene, differing only in polarization or pass. Yet every conclusion holds on the 663 test chips that have none.")}
<div class="tablewrap"><table class="ntable wtable"><thead><tr><th>Gain at 1 % labels</th><th>all test chips</th><th>no near-copy in training</th></tr></thead><tbody>
${CLEAN_ROWS.map(([l, a, b]) => `<tr><td>${esc(l)}</td><td>${a}</td><td><b>${b}</b></td></tr>`).join("")}
</tbody></table></div>
<div class="pkey"><span><b>Test</b>ATRNet-STAR, overall accuracy</span><span><b>Labels</b>1 % of the ATRNet-STAR labeled set</span><span><b>Repetitions</b>3 (mean)</span><span><b>Near-copy</b>same vehicle, band, depression, azimuth and scene in the official train folder; even no SSL scores the same on both sets (20.8 against 20.3 %)</span><span><b>Caution</b>663 chips, about 4 to 30 per class: each number there is about ±2 points</span></div>
<div class="ans v-partly"><span class="chip">Reviewer worry 2 answered</span><span>The large claims are solid; the 1 to 2 point ones are not shown yet.</span></div>
<div class="tablewrap"><table class="ntable"><thead><tr><th>Comparison</th><th>Test</th><th>1 % gain</th><th>Wins</th><th>Reading</th></tr></thead><tbody>
${STAT_ROWS.map(([c, t, g, w, r]) => `<tr><td>${esc(c)}</td><td>${esc(t)}</td><td>${g}</td><td>${esc(w)}</td><td>${esc(r)}</td></tr>`).join("")}
</tbody></table></div>
<div class="pkey"><span><b>Wins</b>out of 9 paired fine-tunes (3 budgets x 3 repetitions); 9 / 9 or 0 / 9 = sign test p = 0.004, 8 / 9 = 0.04</span><span><b>Also computed</b>95 % paired bootstrap over test chips per budget (in the full table); on ATRNet-STAR it is about ±0.3 points, so retraining noise, not test-set luck, is what limits us</span></div>
${ideaHTML("Implication for the paper: lead with the 9 / 9 results. Report the finder comparison as 'no better than the rule' (SARMAE below it at 1 %), and drop or soften every claim built on the SARDet-100K chip test or on object windows within FAIR-CSAR.", "note")}`;
const AGENTS_HTML = `<div class="agent">
${FREE_HTML}
<h3>What a skeptical reviewer would hit first</h3>
<p class="src">From the reviewer agent: weak reject at a workshop as things stand, weak accept at IGARSS if reframed around the object-window result. Full review: <code>research_notes/milestones_2026-11-28/reviewer.md</code>.</p>
${RISKS.map(([t, d], i) => ideaHTML(`<span class="rt">${i + 1}. ${esc(t)}.</span> ${esc(d)}`, "gap")).join("")}
<h3>What to run next, in order</h3>
<p class="src">Merged from the ideas agent and the reviewer's minimum experiment set. Full notes with costs: <code>research_notes/milestones_2026-11-28/ideas_experiments.md</code>.</p>
<div class="tablewrap"><table class="ntable"><thead><tr><th>#</th><th>Experiment</th><th>What it settles</th><th>Cost (CRC A100)</th></tr></thead><tbody>
${RUN_NEXT.map(([t, d, c], i) => `<tr><td>${i + 1}</td><td><b>${esc(t)}</b></td><td>${esc(d)}</td><td>${esc(c)}</td></tr>`).join("")}
</tbody></table></div>
<h3>Ideas that could raise the compact network's accuracy</h3>
<div class="tablewrap"><table class="ntable"><thead><tr><th>Idea</th><th>What changes</th><th>Cost</th></tr></thead><tbody>
${BETTER.map(([t, d, c]) => `<tr><td><b>${esc(t)}</b></td><td>${esc(d)}</td><td>${esc(c)}</td></tr>`).join("")}
</tbody></table></div>
</div>`;

function milestoneHTML(m) {
  const charts = (m.charts || []).map(c => barsHTML(c)).join("");
  return `<section class="step" id="${m.id}">
    <div class="sn">Milestone ${m.n} <span class="st st-${m.status}">${esc(m.statusText)}</span></div>
    <h2>${esc(m.title)}</h2>
    <p class="mq">${esc(m.q)}</p>
    <div class="ans v-${m.verdict}"><span class="chip">${VERDICT[m.verdict]}</span><span>${esc(m.answer)}</span></div>
    ${m.surprise ? surpriseHTML(m.surprise) : ""}
    ${charts}${m.key ? keyHTML(m.key) : ""}
    ${m.grid ? gridHTML(m.grid, m.gridMax, m.title) + gridKey(m.gridExtra) : ""}
    <div class="why"><h3>What the grid says</h3><ul>${m.bullets.map(b => `<li>${esc(b)}</li>`).join("")}</ul></div>
    ${(m.pics || []).map(picHTML).join("")}
    ${m.puzzle ? `<div id="puzzle"></div>` : ""}
    ${(m.callouts || []).map(([k, t]) => ideaHTML(esc(t), k)).join("")}
  </section>`;
}

(async () => {
  document.body.classList.add("own-keys");
  await shell("paper.html");
  $("mcards").innerHTML = MILESTONES.map(m => `<a href="#${m.id}" class="mc st-${m.status}"><b>${m.n}</b><span>${esc(m.title)}</span><span class="st st-${m.status}">${esc(m.statusText)}</span></a>`).join("") +
    `<a href="#m5" class="mc st-open"><b>5</b><span>What is new against current research</span><span class="st st-open">checked 2026-11-28</span></a>`;
  $("milestones").innerHTML = MILESTONES.map(milestoneHTML).join("");
  $("puzzle").innerHTML = PUZZLE_HTML;
  $("novelty").innerHTML = NOVELTY_HTML;
  $("agents").innerHTML = AGENTS_HTML;
})();
