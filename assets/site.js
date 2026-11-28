(function () {
  "use strict";
  var root = document.documentElement;
  var button = document.querySelector(".theme");
  function isDark() {
    var t = root.getAttribute("data-theme");
    return t ? t === "dark" : window.matchMedia("(prefers-color-scheme: dark)").matches;
  }
  function label() { if (button) button.textContent = isDark() ? "Light mode" : "Dark mode"; }
  if (button) {
    button.addEventListener("click", function () {
      var next = isDark() ? "light" : "dark";
      root.setAttribute("data-theme", next);
      try { localStorage.setItem("theme", next); } catch (e) {}
      label();
    });
    label();
  }
  var chips = Array.prototype.slice.call(document.querySelectorAll(".chip[data-filter]"));
  var cards = Array.prototype.slice.call(document.querySelectorAll(".card[data-cats]"));
  function filter(value) {
    chips.forEach(function (c) { c.setAttribute("aria-pressed", String(c.dataset.filter === value)); });
    cards.forEach(function (card) {
      card.hidden = value !== "all" && card.dataset.cats.split(" ").indexOf(value) < 0;
      card.style.display = card.hidden ? "none" : "";
    });
  }
  chips.forEach(function (c) { c.addEventListener("click", function () { filter(c.dataset.filter); }); });
})();
