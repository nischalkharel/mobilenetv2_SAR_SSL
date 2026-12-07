// Finding 1: where DINO's 8 small SSL crops land, per dataset. Reads tracker/web/findings/crop_examples_<pool>.json,
// written by CropPlacement/analysis/crop_examples.py (full-pool shares from CropPlacement/outputs/measure/<pool>.json).
const DS = [
  {id: "atrnet", file: "atrnet", name: "ATRNet-STAR",
   what: "vehicle chips, 128 × 128 px, one vehicle per chip",
   set: "the official train folder (SOC-40), minus the chips that split 1 keeps as its validation set and its labeled fine-tuning chips",
   never: "the test chips",
   boxes: "the vehicle box from each chip's ATRNet-STAR annotation",
   pick: "12 chips drawn at random from the SSL pool."},
  {id: "sardet", file: "sardet", name: "SARDet-100K",
   what: "whole scenes from 9 source datasets, 224 to 800 px",
   set: "the official train scenes",
   never: "the official validation and test scenes",
   boxes: "the object boxes of SARDet-100K's annotation files (ships, aircraft, cars, tanks, bridges, harbors)",
   pick: "12 scenes with at least one labeled object, taken in turn from each source dataset so every source shows up."},
  {id: "fair", file: "fair_tiles", name: "FAIR-CSAR",
   what: "512 × 512 px tiles cut from Gaofen-3 1 m scenes",
   set: "the trainval slices, minus the 10 % of slices kept as the validation set; each slice is cut 2 × 2 into 512 px tiles",
   never: "the test slices",
   boxes: "the object boxes of FAIR-CSAR's annotation files",
   pick: "12 tiles with at least one labeled object, drawn from the 142 pool tiles whose picture file is on this computer (the pool has 19,036)."},
];
const GROUP_SHORT = ["on an object", "little or no object"];
const GROUP_DEF = [
  "the crop's center point is on a labeled box, or at least half of some labeled box is inside the crop",
  "less than half of every labeled box it touches is inside the crop, or it touches no labeled box",
];
const FINDER_NAME = {brightness: "Brightness rule", sarmae: "SARMAE", dinosar: "DINOSAR map"};
const FINDER_MAP = {brightness: "the picture's own brightness", sarmae: "SARMAE's attention (a large pretrained SAR model)", dinosar: "DINOSAR's edge-strength map"};
const pct = x => (100 * x).toFixed(1);
const cache = {};

function legend() {
  $("legend").innerHTML = GROUP_SHORT.map((g, k) => `<span title="${esc(GROUP_DEF[k])}"><i class="c${k}"></i><b class="c${k}">${esc(g)}</b>: ${esc(GROUP_DEF[k])}</span>`).join("")
    + `<span><i class="box"></i>labeled box from the dataset's annotation</span><span><i class="spot"></i>spot the crop finder picked</span>`
    + `<span class="mapkey"><i class="top"></i>finder maps: top 2 % of the map</span><span><i class="kept"></i>kept spot (numbered by strength)</span>`
    + `<span><i class="over"></i>stands out, but only the 5 strongest are kept</span><span><i class="faint"></i>stands out, but under 20 % of the strongest</span>`;
}

function table(d, ds) {
  const fp = d.full_pool, rows = d.rows;
  const ref = fp.shares[rows[0]];
  const tr = rows.map((rid, n) => {
    const s = fp.shares[rid];
    const vs = (k) => n === 0 ? "" : ` <span style="color:var(--fg3)">vs ${pct(ref[k])} random</span>`;
    const bar = `<td><span class="stack" aria-hidden="true">${s.map((x, k) => `<span class="b${k}" style="width:${(100 * x).toFixed(2)}%"></span>`).join("")}</span></td>`;
    const sp = (fp.spots || {})[rid];
    const spCell = n === 0 ? `<td class="num" style="color:var(--fg3)">no finder</td><td class="num" style="color:var(--fg3)">–</td>` : sp ? `<td class="num">${pct(sp.pictures_with_a_spot)}</td><td class="num">${pct(sp.spots_on_labeled_object)}</td>` : `<td class="num">–</td><td class="num">–</td>`;
    return `<tr class="${n === 0 ? "ref" : ""}"><td class="st">${esc(d.styles[rid])}</td><td class="num"><b>${pct(s[0])}</b>${vs(0)}</td><td class="num">${pct(s[1])}${vs(1)}</td>${bar}${spCell}</tr>`;
  }).join("");
  const DET = [["object_centre", "center on an object"], ["object_whole", "at least half of a box, center off it"], ["object_part", "less than half of a box"], ["bright_no_object", "no box, bright spot"], ["background", "no box, plain background"]];
  const det = fp.shares_detail ? `<details class="det"><summary>The five finer groups behind these two numbers</summary><div class="tw"><table class="ctab"><thead><tr><th>Crop style</th>${DET.map(([, l]) => `<th class="num wrap">${l} (%)</th>`).join("")}</tr></thead><tbody>` +
    rows.map(rid => `<tr><td class="st">${esc(d.styles[rid])}</td>${DET.map(([k]) => `<td class="num">${pct(fp.shares_detail[rid][k])}</td>`).join("")}</tr>`).join("") +
    `</tbody></table></div><p class="caption">The first two add up to "on an object", the last three to "little or no object". Each crop is checked in this order and counted once, in the first group it fits.</p></details>` : "";
  $("tab").innerHTML = `
    <h2>${esc(ds.name)}: every small crop of the SSL pool</h2>
    <div class="box3"><dl>
      <dt>SSL pictures</dt><dd><b>${fp.pictures.toLocaleString("en-US")}</b> ${esc(ds.what)}</dd>
      <dt>From which set</dt><dd>${esc(ds.set)}. Never used for SSL: ${esc(ds.never)}.</dd>
      <dt>Crops counted</dt><dd><b>${fp.small_crops_per_row.toLocaleString("en-US")}</b> small crops per crop style: the 8 small crops of every picture, as SSL training cut them in repeat 1, first pass over the pictures</dd>
      <dt>Labeled boxes</dt><dd>${esc(ds.boxes)}; used only to count and draw, never in SSL</dd>
      <dt>Percentages</dt><dd>crops in the group ÷ all small crops. Every picture gives exactly 8, so this equals the average of each picture's own percentage.</dd></dl></div>
    <div class="tw"><table class="ctab">
      <thead><tr><th>Crop style</th><th class="num grp0 wrap">On an object (%)</th><th class="num grp1 wrap">Little or no object (%)</th><th>Share of the 8 small crops</th><th class="num wrap">Pictures where the finder found a spot (%)</th><th class="num wrap">Spots inside a labeled box (%)</th></tr></thead>
      <tbody>${tr}</tbody></table></div>
    <p class="caption">Each row adds up to 100 %. Every crop style uses the same crop sizes and the same number of crops; only the position changes. When a finder finds no spot in a picture, all of that picture's crops fall back to random places, the same ones plain DINO uses; "Pictures where the finder found a spot" says how often that does not happen, so a low value there means the row is partly plain DINO. "Spots inside a labeled box" is the share of the finder's spots that land on a labeled object (unlabeled objects count as misses).</p>${det}`;
}

// rounded down, so 49.7 % shows as 49 (still "less than half") and 99.6 % never shows as 100
const pc0 = x => { const v = 100 * x; return v >= 100 ? "100" : v >= 10 ? String(Math.floor(v)) : v >= 0.1 ? (Math.floor(v * 10) / 10).toFixed(1) : "<0.1"; };

function tileCap(t) {
  if (!t.objects.length) return `<span class="none">no labeled object</span>`;
  return t.objects.map(([n, f]) => `<span class="ob"><b>#${n}</b> ${pc0(f)} %${t.centre_on.includes(n) ? ` <i>center</i>` : ""}</span>`).join("");
}

function tileText(t) {
  return t.objects.length ? t.objects.map(([n, f]) => `object ${n}: ${pc0(f)} % of its box inside${t.centre_on.includes(n) ? ", crop center on it" : ""}`).join("; ") : "no labeled object inside";
}

function styleRow(pic, rid, d, ds) {
  const r = pic.rows[rid], first = rid === d.rows[0];
  const same = !first && r.spots === 0;
  const cnt = r.counts.map((c, k) => `<span class="c${k}${c ? "" : " z"}" title="${esc(GROUP_SHORT[k])}">${c} ${esc(GROUP_SHORT[k])}</span>`).join("");
  const note = first ? "random places" : same ? "no spot found in this picture, so these are the random crops of plain DINO" : `${r.spots} spot${r.spots === 1 ? "" : "s"} found`;
  const cap = `${ds.name} · ${pic.name} · ${r.style}: ${r.counts.map((c, k) => `${c} ${GROUP_SHORT[k]}`).join(", ")}`;
  const tiles = r.crops.map((t, m) => {
    const tc = `${ds.name} · ${pic.name} · ${r.style} · crop ${m + 1} (${GROUP_SHORT[t.group]}), cut ${t.box_px[0]} × ${t.box_px[1]} px, fed to the network at 96 × 96 px: ${tileText(t)}`;
    return `<figure class="tile g${t.group}"><img src="${esc(t.img)}" data-zoom="${esc(t.img)}" data-cap="${esc(tc)}" alt="${esc(tc)}" loading="lazy">
      <figcaption><span class="cn"><i class="dot b${t.group}"></i>crop ${m + 1}<small>${t.box_px[0]} × ${t.box_px[1]} px</small></span>${tileCap(t)}</figcaption></figure>`;
  }).join("");
  return `<div class="srow${same ? " same" : ""}">
    <div class="spic"><div class="sty">${esc(r.style)}<small>${r.counts[0]} of 8 on an object</small></div>
      <img src="${esc(r.img)}" data-zoom="${esc(r.img)}" data-cap="${esc(cap)}" alt="${esc(cap)}, picture with numbered crop outlines" loading="lazy">
      <div class="cnt">${cnt}</div><div class="fb">${esc(note)}</div></div>
    <div class="tiles">${tiles}</div></div>`;
}

// the map here is recomputed on this PC; SSL training used the spot file (SARMAE's made on CRC's GPU). Say how they compare.
function spotCheck(F) {
  if (F.matches_spot_file) return `<span class="okc">Same spots as the file SSL training used.</span>`;
  const a = F.spot_file_points, b = F.recomputed_points;
  if (a.length === b.length) {
    const px = Math.max(...a.map((q, i) => Math.max(Math.abs(q[0] - b[i][0]), Math.abs(q[1] - b[i][1]))));
    return `<span class="okc">Same spots as SSL training used, up to ${px} px apart (GPU rounding: the training file was made on CRC's GPU).</span>`;
  }
  return `<span class="noc">Recomputed here: ${b.length} spots; SSL training's file (made on CRC's GPU) has ${a.length}, a small rounding difference near the cut-offs. The crops below use the training file's spots.</span>`;
}

function mapRow(pic, ds) {
  if (!pic.finders) return "";
  const figs = ["brightness", "sarmae", "dinosar"].map(f => {
    const F = pic.finders[f];
    const tested = F.candidates - F.small;
    const cap = `${ds.name} · ${pic.name} · what the ${FINDER_NAME[f]} looks at: ${FINDER_MAP[f]}; ${F.kept} spot${F.kept === 1 ? "" : "s"} kept`;
    const drops = [[F.weak, "do not stand out from their surroundings"], [F.inside_stronger, "lie inside a stronger spot"], [F.relatively_weak, "are under 20 % of the strongest"], [F.beyond_max, "are beyond the limit of 5"]].filter(([k]) => k).map(([k, t]) => `${k} ${t}`);
    return `<figure class="fmap"><figcaption class="fh"><b>${esc(FINDER_NAME[f])}</b><span>${F.kept} spot${F.kept === 1 ? "" : "s"} kept · ${F.kept_on_labeled_object} on a labeled box</span></figcaption>
      <img src="${esc(F.img)}" data-zoom="${esc(F.img)}" data-cap="${esc(cap)}" alt="${esc(cap)}" loading="lazy">
      <figcaption class="fw">Map: ${esc(FINDER_MAP[f])}. Its top 2 % forms ${F.candidates.toLocaleString("en-US")} patch${F.candidates === 1 ? "" : "es"}; ${F.small.toLocaleString("en-US")} are too small (speckle)${tested ? `, of the other ${tested}: ${F.kept} kept${drops.length ? ", " + drops.join(", ") : ""}` : ""}.${F.kept ? "" : " No spot, so this picture keeps plain DINO's random crops."}
      ${spotCheck(F)}</figcaption></figure>`;
  }).join("");
  return `<div class="maps"><div class="mh"><b>What each crop finder looks at</b><span>Each finder makes a map of the picture; the same rule then keeps at most 5 spots. The crops below are placed so a spot sits in their middle half.</span></div><div class="mgrid">${figs}</div></div>`;
}

function gtRow(pic, ds) {
  const area = pic.size[0] * pic.size[1];
  const objs = pic.objects.map(o => `<li><b>#${o.n}</b> ${n1(o.w, 0)} × ${n1(o.h, 0)} px <span>(${(100 * o.picture_share).toFixed(o.picture_share < 0.01 ? 2 : 1)} % of the picture)</span></li>`).join("");
  const cap = `${ds.name} · ${pic.name} · ground truth: ${pic.labeled_boxes} labeled box${pic.labeled_boxes === 1 ? "" : "es"} from the dataset's annotation`;
  return `<div class="srow gt">
    <div class="spic"><div class="sty">Ground truth only<small>${pic.labeled_boxes} labeled box${pic.labeled_boxes === 1 ? "" : "es"}</small></div>
      <img src="${esc(pic.gt_img)}" data-zoom="${esc(pic.gt_img)}" data-cap="${esc(cap)}" alt="${esc(cap)}" loading="lazy"></div>
    <div class="objs"><p>The dataset's own labeled boxes and nothing else, numbered top to bottom. The numbers are the same in every picture and crop below.</p>
      <ol>${objs}</ol></div></div>`;
}

const n1 = (x, d = 1) => x == null ? "–" : (+x).toFixed(d);

function examples(d, ds) {
  const cards = d.pictures.map((p, n) => {
    const src = p.source ? ` · source: <b>${esc(p.source)}</b>` : "";
    return `<article class="ex"><h3><span class="k">#${n + 1}</span>${esc(p.name.split("/").pop())}</h3>
      <div class="meta">${esc(p.name)}${src} · ${p.size[0]} × ${p.size[1]} px · ${p.labeled_boxes} labeled box${p.labeled_boxes === 1 ? "" : "es"}</div>
      ${gtRow(p, ds)}${mapRow(p, ds)}${d.rows.map(rid => styleRow(p, rid, d, ds)).join("")}</article>`;
  }).join("");
  $("exs").innerHTML = `<h2>${esc(ds.name)}: 12 example pictures</h2>
    <p class="note">${esc(ds.pick)} Each example starts with the picture and only its labeled boxes (ground truth), then what each crop finder looks at. Then one line per crop style: on the left the picture (contrast stretched for display) with the 8 small crops outlined in their group color and numbered, and the finder's spots; on the right the same 8 crops as the network receives them (96 × 96 px, shown enlarged), with the part of each labeled box that falls inside drawn dashed green. Under each crop: how much of each labeled object's box lies inside that crop (<b>#2 64 %</b> = 64 % of object 2's box area is in the crop; <i>center</i> = the crop's center point is on that object). These percentages decide the group: the center on an object, or at least 50 % of a box, counts as "on an object"; anything else is "little or no object". Between the ground truth and the crop styles: the map each crop finder makes, with the spots it kept and why others were dropped. Click any picture to zoom.</p>
    ${cards}`;
}

async function show(id) {
  const ds = DS.find(x => x.id === id) || DS[0];
  document.querySelectorAll("#ds button").forEach(b => b.classList.toggle("on", b.dataset.id === ds.id));
  if (!cache[ds.id]) cache[ds.id] = await (await fetch(`findings/crop_examples_${ds.file}.json`, {cache: "no-store"})).json();
  const d = cache[ds.id];
  table(d, ds); examples(d, ds);
}

(async () => {
  shell("findings.html");
  legend();
  $("ds").innerHTML = DS.map(x => `<button type="button" data-id="${x.id}">${x.name}</button>`).join("");
  $("ds").onclick = e => { const b = e.target.closest("button"); if (b) { location.hash = b.dataset.id; } };
  addEventListener("hashchange", () => show(location.hash.slice(1)));
  document.addEventListener("click", e => { const im = e.target.closest("img[data-zoom]"); if (im && typeof openLightbox === "function") { e.preventDefault(); e.stopPropagation(); openLightbox(im.dataset.zoom, im.dataset.cap || ""); } }, true);
  await show(location.hash.slice(1) || "sardet");
})();
