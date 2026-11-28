/* Threshold explorer over the 61 held-out test patients; data exported from the project notebook. */
(function () {
  "use strict";
  var D = window.HEART, NS = "http://www.w3.org/2000/svg";
  var model = document.getElementById("model"), slider = document.getElementById("threshold"), out = document.getElementById("threshold-value");
  var strip = document.getElementById("strip");
  Object.keys(D.models).forEach(function (name) {
    var o = document.createElement("option"); o.value = o.textContent = name; model.appendChild(o);
  });
  function el(name, attrs, text) {
    var n = document.createElementNS(NS, name);
    for (var k in attrs) n.setAttribute(k, attrs[k]);
    if (text !== undefined) n.textContent = text;
    return n;
  }
  function ratio(a, b) { return b ? (a / b * 100).toFixed(1) + "%" : "n/a"; }
  function set(id, v) { document.getElementById(id).textContent = v; }
  function draw() {
    var t = Number(slider.value), p = D.models[model.value];
    var tp = 0, fp = 0, tn = 0, fn = 0;
    D.y.forEach(function (y, i) {
      var flag = p[i] >= t;
      if (y === 1) { if (flag) tp++; else fn++; } else { if (flag) fp++; else tn++; }
    });
    out.textContent = t.toFixed(2);
    set("tp", tp); set("fn", fn); set("fp", fp); set("tn", tn);
    set("sens", ratio(tp, tp + fn)); set("spec", ratio(tn, tn + fp)); set("prec", ratio(tp, tp + fp)); set("acc", ratio(tp + tn, D.y.length));
    set("summary", "At this threshold the model misses " + fn + " of " + (tp + fn) + " patients with disease and raises " + fp + " false alarms among " + (tn + fp) + " patients without it.");
    var W = 760, H = 230, x0 = 130, x1 = 740;
    function x(v) { return x0 + v * (x1 - x0); }
    strip.innerHTML = ""; strip.setAttribute("viewBox", "0 0 " + W + " " + H);
    [0, 0.25, 0.5, 0.75, 1].forEach(function (v) {
      strip.appendChild(el("line", { x1: x(v), y1: 12, x2: x(v), y2: 190, stroke: "var(--edge)" }));
      strip.appendChild(el("text", { x: x(v), y: 208, "text-anchor": "middle" }, v.toFixed(2)));
    });
    strip.appendChild(el("text", { x: (x0 + x1) / 2, y: 226, "text-anchor": "middle" }, "model's predicted probability of disease"));
    [[1, "Has disease", 55, "var(--s2)"], [0, "No disease", 140, "var(--s1)"]].forEach(function (row) {
      strip.appendChild(el("text", { x: x0 - 14, y: row[2] + 4, "text-anchor": "end", "class": "strong" }, row[1]));
      var k = 0;
      D.y.forEach(function (y, i) {
        if (y !== row[0]) return;
        var jitter = ((k++ * 37) % 49) - 24, wrong = (p[i] >= t) !== (y === 1);
        var c = el("circle", { cx: x(p[i]), cy: row[2] + jitter, r: 6, fill: wrong ? "none" : row[3], stroke: row[3], "stroke-width": wrong ? 3 : 1 });
        c.appendChild(el("title", {}, row[1] + ", probability " + p[i].toFixed(2) + (wrong ? " (wrong at this threshold)" : "")));
        strip.appendChild(c);
      });
    });
    strip.appendChild(el("line", { x1: x(t), y1: 6, x2: x(t), y2: 192, stroke: "var(--ink)", "stroke-width": 2.5, "stroke-dasharray": "6 4" }));
  }
  model.addEventListener("change", draw);
  slider.addEventListener("input", draw);
  model.value = "Logistic Regression";
  draw();
})();
