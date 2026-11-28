/* Draws the QuickBite demo from assets/data/quickbite.js (exported from the project notebook). */
(function () {
  "use strict";
  var D = window.QUICKBITE, NS = "http://www.w3.org/2000/svg";
  function el(name, attrs, text) {
    var n = document.createElementNS(NS, name);
    for (var k in attrs) n.setAttribute(k, attrs[k]);
    if (text !== undefined) n.textContent = text;
    return n;
  }
  function pct(v, d) { return (v * 100).toFixed(d === undefined ? 1 : d) + "%"; }

  /* ---------- ratings: national first, then city by city ---------- */
  var chart = document.getElementById("promo-chart"), say = document.getElementById("promo-say");
  var table = document.getElementById("promo-table");
  var views = { national: ["National"], city: ["National", "Lahore", "Karachi", "Islamabad", "Peshawar"] };
  function drawPromo(view) {
    var rows = D.promo.filter(function (r) { return views[view === "mix" ? "city" : view].indexOf(r.city) >= 0; });
    var W = 760, rowH = 58, H = rows.length * rowH + 50, x0 = 130, x1 = 690, lo = 3.4, hi = 4.6;
    function x(v) { return x0 + (v - lo) / (hi - lo) * (x1 - x0); }
    chart.innerHTML = "";
    chart.setAttribute("viewBox", "0 0 " + W + " " + H);
    for (var t = lo; t <= hi + 0.001; t += 0.2) {
      chart.appendChild(el("line", { x1: x(t), y1: 8, x2: x(t), y2: H - 36, stroke: "var(--edge)" }));
      chart.appendChild(el("text", { x: x(t), y: H - 16, "text-anchor": "middle" }, t.toFixed(1)));
    }
    rows.forEach(function (r, i) {
      var y = 34 + i * rowH, diff = r.promo.mean - r.none.mean;
      chart.appendChild(el("text", { x: x0 - 16, y: y + 5, "text-anchor": "end", "class": "strong" }, r.city));
      chart.appendChild(el("line", { x1: x(r.none.mean), y1: y, x2: x(r.promo.mean), y2: y, stroke: "var(--s3)", "stroke-width": 3 }));
      [["none", "var(--s3)", "No promo"], ["promo", "var(--s2)", "Promo"]].forEach(function (s) {
        var c = el("circle", { cx: x(r[s[0]].mean), cy: y, r: 8, fill: s[1] });
        c.appendChild(el("title", {}, r.city + ", " + s[2] + ": " + r[s[0]].mean.toFixed(2) + " stars from " + r[s[0]].n.toLocaleString() + " rated orders"));
        chart.appendChild(c);
      });
      var label = (diff >= 0 ? "+" : "") + diff.toFixed(2);
      if (view === "mix" && r.city !== "National") label += "   promo used on " + pct(r.promo_share_of_orders, 0) + " of orders";
      chart.appendChild(el("text", { x: Math.max(x(r.none.mean), x(r.promo.mean)) + 14, y: y - 10, "class": "strong" }, label));
    });
    var n = D.promo[0];
    var text = {
      national: "Across all cities, orders with a promo are rated higher (" + n.promo.mean.toFixed(2) + " against " + n.none.mean.toFixed(2) + "). Marketing's claim looks right.",
      city: "Split by city, the result reverses: in every city, orders with a promo are rated lower. This is Simpson's paradox.",
      mix: "Why? Cities that rate highly also use many more promos, so the national average mixes up the city with the discount. This is observational data: it does not show that promos cause lower ratings."
    };
    say.textContent = text[view];
    table.innerHTML = "<tr><th>City</th><th>No promo</th><th>Promo</th><th>Difference</th><th>Orders using a promo</th></tr>" +
      D.promo.map(function (r) {
        return "<tr><td>" + r.city + "</td><td>" + r.none.mean.toFixed(2) + "</td><td>" + r.promo.mean.toFixed(2) + "</td><td>" +
          (r.promo.mean - r.none.mean).toFixed(2) + "</td><td>" + pct(r.promo_share_of_orders) + "</td></tr>";
      }).join("");
    document.querySelectorAll("[data-view]").forEach(function (b) { b.setAttribute("aria-pressed", String(b.dataset.view === view)); });
  }
  document.querySelectorAll("[data-view]").forEach(function (b) { b.addEventListener("click", function () { drawPromo(b.dataset.view); }); });
  drawPromo("national");

  /* ---------- weekly cancellation rate by app build ---------- */
  var rel = document.getElementById("release-chart"), boxes = document.getElementById("release-boxes");
  var names = Object.keys(D.release), colours = ["var(--s2)", "var(--s1)", "var(--s4)", "var(--s3)"];
  var weeks = {};
  names.forEach(function (k) { D.release[k].forEach(function (p) { weeks[p[0]] = true; }); });
  weeks = Object.keys(weeks).sort();
  names.forEach(function (k, i) {
    var label = document.createElement("label");
    label.innerHTML = '<input type="checkbox" checked value="' + k + '"> <span><i style="display:inline-block;width:12px;height:12px;border-radius:50%;background:' + colours[i] + '"></i> ' + k + "</span>";
    boxes.appendChild(label);
  });
  function drawRelease() {
    var on = Array.prototype.map.call(boxes.querySelectorAll("input:checked"), function (b) { return b.value; });
    var W = 760, H = 320, x0 = 50, x1 = 730, y0 = 270, y1 = 16, max = 0.12;
    function x(w) { return x0 + weeks.indexOf(w) / (weeks.length - 1) * (x1 - x0); }
    function y(v) { return y0 - v / max * (y0 - y1); }
    rel.innerHTML = ""; rel.setAttribute("viewBox", "0 0 " + W + " " + H);
    for (var v = 0; v <= max + 0.001; v += 0.03) {
      rel.appendChild(el("line", { x1: x0, y1: y(v), x2: x1, y2: y(v), stroke: "var(--edge)" }));
      rel.appendChild(el("text", { x: x0 - 8, y: y(v) + 4, "text-anchor": "end" }, Math.round(v * 100) + "%"));
    }
    weeks.forEach(function (w, i) { if (i % 3 === 0) rel.appendChild(el("text", { x: x(w), y: y0 + 24, "text-anchor": "middle" }, w.slice(5))); });
    rel.appendChild(el("text", { x: (x0 + x1) / 2, y: H - 6, "text-anchor": "middle" }, "week starting, 2026 (month-day)"));
    names.forEach(function (k, i) {
      if (on.indexOf(k) < 0) return;
      var pts = D.release[k];
      rel.appendChild(el("polyline", { points: pts.map(function (p) { return x(p[0]) + "," + y(p[1]); }).join(" "), fill: "none", stroke: colours[i], "stroke-width": i === 0 ? 3.5 : 2 }));
      pts.forEach(function (p) {
        var c = el("circle", { cx: x(p[0]), cy: y(p[1]), r: 5, fill: colours[i] });
        c.appendChild(el("title", {}, k + ", week of " + p[0] + ": " + pct(p[1]) + " cancelled of " + p[2].toLocaleString() + " orders"));
        rel.appendChild(c);
      });
    });
  }
  boxes.addEventListener("change", drawRelease);
  drawRelease();
})();
