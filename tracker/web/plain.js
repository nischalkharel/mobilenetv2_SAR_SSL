// The short version: the whole study as a chain of plain questions, each with a yes / no answer, one small chart,
// one close-up picture (cut by tracker/plain_figures.py) and why we think it happened. Numbers are copied from
// story_data.js (means of 3 repetitions at 1 % labels unless a key says otherwise).

const NOSSL = 20.7;   // ATRNet-STAR test, no SSL (ImageNet start), 1 % labels
const KEY_ATR = {ft: "1 % of the ATRNet-STAR labels (652 labeled chips)", test: "ATRNet-STAR official test (29,284 chips, 40 vehicle types), accuracy", reps: "3 (mean shown)"};
const PILE = {
  atr: "ATRNet-STAR chips (65,387, labels ignored)",
  sd: "SARDet-100K scenes (94,034, labels ignored)",
  fair: "FAIR-CSAR tiles (19,036, labels ignored)",
};

const STEPS = [
  {
    id: "own-chips", short: "Practice on chips",
    q: "Does practicing on unlabeled radar chips help a small network?",
    verdict: "yes", answer: "Yes, a lot. 21 % → 35 % correct with only 1 % of the labels.",
    chart: {title: "ATRNet-STAR test, 1 % labels: % of vehicles named correctly", max: 40, ref: NOSSL, rows: [
      {l: "no SSL (ImageNet start)", v: 20.7, k: "base"},
      {l: "SparK on the chips", v: 24.7, k: "spark"},
      {l: "DINO on the chips", v: 35.1, k: "dino"},
      {l: "LeJEPA on the chips", v: 36.2, k: "lejepa"}]},
    key: {ssl: PILE.atr, ...KEY_ATR},
    pic: {src: "plain/img/q1_chip_looks.jpg", cap: "Two test chips. Before practice the network's strongest response is spread around; after practice on chips it sits on the vehicle (on 87 % of test chips, against 47 % for the ImageNet start)."},
    why: [
      "With 652 labels the network has little to learn the radar look from. Practice on 65,387 unlabeled chips teaches it first.",
      "The gain shrinks as labels grow: +14 points at 1 %, about +6 at 10 %.",
      "Not new: other groups showed this with much larger networks. It is our baseline, and DINO is our reference method.",
    ],
    next: "Chips are expensive to cut. Big unlabeled radar scenes are plentiful. Do they work as well?",
  },
  {
    id: "scenes-hurt", short: "Practice on scenes",
    q: "Does a big pile of radar scenes help the same way?",
    verdict: "no", answer: "No. It made the network worse than no practice at all.",
    surprise: "We expected more radar pictures to help. 94,034 scenes from SARDet-100K pushed DINO and LeJEPA below the no-SSL start (17.8 and 12.3 against 20.7).",
    chart: {title: "ATRNet-STAR test, 1 % labels: % correct after practicing on SARDet-100K scenes", max: 40, ref: NOSSL, rows: [
      {l: "no SSL (ImageNet start)", v: 20.7, k: "base"},
      {l: "LeJEPA on the scenes", v: 12.3, k: "lejepa"},
      {l: "DINO on the scenes", v: 17.8, k: "dino"},
      {l: "SparK on the scenes", v: 22.7, k: "spark"},
      {l: "DINO on the chips", sub: "step 1, for comparison", v: 35.1, k: "dino", ghost: true}]},
    key: {ssl: PILE.sd, ...KEY_ATR},
    pic: {src: "plain/img/q2_chip_vs_scene.jpg", cap: "The size mismatch, drawn at the same pixel scale. A chip is one vehicle. A scene is mostly ground or water with a few small objects."},
    why: [
      "Practice works by cutting random windows out of each picture and teaching the network that windows of the same picture belong together.",
      "From a chip, every window shows part of the vehicle. From a scene, most windows show only background.",
      "Our guess at this point: the network learns to describe ground and water instead of objects.",
    ],
    next: "Can we see that guess? Look at where the scene-practiced network responds.",
  },
  {
    id: "looks-away", short: "Where it looks",
    q: "Where does the scene-practiced network look?",
    verdict: "explains", answer: "At the background, not at the vehicle.",
    chart: {title: "Share of 2,000 ATRNet-STAR test chips whose strongest response lies inside the vehicle box (%)", max: 100, rows: [
      {l: "no SSL (ImageNet start)", v: 47.4, k: "base"},
      {l: "DINO on the chips", v: 87.4, k: "dino"},
      {l: "DINO on SARDet-100K scenes", v: 17.8, k: "dino"}]},
    key: {ssl: "ATRNet-STAR chips or SARDet-100K scenes (as labeled)", ft: "none: measured before any labels", test: "2,000 ATRNet-STAR test chips with their vehicle boxes", reps: "1 for the chips and the start, 3 for the scenes (repetition 1 shown; the three give 17 to 19 %)"},
    pic: {src: "plain/img/q3_scene_looks_away.jpg", cap: "Same two chips. Practice on chips pulls the response onto the vehicle; practice on scenes pushes it out to the background."},
    why: [
      "The scene-practiced network peaks inside the vehicle box on only 18 % of chips, worse than the untouched ImageNet start (47 %).",
      "This fits the guess from step 2. It is a measurement of where the network responds, not proof of the cause.",
    ],
    extra: {
      title: "One method survived the scenes: SparK",
      surprise: "SparK was the weakest method on the chips (24.7) and the only one that still helped after practicing on scenes (22.7, above 20.7).",
      pic: {src: "plain/img/q3_spark_scene.jpg", cap: "A harbor scene. DINO's response runs along the picture's border; SparK's sits on the ships."},
      text: "SparK does not match random windows. It hides patches of the picture and fills them back in, so it never learns that two background windows belong together. That pointed at the random windows as the problem.",
    },
    next: "If random windows are the problem, cut the windows around the objects instead.",
  },
  {
    id: "fix", short: "The fix",
    q: "Cut the practice windows around bright things. Does that help?",
    verdict: "yes", answer: "Yes. The loss turns into a gain: 17.8 → 27.2 at 1 % labels.",
    chart: {title: "ATRNet-STAR test, 1 % labels: % correct, all practiced on SARDet-100K scenes", max: 40, ref: NOSSL, rows: [
      {l: "no SSL (ImageNet start)", v: 20.7, k: "base"},
      {l: "DINO, random windows", sub: "step 2", v: 17.8, k: "dino", ghost: true},
      {l: "control: same window sizes, random spots", v: 20.9, k: "region", hatch: true},
      {l: "object windows (our fix)", v: 27.2, k: "region"}]},
    key: {ssl: PILE.sd, ...KEY_ATR},
    pic: {src: "plain/img/q4_windows.jpg", cap: "One airport scene. Left: the random windows plain DINO cuts. Right: the bright blobs a simple label-free rule finds; practice windows are cut around them."},
    pic2: {src: "plain/img/q4_fix_looks.jpg", cap: "Same two test chips as before. With object windows the strongest response is back on the vehicle (56 to 62 % of test chips, against 18 % for plain DINO on scenes)."},
    why: [
      "The rule needs no labels: it marks patches brighter than the picture's median and groups them into boxes.",
      "The control is the important part. Windows of exactly the same sizes at random spots only reach 20.9, so where the window sits carries most of the gain.",
      "Still below practicing on the chips themselves (35.1), but it is the best result we have from someone else's pictures.",
    ],
    next: "Plain DINO also uses two big views of the whole scene. Can we keep those?",
  },
  {
    id: "scene-views", short: "Keep scene views?",
    q: "Can we keep the whole-scene views next to the object windows?",
    verdict: "no", answer: "No. Keeping them throws away about two thirds of the gain.",
    chart: {title: "ATRNet-STAR test, 1 % labels: % correct, all practiced on SARDet-100K scenes", max: 40, ref: NOSSL, rows: [
      {l: "DINO (whole-scene views only)", sub: "step 2", v: 17.8, k: "dino", ghost: true},
      {l: "whole-scene views + object windows", v: 20.2, k: "region", soft: true},
      {l: "object windows only", sub: "step 4", v: 27.2, k: "region"}]},
    key: {ssl: PILE.sd, ...KEY_ATR},
    pic: {src: "plain/img/q5_keep_scene_views.jpg", cap: "With the whole-scene views kept (third picture) the response stays scattered like plain DINO's. Only dropping them puts it on the vehicle."},
    why: ["Even a few whole-scene views per picture are enough to keep the background habit."],
    next: "The object windows are also smaller than DINO's windows. Is it just the size?",
  },
  {
    id: "size", short: "Just the size?",
    q: "Is it just that the windows are smaller?",
    verdict: "partly", answer: "Partly. Size is worth about 5 points; placing them on bright blobs is worth about 5 more.",
    chart: {title: "ATRNet-STAR test, 1 % labels: % correct with random square windows of one fixed size (practiced on SARDet-100K scenes)", max: 40, ref: NOSSL, rows: [
      {l: "DINO (mixed sizes, random)", sub: "step 2", v: 17.8, k: "dino", ghost: true},
      {l: "32-pixel windows, random", v: 18.3, k: "scale"},
      {l: "64-pixel windows, random", v: 20.0, k: "scale"},
      {l: "128-pixel windows, random", v: 21.4, k: "scale"},
      {l: "256-pixel windows, random", v: 22.6, k: "scale"},
      {l: "512 pixels (the whole frame)", v: 22.0, k: "scale"},
      {l: "object windows (on bright blobs)", sub: "step 4", v: 27.2, k: "region"}]},
    key: {ssl: PILE.sd, ...KEY_ATR, reps: "3 (mean shown)"},
    why: [
      "The best fixed size (128 to 256 pixels of a 512-pixel scene) lifts DINO by about 5 points but only just passes no SSL.",
      "Putting the windows on bright blobs adds about 5 points more. Two separate levers, and placement is the bigger one here.",
    ],
    next: "Does the fix also help when the unlabeled pictures are already chips?",
  },
  {
    id: "chip-pool", short: "Fix on chips?",
    q: "Does the fix help when the unlabeled pictures are already chips?",
    verdict: "no", answer: "No. On chips it is about 2 points below plain DINO.",
    chart: {title: "ATRNet-STAR test, 1 % labels: % correct, all practiced on the ATRNet-STAR chips", max: 40, ref: NOSSL, rows: [
      {l: "DINO on the chips", v: 34.0, k: "dino"},
      {l: "object windows on the chips", v: 32.0, k: "region"}]},
    key: {ssl: PILE.atr, ...KEY_ATR},
    why: [
      "A chip is already one object, so smaller windows only throw away context.",
      "That is fine: the fix is for scene piles, which is exactly where the problem appeared.",
    ],
    next: "Back on SARDet-100K: does the fix help the archive's own job, finding objects?",
  },
  {
    id: "detection", short: "Detection",
    q: "Does it help SARDet-100K's own job, finding and boxing objects?",
    verdict: "partly", answer: "A little (+1.6 mAP), and random windows of the same sizes help just as much.",
    surprise: "On detection the placement did not matter. Random windows gained +1.8, object windows +1.6: a tie.",
    chart: {title: "SARDet-100K detection, 1 % labels: gain over no SSL, in mAP points (no SSL = 15.7)", max: 2.5, unit: "pts", plus: true, rows: [
      {l: "DINO", v: 0.3, k: "dino"},
      {l: "SparK", v: 0.7, k: "spark"},
      {l: "LeJEPA", v: 1.1, k: "lejepa"},
      {l: "object windows", v: 1.6, k: "region"},
      {l: "control: same sizes, random spots", v: 1.8, k: "region", hatch: true}]},
    key: {ssl: PILE.sd, ft: "1 % of the SARDet-100K detection labels", test: "SARDet-100K official test (6 object classes), mAP", reps: "3 (mean shown)"},
    pic: {src: "plain/img/q8_detection.jpg", cap: "Ships at sea. The detectors' boxes (red) look alike; the differences are about one ship in a hundred."},
    why: [
      "For detection, smaller practice windows help wherever they sit. Why placement matters for chips but not here is still open.",
      "Detection scores are small and close: all methods sit within 2 mAP points.",
    ],
    next: "Is SARDet-100K's damage special to the ATRNet-STAR test? Try a second, harder chip test.",
  },
  {
    id: "fair-test", short: "Harder chip test",
    q: "Does the same pattern show on a harder chip test (FAIR-CSAR, 22 classes)?",
    verdict: "yes", answer: "Yes, it repeats: DINO from SARDet-100K lands below no SSL; object windows fix it.",
    chart: {title: "FAIR-CSAR chip test, 1 % labels: mean per-class accuracy (%), practiced on SARDet-100K scenes", max: 32, ref: 24.9, refLabel: "no SSL (24.9)", rows: [
      {l: "no SSL (ImageNet start)", v: 24.9, k: "base"},
      {l: "DINO on SARDet-100K", v: 22.7, k: "dino"},
      {l: "control: same sizes, random spots", v: 25.8, k: "region", hatch: true},
      {l: "object windows on SARDet-100K", v: 26.6, k: "region"}]},
    key: {ssl: PILE.sd, ft: "1 % of the FAIR-CSAR chip labels", test: "FAIR-CSAR clean test chips (22 classes), mean per-class accuracy", reps: "3 (mean shown)"},
    why: [
      "Same networks as steps 2 and 4, only tested on a different dataset: the loss and the repair both carry over.",
      "Mean per-class accuracy counts rare classes as much as common ones.",
    ],
    aside: "A test that could not tell: chips cut from SARDet-100K's own boxes are too easy (81 % correct with no practice), so every method sat within the noise there.",
    next: "Now the same chip test, but practice on FAIR-CSAR's own unlabeled pictures.",
  },
  {
    id: "fair-own", short: "FAIR-CSAR on itself",
    q: "Does practicing on FAIR-CSAR's own pictures help its own chip test?",
    verdict: "yes", answer: "Yes. About 2 to 4 points at every label budget, once trained long enough.",
    surprise: "Same 22-class test, opposite result from step 9: DINO practiced on SARDet-100K lands 2.2 points below no SSL; practiced on FAIR-CSAR it lands 2.4 above.",
    chart: {title: "FAIR-CSAR chip test, 1 % labels: mean per-class accuracy (%)", max: 32, ref: 24.9, refLabel: "no SSL (24.9)", rows: [
      {l: "no SSL (ImageNet start)", v: 24.9, k: "base"},
      {l: "DINO on SARDet-100K", sub: "step 9", v: 22.7, k: "dino", ghost: true},
      {l: "DINO on FAIR-CSAR, 100 passes", v: 26.2, k: "dino", soft: true},
      {l: "DINO on FAIR-CSAR, 500 passes", v: 27.3, k: "dino"},
      {l: "object windows on FAIR-CSAR, 500 passes", v: 28.6, k: "region"},
      {l: "control: same sizes, random spots", v: 28.8, k: "region", hatch: true}]},
    key: {ssl: "FAIR-CSAR training tiles (19,036, labels ignored; 100 or 500 passes as labeled), or SARDet-100K scenes for the faded bar", ft: "1 % of the FAIR-CSAR chip labels (270 to 313 chips; the rarest classes have 5)", test: "FAIR-CSAR clean test chips (4,486 chips from 26 test scenes, 22 classes), mean per-class accuracy", reps: "3 (mean shown)"},
    chart2: {title: "FAIR-CSAR chip test: gain of DINO on FAIR-CSAR (500 passes) over no SSL, in points, at each label budget", max: 5, plus: true, rows: [
      {l: "1 % labels", sub: "24.9 → 27.3", v: 2.4, k: "dino"},
      {l: "3 % labels", sub: "29.2 → 32.9", v: 3.8, k: "dino"},
      {l: "10 % labels", sub: "39.6 → 43.6", v: 4.0, k: "dino"}]},
    key2: {ssl: "FAIR-CSAR training tiles (19,036, labels ignored, 500 passes)", ft: "1 / 3 / 10 % of the FAIR-CSAR chip labels (about 290 / 575 / 1,913 chips)", test: "FAIR-CSAR clean test chips (4,486 chips, 22 classes), mean per-class accuracy", reps: "3 (mean shown)"},
    pic: {src: "plain/img/q9b_fair_chips.jpg", cap: "How the test is made: every annotated object is cut out of its picture as one square chip (1.5 times the object's length, resized to 128 x 128), and the network names its class. Shown on one airport picture from the sample on this PC; the test chips come from the 26 test scenes."},
    why: [
      "The unlabeled tiles come from the same satellite, resolution and kind of scene as the test objects, as in step 1 with the ATRNet-STAR chips.",
      "It needed long training: after 100 passes the gain at 1 % labels was only +1.3; after 500 passes, +2.4.",
      "Here the placement of the windows barely matters: object windows and the random control tie (28.6 and 28.8 at 1 %).",
      "Careful: at 1 % labels the rarest classes have 5 chips, so differences under about 3 points are noise, and training and test scenes differ by date, not always by place.",
    ],
    next: "So FAIR-CSAR helps its own test. Does it also help the ATRNet-STAR test, where SARDet-100K hurt?",
  },
  {
    id: "second-archive", short: "Second archive",
    q: "Is it SARDet-100K itself? Practice on a second archive, FAIR-CSAR.",
    verdict: "yes", answer: "Yes. From FAIR-CSAR, plain DINO helps instead of hurting.",
    surprise: "Same recipe, different archive, opposite sign: −3.0 points from SARDet-100K, +1.8 from FAIR-CSAR (DINO minus no SSL, 1 % labels).",
    chart: {title: "ATRNet-STAR test, 1 % labels: % correct, by which archive was used for practice", max: 40, ref: NOSSL, rows: [
      {l: "no SSL (ImageNet start)", v: 20.7, k: "base"},
      {l: "DINO on SARDet-100K", sub: "step 2", v: 17.8, k: "dino", ghost: true},
      {l: "DINO on FAIR-CSAR", v: 22.6, k: "dino"},
      {l: "object windows on SARDet-100K", sub: "step 4", v: 27.2, k: "region", ghost: true},
      {l: "object windows on FAIR-CSAR", v: 26.8, k: "region"}]},
    key: {ssl: "SARDet-100K scenes (94,034, 100 passes) or FAIR-CSAR tiles (19,036, 500 passes), as labeled", ...KEY_ATR},
    pic: {src: "plain/img/q10_archives.jpg", cap: "Three SARDet-100K scenes next to two FAIR-CSAR tiles. SARDet-100K mixes many sources and much empty sea; FAIR-CSAR is almost all structure at one resolution."},
    why: [
      "FAIR-CSAR is one satellite at 1 m per pixel. SARDet-100K mixes nine collections at 0.1 to 25 m per pixel, and 78 % of its pictures are 256-pixel images enlarged to 512.",
      "Object windows land at the same place from both archives (27.2 and 26.8): the fix works either way.",
      "The two piles differ in size and passes, so this comparison is not yet size-controlled (on the to-do list).",
    ],
    next: "Our brightness rule is crude. Would a smarter way of finding objects pick better windows?",
  },
  {
    id: "finders", short: "Smarter finders",
    q: "Would a smarter object finder pick better windows?",
    verdict: "no", answer: "No. Two much smarter finders tie the simple brightness rule.",
    surprise: "SARMAE, a 1.3 GB radar model, points at objects about twice as precisely as our pixel rule, and the network it trains is no better (25.3 against 27.2).",
    chart: {title: "ATRNet-STAR test, 1 % labels: % correct, windows chosen by different finders (practiced on SARDet-100K)", max: 40, ref: NOSSL, rows: [
      {l: "DINO, random windows", sub: "step 2", v: 17.8, k: "dino", ghost: true},
      {l: "control: SARMAE's sizes, random spots", v: 18.4, k: "region", hatch: true},
      {l: "windows from SARMAE (big radar model)", v: 25.3, k: "region"},
      {l: "windows from DINOSAR's content map", v: 26.6, k: "region"},
      {l: "windows from our brightness rule", sub: "step 4", v: 27.2, k: "region"}]},
    key: {ssl: PILE.sd, ...KEY_ATR},
    pic: {src: "plain/img/q11_finders.jpg", cap: "One noisy sea scene. The brightness rule (red) also fires on speckle; SARMAE (blue) and the DINOSAR map (blue) mostly box only the ship. Better boxes, same result."},
    why: [
      "Every finder beats its own random-spot control by 3 to 7 points on this test, so being on bright structure matters.",
      "How precisely the window hits the object does not. The cheap rule stays.",
    ],
    next: "Last question: is SARDet-100K's damage caused by its empty sea scenes?",
  },
  {
    id: "empty-water", short: "The empty water?",
    q: "Is SARDet-100K's damage caused by its empty scenes?",
    verdict: "no", answer: "Not mainly. No part of SARDet-100K lifts plain DINO above no SSL.",
    chart: {title: "ATRNet-STAR test, 1 % labels: % correct, plain DINO practiced on one part of SARDet-100K", max: 40, ref: NOSSL, rows: [
      {l: "the whole archive", sub: "step 2", v: 17.8, k: "dino", ghost: true},
      {l: "the structure-rich half", v: 16.9, k: "dino"},
      {l: "a random half", v: 17.4, k: "dino"},
      {l: "the sea collections", v: 16.4, k: "dino"},
      {l: "the land collections", v: 15.8, k: "dino"},
      {l: "the emptier half", v: 15.6, k: "dino"},
      {l: "for comparison: DINO on FAIR-CSAR", sub: "step 11", v: 22.6, k: "dino", ghost: true}]},
    key: {ssl: "parts of SARDet-100K (37,000 to 57,000 scenes each, same training steps)", ...KEY_ATR},
    pic: {src: "plain/img/q10_archives.jpg", cap: "The archives again. Choosing SARDet-100K's busier scenes does not make it behave like FAIR-CSAR."},
    why: [
      "The structure-rich half beats the emptier half by about a point, so empty views are at most a small part of the cause.",
      "What about SARDet-100K causes the loss is still open. Next probe: practice on one clean source inside it (SAR-AIRcraft: one satellite, 1 m, native 512 pixels).",
    ],
  },
];

const VERDICT = {yes: "Yes", no: "No", partly: "Partly", explains: "Explains it", none: "Could not tell"};

function barsHTML(c) {
  const pct = v => Math.max(0, Math.min(100, 100 * v / c.max));
  const fmt = v => (c.plus && v > 0 ? "+" : "") + v.toFixed(1) + (c.unit === "pts" ? "" : "");
  const rows = c.rows.map(r => `<div class="br${r.ghost ? " ghost" : ""}">
      <span class="bl">${esc(r.l)}${r.sub ? `<small>${esc(r.sub)}</small>` : ""}</span>
      <span class="bt">${c.ref != null ? `<i class="rl" style="left:${pct(c.ref)}%"></i>` : ""}<span class="bf k-${r.k}${r.hatch ? " hatch" : ""}${r.soft ? " soft" : ""}" style="width:${pct(r.v)}%"></span><b class="bv" style="left:${pct(r.v)}%">${fmt(r.v)}</b></span>
    </div>`).join("");
  const label = c.rows.map(r => `${r.l}: ${fmt(r.v)}`).join("; ");
  const leg = [c.ref != null ? `<span><i class="lg-ref"></i>${esc(c.refLabel || `no SSL (${c.ref})`)}</span>` : "",
    c.rows.some(r => r.ghost) ? `<span><i class="lg-ghost"></i>faded = an earlier step, shown again</span>` : "",
    c.rows.some(r => r.hatch) ? `<span><i class="lg-hatch"></i>striped = control (same window sizes, random spots)</span>` : ""].join("");
  return `<div class="chart"><div class="ct">${esc(c.title)}</div><div class="bars" role="img" aria-label="${esc(c.title + ". " + label)}">${rows}</div>${leg ? `<div class="leg">${leg}</div>` : ""}</div>`;
}
const keyHTML = k => `<div class="pkey"><span><b>SSL practice on</b>${esc(k.ssl)}</span><span><b>Labels</b>${esc(k.ft)}</span><span><b>Test</b>${esc(k.test)}</span><span><b>Repetitions</b>${esc(k.reps)}</span></div>`;
const picHTML = p => `<figure class="pic"><button type="button" class="zoom" data-zoom="${esc(p.src)}" aria-label="enlarge the picture"><img src="${esc(p.src)}" alt="${esc(p.cap)}" loading="lazy"></button><figcaption>${esc(p.cap)} <span class="hint">Click to enlarge.</span></figcaption></figure>`;
const surpriseHTML = t => `<div class="surprise"><b>Surprise</b><p>${esc(t)}</p></div>`;

function stepHTML(s, i) {
  return `<section class="step" id="${s.id}">
    <div class="sn">Step ${i + 1}</div>
    <h2>${esc(s.q)}</h2>
    <div class="ans v-${s.verdict}"><span class="chip">${VERDICT[s.verdict]}</span><span>${esc(s.answer)}</span></div>
    ${s.surprise ? surpriseHTML(s.surprise) : ""}
    ${barsHTML(s.chart)}${keyHTML(s.key)}${s.chart2 ? barsHTML(s.chart2) + keyHTML(s.key2) : ""}
    ${s.pic ? picHTML(s.pic) : ""}${s.pic2 ? picHTML(s.pic2) : ""}
    <div class="why"><h3>Why we think this happened</h3><ul>${s.why.map(w => `<li>${esc(w)}</li>`).join("")}</ul></div>
    ${s.extra ? `<div class="extra"><h3>${esc(s.extra.title)}</h3>${surpriseHTML(s.extra.surprise)}${picHTML(s.extra.pic)}<p>${esc(s.extra.text)}</p></div>` : ""}
    ${s.aside ? `<p class="aside">${esc(s.aside)}</p>` : ""}
    ${s.next ? `<a class="next" href="#${STEPS[i + 1].id}"><span>So next we asked</span>${esc(s.next)} ↓</a>` : ""}
  </section>`;
}

const STAND = {title: "ATRNet-STAR test, 1 % labels: % correct. Where every route ends up", max: 40, ref: NOSSL, rows: [
  {l: "practice on the ATRNet-STAR chips (DINO)", v: 35.1, k: "dino"},
  {l: "object windows on SARDet-100K", v: 27.2, k: "region"},
  {l: "object windows on FAIR-CSAR", v: 26.8, k: "region"},
  {l: "plain DINO on FAIR-CSAR", v: 22.6, k: "dino"},
  {l: "no SSL (ImageNet start)", v: 20.7, k: "base"},
  {l: "plain DINO on SARDet-100K", v: 17.8, k: "dino"}]};

(async () => {
  document.body.classList.add("own-keys");
  await shell("plain.html");
  $("journey").innerHTML = STEPS.map((s, i) => `<a href="#${s.id}" class="v-${s.verdict}"><b>${i + 1}</b>${esc(s.short)}<span class="chip">${VERDICT[s.verdict]}</span></a>`).join("");
  $("steps").innerHTML = STEPS.map(stepHTML).join("");
  $("stand-chart").innerHTML = barsHTML(STAND) + keyHTML({ssl: "as labeled on each bar", ...KEY_ATR});
})();
