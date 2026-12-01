// Coursework finder: text search + technology filters on index.html.
// The page is fully usable without this script; it only hides non-matching entries.
(function () {
  "use strict";
  var input = document.getElementById("q");
  if (!input) return;
  document.documentElement.classList.add("js");

  var entries = Array.prototype.slice.call(document.querySelectorAll(".entry"));
  var chips = Array.prototype.slice.call(document.querySelectorAll(".chip[data-tag]"));
  var clearButtons = Array.prototype.slice.call(document.querySelectorAll("[data-clear]"));
  var status = document.getElementById("status");
  var empty = document.getElementById("empty");
  var active = [];

  function apply() {
    var words = input.value.toLowerCase().split(/\s+/).filter(Boolean);
    var shown = 0;

    entries.forEach(function (el) {
      var text = el.getAttribute("data-text");
      var tags = el.getAttribute("data-tags").split("|");
      var ok = words.every(function (w) { return text.indexOf(w) !== -1; }) &&
               active.every(function (t) { return tags.indexOf(t) !== -1; });
      el.classList.toggle("is-hidden", !ok);
      if (ok) shown++;
    });

    // Hide unit/section groups that have no visible entries
    document.querySelectorAll(".group, .part").forEach(function (g) {
      g.classList.toggle("is-hidden", !g.querySelector(".entry:not(.is-hidden)"));
    });

    var filtering = words.length > 0 || active.length > 0;
    status.textContent = filtering ? shown + " of " + entries.length + " shown" : entries.length + " items";
    empty.hidden = shown !== 0;
    clearButtons.forEach(function (b) { if (b.classList.contains("chip")) b.hidden = !filtering; });
  }

  chips.forEach(function (chip) {
    chip.addEventListener("click", function () {
      var tag = chip.getAttribute("data-tag");
      var on = chip.getAttribute("aria-pressed") !== "true";
      chip.setAttribute("aria-pressed", String(on));
      active = on ? active.concat(tag) : active.filter(function (t) { return t !== tag; });
      apply();
    });
  });

  clearButtons.forEach(function (b) {
    b.addEventListener("click", function () {
      input.value = "";
      active = [];
      chips.forEach(function (c) { c.setAttribute("aria-pressed", "false"); });
      apply();
      input.focus();
    });
  });

  input.addEventListener("input", apply);
  input.addEventListener("keydown", function (e) {
    if (e.key === "Escape" && input.value) { input.value = ""; apply(); }
  });

  // "/" focuses the search box, like many documentation sites
  document.addEventListener("keydown", function (e) {
    var tag = (document.activeElement && document.activeElement.tagName) || "";
    if (e.key === "/" && tag !== "INPUT" && tag !== "TEXTAREA") { e.preventDefault(); input.focus(); }
  });

  apply();
})();
