// Finding 1: where DINO's 8 small SSL crops land, per dataset. Reads tracker/web/findings/crop_examples_<pool>.json,
// written by CropPlacement/analysis/crop_examples.py (full-pool shares from CropPlacement/outputs/measure/<pool>.json).
const DS = [
  {id: "atrnet", file: "atrnet", name: "ATRNet-STAR",
   what: "vehicle chips, 128 × 128 px, one vehicle per chip",
   boxes: "the vehicle box from each chip's ATRNet-STAR annotation",
   pick: "12 chips drawn at random from the SSL pool."},
  {id: "sardet", file: "sardet", name: "SARDet-100K",
   what: "whole scenes from 9 source datasets, 224 to 800 px",
   boxes: "the object boxes of SARDet-100K's annotation files (ships, aircraft, cars, tanks, bridges, harbors)",
   pick: "12 scenes with at least one labeled object, taken in turn from each source dataset so every source shows up."},
  {id: "fair", file: "fair_tiles", name: "FAIR-CSAR",
   what: "512 × 512 px tiles cut from Gaofen-3 1 m scenes",
   boxes: "the object boxes of FAIR-CSAR's annotation files",
   pick: "12 tiles with at least one labeled object, drawn from the 142 pool tiles whose picture file is on this computer (the pool has 19,036)."},
];
const GROUP_SHORT = ["object in the center", "at least half an object", "less than half an object", "no object"];
const GROUP_DEF = [
  "the crop's center point lies inside a labeled box",
  "the crop holds at least half of some labeled box",
  "the crop touches a labeled box, but holds less than half of it",
  "the crop touches no labeled box",
];
const pct = x => (100 * x).toFixed(1);
const cache = {};

function legend() {
  $("legend").innerHTML = GROUP_SHORT.map((g, k) => `<span title="${esc(GROUP_DEF[k])}"><i class="c${k}"></i><b class="c${k}">${esc(g)}</b>: ${esc(GROUP_DEF[k])}</span>`).join("")
    + `<span><i class="box"></i>labeled box from the dataset's annotation</span><span><i class="spot"></i>spot the crop finder picked</span>`;
}

function table(d, ds) {
  const fp = d.full_pool, rows = d.rows;
  const ref = fp.shares[rows[0]], on = s => s[0] + s[1];
  const tr = rows.map((rid, n) => {
    const s = fp.shares[rid];
    const cells = s.map(x => `<td class="num">${pct(x)}</td>`).join("");
    const onCell = n === 0 ? `<td class="num"><b>${pct(on(s))}</b></td>` : `<td class="num"><b>${pct(on(s))}</b> <span style="color:var(--fg3)">vs ${pct(on(ref))} random</span></td>`;
    const noCell = n === 0 ? `<td class="num">${pct(s[3])}</td>` : `<td class="num">${pct(s[3])} <span style="color:var(--fg3)">vs ${pct(ref[3])}</span></td>`;
    const bar = `<td><span class="stack" aria-hidden="true">${s.map((x, k) => `<span class="b${k}" style="width:${(100 * x).toFixed(2)}%"></span>`).join("")}</span></td>`;
    const sp = (fp.spots || {})[rid];
    const spCell = n === 0 ? `<td class="num" style="color:var(--fg3)">random</td><td class="num" style="color:var(--fg3)">–</td>` : sp ? `<td class="num">${pct(sp.pictures_with_a_spot)}</td><td class="num">${pct(sp.spots_on_labeled_object)}</td>` : `<td class="num">–</td><td class="num">–</td>`;
    return `<tr class="${n === 0 ? "ref" : ""}"><td class="st">${esc(d.styles[rid])}</td>${cells}${bar}${onCell}${noCell}${spCell}</tr>`;
  }).join("");
  $("tab").innerHTML = `
    <h2>${esc(ds.name)}: every small crop of the SSL pool</h2>
    <div class="facts"><span>SSL pictures: <b>${fp.pictures.toLocaleString("en-US")}</b> (${esc(ds.what)})</span>
      <span>Small crops counted per crop style: <b>${fp.small_crops_per_row.toLocaleString("en-US")}</b> (8 per picture)</span>
      <span>Labeled boxes: ${esc(ds.boxes)}</span></div>
    <div class="tw"><table class="ctab">
      <thead><tr><th>Crop style</th><th class="num grp0">Object in the center (%)</th><th class="num grp1">At least half an object (%)</th><th class="num grp2">Less than half (%)</th><th class="num grp3">No object (%)</th><th>Share of the 8 small crops</th><th class="num">On an object (first two, %)</th><th class="num">No object (%)</th><th class="num">Pictures where the finder found a spot (%)</th><th class="num">Spots inside a labeled box (%)</th></tr></thead>
      <tbody>${tr}</tbody></table></div>
    <p class="caption">Each row adds up to 100 %. "On an object" = object in the center + at least half an object. Every crop style uses the same crop sizes and the same number of crops; only the position changes. When a finder finds no spot in a picture, all of that picture's crops fall back to random places, the same ones plain DINO uses; "Pictures where the finder found a spot" says how often that does not happen, so a low value there means the row is partly plain DINO. "Spots inside a labeled box" is the share of the finder's spots that land on a labeled object (unlabeled objects count as misses).</p>`;
}

function panel(pic, rid, d, ds) {
  const r = pic.rows[rid], first = rid === d.rows[0];
  const same = !first && r.spots === 0;
  const cnt = r.counts.map((c, k) => `<span class="c${k}${c ? "" : " z"}" title="${esc(GROUP_SHORT[k])}">${c}</span>`).join("");
  const note = first ? "random places" : same ? "no spot found in this picture, so these are the random crops of plain DINO" : `${r.spots} spot${r.spots === 1 ? "" : "s"} found`;
  const cap = `${ds.name} · ${pic.name} · ${r.style}: ${r.counts.map((c, k) => `${c} ${GROUP_SHORT[k]}`).join(", ")}`;
  return `<div class="pan${same ? " same" : ""}">
    <div class="sty">${esc(r.style)}<small>${r.counts[0] + r.counts[1]} of 8 on an object</small></div>
    <img src="${esc(r.img)}" data-zoom="${esc(r.img)}" data-cap="${esc(cap)}" alt="${esc(cap)}, picture with crop outlines" loading="lazy">
    <img src="${esc(r.crops_img)}" data-zoom="${esc(r.crops_img)}" data-cap="${esc(cap + " (the 8 small crops as the network receives them, 96 × 96 px)")}" alt="the 8 small crops" loading="lazy">
    <div class="cnt">${cnt}</div>
    <div class="fb">${esc(note)}</div></div>`;
}

function examples(d, ds) {
  const cards = d.pictures.map((p, n) => {
    const src = p.source ? ` · source: <b>${esc(p.source)}</b>` : "";
    return `<article class="ex"><h3><span class="k">#${n + 1}</span>${esc(p.name.split("/").pop())}</h3>
      <div class="meta">${esc(p.name)}${src} · ${p.size[0]} × ${p.size[1]} px · ${p.labeled_boxes} labeled box${p.labeled_boxes === 1 ? "" : "es"}</div>
      <div class="grid4">${d.rows.map(rid => panel(p, rid, d, ds)).join("")}</div></article>`;
  }).join("");
  $("exs").innerHTML = `<h2>${esc(ds.name)}: 12 example pictures</h2>
    <p class="note">${esc(ds.pick)} Top: the picture (contrast stretched for display) with its labeled boxes, the 8 small crops outlined in their group color and the finder's spots. Below: the same 8 crops resized to 96 × 96 px, as the network receives them. Click any picture to zoom. The colored numbers count the 8 crops per group.</p>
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
