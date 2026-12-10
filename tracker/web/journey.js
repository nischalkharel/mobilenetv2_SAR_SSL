// Draws the story page from journey_data.js (the steps) and journey_lit.js (literature verdicts, once they exist).
(function () {
  const J = window.JOURNEY, L = window.JOURNEY_LIT;
  const $ = id => document.getElementById(id);
  const esc = s => String(s).replace(/[&<>]/g, c => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;" }[c]));
  const STRENGTH = { solid: "Solid", narrow: "Narrow or conditional", open: "Open", known: "Background", dropped: "Withdrawn" };
  const LEVEL = { ours: "Not found in the literature", partly: "Partly known", known: "Already published", open: "Open", pending: "Being checked" };

  $("counters").innerHTML = '<div class="counters">' + J.counters.map(c =>
    `<div class="counter"><b>${esc(c[0])}</b><span>${esc(c[1])}</span><small>${esc(c[2])}</small></div>`).join("") + "</div>";

  $("strip").innerHTML = '<div class="strip">' + J.steps.map((s, i) =>
    (i ? '<span class="sep"></span>' : "") + `<a class="${s.strength}" href="#s${i + 1}" title="${esc(s.title)}">${i + 1}</a>`).join("") + "</div>" +
    '<div class="legend"><span><i class="solid"></i>Solid result</span><span><i class="narrow"></i>Narrow or conditional</span><span><i class="open"></i>Open or next work</span><span><i class="known"></i>Background</span></div>';

  function bars(groups) {
    return (groups || []).map(g => {
      const rows = g.rows.map((r, k) => {
        const gap = g.pairs && k > 0 && k % 2 === 0 ? " gap" : "";
        return `<div class="bar${gap}"><span class="lab">${esc(r[0])}</span><span class="track"><span class="fill ${r[2]}" style="width:${(100 * r[1] / g.max).toFixed(1)}%;display:block"></span></span><span class="val">${r[1].toFixed(1)}${g.unit ? "" : ""}</span></div>`;
      }).join("");
      return `<div class="bars"><div class="cap">${esc(g.cap)}${g.unit ? " (percent of crops)" : " (accuracy, percent)"}</div>${rows}</div>`;
    }).join("");
  }

  $("flow").innerHTML = '<h2>Step by step</h2><div class="jflow">' + J.steps.map((s, i) => {
    const lit = (L && L.steps && L.steps[i + 1]) || s.lit;
    const q = /question/i.test(s.kind) ? " q" : "";
    return `<div class="step${q}" id="s${i + 1}"><span class="num ${s.strength}">${i + 1}</span><div class="card">
      <div class="kind">${esc(s.kind)}</div><h3>${esc(s.title)}</h3><p>${esc(s.text)}</p>${bars(s.bars)}
      ${s.note ? `<div class="note">${esc(s.note)}</div>` : ""}
      ${lit ? `<div class="litline"><b>Literature:</b> <span class="lv ${lit.level}">${LEVEL[lit.level] || lit.level}.</span> ${esc(lit.text)}</div>` : ""}
      <div class="jtags"><span class="jtag"><i class="${s.strength}"></i>${esc(s.strengthText)}</span><span class="jtag">Source: ${esc(s.src)}</span></div>
    </div></div>`;
  }).join("") + "</div>";

  const col = (cls, head, items) => `<div class="col ${cls}"><h3>${head}</h3><ul>${items.map(x => `<li>${esc(x)}</li>`).join("")}</ul></div>`;
  $("verdict").innerHTML = "<h2>How the story holds up</h2><div class='cols'>" + col("s", "Strong", J.verdict.strong) + col("n", "Narrow", J.verdict.narrow) + col("o", "Open", J.verdict.open) + "</div>";

  if (L && L.ideas && L.ideas.length) {
    $("lit").innerHTML = "<h2>What we may be close to</h2><p class='lead'>" + esc(L.intro || "") + "</p><div class='ideas'>" + L.ideas.map((d, i) =>
      `<div class="jidea"><h3>${i + 1}. ${esc(d.idea)}</h3><p>${esc(d.why)}</p><p><b>Experiment:</b> ${esc(d.experiment)}</p><div class="jtags"><span class="jtag">Cost: ${esc(d.cost)}</span><span class="jtag">If it works: ${esc(d.size)}</span><span class="jtag">Risk: ${esc(d.risk)}</span></div></div>`).join("") + "</div>" +
      (L.walked ? `<h2>Already in our results, but under-used</h2><div class="col o"><ul>${L.walked.map(x => `<li>${esc(x)}</li>`).join("")}</ul></div>` : "") +
      (L.level ? `<h2>Honest level</h2><p class="lead">${esc(L.level)}</p>` : "");
    $("lit").innerHTML += `<p class="lead">Full report: reports/Story literature review 2026-12-09.md</p>`;
  } else {
    $("lit").innerHTML = "<h2>What we may be close to</h2><p class='lead'>The in-depth literature review for each step is still running. Its ranked list of ideas will appear here.</p>";
  }
})();
