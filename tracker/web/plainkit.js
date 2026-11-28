// Shared pieces of the plain pages (plain.html, paper.html): answer chips, bar charts with a no-SSL line, keys, close-ups.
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

