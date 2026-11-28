/* A browser re-implementation of SmartDustbin's zone logic and open-loop movement plans.
   Constants match smart_dustbin/config.py, vision.py, actions.py and simulation.py in the project. */
(function () {
  "use strict";
  var W = 640, H = 480;
  var ZONES = { FRONT: [224, 0, 416, 144], BACK: [224, 336, 416, 480], LEFT: [0, 144, 160, 336], RIGHT: [480, 144, 640, 336] };
  var PLAN = { FRONT: [["U", 1.0]], BACK: [["D", 1.0]], LEFT: [["L", 0.5], ["U", 1.0]], RIGHT: [["R", 0.5], ["U", 1.0]] };
  var WORDS = { U: "forward", D: "backward", L: "turn left", R: "turn right", S: "stop" };
  var START = { x: 320, y: 408, heading: 0 }, PAUSE = 0.2, TURN = 180;
  var canvas = document.getElementById("room"), g = canvas.getContext("2d");
  var speed = document.getElementById("speed"), speedOut = document.getElementById("speed-value");
  var status = document.getElementById("dustbin-status");
  var object = null, frame = 0;

  function zoneAt(x, y) {
    for (var name in ZONES) { var z = ZONES[name]; if (x >= z[0] && x <= z[2] && y >= z[1] && y <= z[3]) return name; }
    return null;
  }
  function segments(zone) {
    var list = [];
    PLAN[zone].forEach(function (step, i) { if (i) list.push(["S", PAUSE]); list.push(step); });
    return list;
  }
  function poseAt(zone, t, v) {
    var p = { x: START.x, y: START.y, heading: 0 }, command = "S", left = t;
    segments(zone).forEach(function (s) {
      var d = Math.min(Math.max(left, 0), s[1]);
      if (left > 0 && left <= s[1]) command = s[0];
      var rad = p.heading * Math.PI / 180;
      if (s[0] === "U") { p.x += v * Math.sin(rad) * d; p.y -= v * Math.cos(rad) * d; }
      if (s[0] === "D") { p.x -= v * Math.sin(rad) * d; p.y += v * Math.cos(rad) * d; }
      if (s[0] === "L") p.heading -= TURN * d;
      if (s[0] === "R") p.heading += TURN * d;
      left -= s[1];
    });
    return { pose: p, command: command };
  }
  function draw(pose, trail) {
    g.fillStyle = "#8d8f92"; g.fillRect(0, 0, W, H);
    g.lineWidth = 2; g.font = "bold 14px system-ui, sans-serif";
    Object.keys(ZONES).forEach(function (name, i) {
      var z = ZONES[name], c = ["#2ecc40", "#ffd000", "#00d5ff", "#ff7ad9"][i];
      g.strokeStyle = c; g.strokeRect(z[0] + 1, z[1] + 1, z[2] - z[0] - 2, z[3] - z[1] - 2);
      g.fillStyle = "#111"; g.fillText(name, z[0] + 9, z[1] + 21);
      g.fillStyle = c; g.fillText(name, z[0] + 8, z[1] + 20);
    });
    g.setLineDash([6, 5]); g.strokeStyle = "#fff"; g.strokeRect(260, 348, 120, 120); g.setLineDash([]);
    if (trail.length > 1) {
      g.beginPath(); g.strokeStyle = "#fff"; g.moveTo(trail[0].x, trail[0].y);
      trail.forEach(function (q) { g.lineTo(q.x, q.y); }); g.stroke();
    }
    if (object) { g.beginPath(); g.fillStyle = "#e0211b"; g.arc(object.x, object.y, 16, 0, 2 * Math.PI); g.fill(); }
    g.save(); g.translate(pose.x, pose.y); g.rotate(pose.heading * Math.PI / 180);
    g.fillStyle = "#32333a"; g.fillRect(-36, -50, 72, 100); g.fillStyle = "#a8aab0"; g.fillRect(-36, -50, 72, 12); g.restore();
  }
  function throwAt(x, y) {
    cancelAnimationFrame(frame);
    object = { x: x, y: y };
    var zone = zoneAt(x, y);
    if (!zone) { draw(START, []); status.textContent = "Object at (" + x + ", " + y + ") is outside every zone, so the program does nothing."; return; }
    var v = Number(speed.value), list = segments(zone), total = list.reduce(function (a, s) { return a + s[1]; }, 0);
    var plan = PLAN[zone].map(function (s) { return WORDS[s[0]] + " " + s[1].toFixed(1) + " s"; }).join(", then ");
    var trail = [], began = null;
    var reduce = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
    function step(now) {
      if (began === null) began = now;
      var t = reduce ? total : Math.min((now - began) / 1000, total);
      if (reduce) for (var s = 0; s < total; s += 0.05) trail.push(poseAt(zone, s, v).pose);
      var r = poseAt(zone, t, v); trail.push(r.pose); draw(r.pose, trail);
      if (t < total) { status.textContent = "Zone " + zone + ". Plan: " + plan + ". Now: " + WORDS[r.command] + "."; frame = requestAnimationFrame(step); return; }
      var miss = Math.hypot(r.pose.x - x, r.pose.y - y);
      status.textContent = "Zone " + zone + ". Plan: " + plan + ". The bin stops " + Math.round(miss) + " px from the object: the movement is fixed and the camera does not steer it.";
    }
    frame = requestAnimationFrame(step);
  }
  canvas.addEventListener("click", function (e) {
    var r = canvas.getBoundingClientRect();
    throwAt(Math.round((e.clientX - r.left) / r.width * W), Math.round((e.clientY - r.top) / r.height * H));
  });
  document.querySelectorAll("[data-throw]").forEach(function (b) {
    b.addEventListener("click", function () { var p = b.dataset.throw.split(",").map(Number); throwAt(p[0], p[1]); });
  });
  speed.addEventListener("input", function () { speedOut.textContent = speed.value; if (object) throwAt(object.x, object.y); });
  speedOut.textContent = speed.value;
  draw(START, []);
  window.dustbinDemo = { zoneAt: zoneAt, endPose: function (zone, v) { return poseAt(zone, 99, v).pose; } };
})();
