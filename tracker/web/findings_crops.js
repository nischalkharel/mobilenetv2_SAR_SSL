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
  const cnt = r.counts.map((c, k) => `<span class="c${k}${c ? "" : " z"}" title="${esc(GROUP_SHORT[k])}">${c}</span>`).join("");
  const note = first ? "random places" : same ? "no spot found in this picture, so these are the random crops of plain DINO" : `${r.spots} spot${r.spots === 1 ? "" : "s"} found`;
  const cap = `${ds.name} · ${pic.name} · ${r.style}: ${r.counts.map((c, k) => `${c} ${GROUP_SHORT[k]}`).join(", ")}`;
  const tiles = r.crops.map((t, m) => {
    const tc = `${ds.name} · ${pic.name} · ${r.style} · crop ${m + 1} (${GROUP_SHORT[t.group]}), cut ${t.box_px[0]} × ${t.box_px[1]} px, fed to the network at 96 × 96 px: ${tileText(t)}`;
    return `<figure class="tile g${t.group}"><img src="${esc(t.img)}" data-zoom="${esc(t.img)}" data-cap="${esc(tc)}" alt="${esc(tc)}" loading="lazy">
      <figcaption><span class="cn"><i class="dot b${t.group}"></i>crop ${m + 1}<small>${t.box_px[0]} × ${t.box_px[1]} px</small></span>${tileCap(t)}</figcaption></figure>`;
  }).join("");
  return `<div class="srow${same ? " same" : ""}">
    <div class="spic"><div class="sty">${esc(r.style)}<small>${r.counts[0] + r.counts[1]} of 8 on an object</small></div>
      <img src="${esc(r.img)}" data-zoom="${esc(r.img)}" data-cap="${esc(cap)}" alt="${esc(cap)}, picture with numbered crop outlines" loading="lazy">
      <div class="cnt">${cnt}</div><div class="fb">${esc(note)}</div></div>
    <div class="tiles">${tiles}</div></div>`;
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
      ${gtRow(p, ds)}${d.rows.map(rid => styleRow(p, rid, d, ds)).join("")}</article>`;
  }).join("");
  $("exs").innerHTML = `<h2>${esc(ds.name)}: 12 example pictures</h2>
    <p class="note">${esc(ds.pick)} Each example starts with the picture and only its labeled boxes (ground truth). Then one line per crop style: on the left the picture (contrast stretched for display) with the 8 small crops outlined in their group color and numbered, and the finder's spots; on the right the same 8 crops as the network receives them (96 × 96 px, shown enlarged), with the part of each labeled box that falls inside drawn dashed green. Under each crop: how much of each labeled object's box lies inside that crop (<b>#2 64 %</b> = 64 % of object 2's box area is in the crop; <i>center</i> = the crop's center point is on that object). These percentages decide the group: the center on an object, or at least 50 % of a box, counts as "on an object". Click any picture to zoom.</p>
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
