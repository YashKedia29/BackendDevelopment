// Slide viewer for the PBL presentation page.
// Without this script every slide is simply shown one under the other, so the page still works.
// With it, one slide is shown at a time with Previous/Next, thumbnails, keyboard, swipe and full screen.
(function () {
  "use strict";
  var deck = document.getElementById("deck");
  if (!deck) return;

  var stage = document.getElementById("deck-stage");
  var slides = Array.prototype.slice.call(deck.querySelectorAll(".deck-slide"));
  var thumbs = Array.prototype.slice.call(deck.querySelectorAll(".deck-thumb"));
  var bar = deck.querySelector(".deck-bar");
  var hint = deck.querySelector(".deck-hint");
  var thumbList = deck.querySelector(".deck-thumbs");
  var prev = deck.querySelector("[data-prev]");
  var next = deck.querySelector("[data-next]");
  var full = deck.querySelector("[data-fullscreen]");
  var counter = deck.querySelector("[data-current]");
  var titleEl = deck.querySelector("[data-slide-title]");
  var total = slides.length;
  var current = 0;

  deck.classList.add("deck--on");
  bar.hidden = false;
  hint.hidden = false;
  thumbList.hidden = false;

  function fromHash() {
    var m = /^#slide-(\d+)$/.exec(window.location.hash);
    var n = m ? parseInt(m[1], 10) : 1;
    return Math.min(Math.max(n, 1), total) - 1;
  }

  // Slide images are lazy-loaded, which never fires for hidden ones, so load neighbours ourselves.
  function preload(i) {
    if (i < 0 || i >= total) return;
    var img = slides[i].querySelector("img");
    if (img && !img.complete) { img.loading = "eager"; }
    if (img && img.getAttribute("data-preloaded") !== "1") {
      img.setAttribute("data-preloaded", "1");
      var warm = new Image();
      warm.src = img.currentSrc || img.src;
    }
  }

  function show(i, updateHash) {
    current = Math.min(Math.max(i, 0), total - 1);
    slides.forEach(function (el, k) {
      var on = k === current;
      el.classList.toggle("is-current", on);
      el.setAttribute("aria-hidden", on ? "false" : "true");
    });
    thumbs.forEach(function (t, k) {
      t.setAttribute("aria-current", k === current ? "true" : "false");
      t.classList.toggle("is-current", k === current);
    });
    counter.textContent = String(current + 1);
    titleEl.textContent = slides[current].getAttribute("data-title");
    prev.disabled = current === 0;
    next.disabled = current === total - 1;
    preload(current); preload(current + 1); preload(current - 1);
    if (updateHash !== false && window.history && window.history.replaceState) {
      window.history.replaceState(null, "", "#slide-" + (current + 1));
    }
    var active = thumbs[current];
    if (active && thumbList.scrollWidth > thumbList.clientWidth) {
      thumbList.scrollTo({ left: active.offsetLeft - (thumbList.clientWidth - active.offsetWidth) / 2, behavior: "smooth" });
    }
  }

  prev.addEventListener("click", function () { show(current - 1); });
  next.addEventListener("click", function () { show(current + 1); });
  thumbs.forEach(function (t) {
    t.addEventListener("click", function () {
      show(parseInt(t.getAttribute("data-go"), 10) - 1);
      stage.scrollIntoView({ block: "nearest", behavior: "smooth" });
    });
  });
  Array.prototype.forEach.call(document.querySelectorAll(".deck-outline a[data-go]"), function (a) {
    a.addEventListener("click", function (e) {
      e.preventDefault();
      show(parseInt(a.getAttribute("data-go"), 10) - 1);
      deck.scrollIntoView({ behavior: "smooth", block: "start" });
    });
  });

  // Keyboard: arrows anywhere on the page; Space/PageUp/PageDown only while the viewer has focus,
  // so normal page scrolling is not hijacked.
  document.addEventListener("keydown", function (e) {
    if (e.altKey || e.ctrlKey || e.metaKey) return;
    var t = e.target, tag = (t && t.tagName) || "";
    if (tag === "INPUT" || tag === "TEXTAREA" || tag === "SELECT") return;
    var inDeck = deck.contains(t) || document.fullscreenElement === stage;
    switch (e.key) {
      case "ArrowRight": show(current + 1); break;
      case "ArrowLeft": show(current - 1); break;
      case "Home": if (!inDeck) return; show(0); break;
      case "End": if (!inDeck) return; show(total - 1); break;
      case "PageDown": if (!inDeck) return; show(current + 1); break;
      case "PageUp": if (!inDeck) return; show(current - 1); break;
      case " ": if (!inDeck || tag === "BUTTON") return; show(e.shiftKey ? current - 1 : current + 1); break;
      case "f": case "F": if (!full || full.hidden) return; toggleFull(); break;
      default: return;
    }
    e.preventDefault();
  });

  // Swipe on touch screens
  var startX = null, startY = null;
  stage.addEventListener("touchstart", function (e) {
    if (e.touches.length !== 1) { startX = null; return; }
    startX = e.touches[0].clientX; startY = e.touches[0].clientY;
  }, { passive: true });
  stage.addEventListener("touchend", function (e) {
    if (startX === null) return;
    var dx = e.changedTouches[0].clientX - startX, dy = e.changedTouches[0].clientY - startY;
    startX = null;
    if (Math.abs(dx) > 40 && Math.abs(dx) > Math.abs(dy) * 1.5) show(current + (dx < 0 ? 1 : -1));
  }, { passive: true });

  // Clicking the slide moves forward (left third goes back)
  stage.addEventListener("click", function (e) {
    var box = stage.getBoundingClientRect();
    show(current + (e.clientX - box.left < box.width / 3 ? -1 : 1));
  });

  // Full screen (not available everywhere, e.g. iPhone Safari - the button then stays hidden)
  function toggleFull() {
    if (document.fullscreenElement) { document.exitFullscreen(); }
    else if (stage.requestFullscreen) { stage.requestFullscreen(); }
  }
  if (stage.requestFullscreen && full) {
    full.hidden = false;
    full.addEventListener("click", toggleFull);
    document.addEventListener("fullscreenchange", function () {
      full.textContent = document.fullscreenElement ? "Exit full screen" : "Full screen";
    });
  }

  window.addEventListener("hashchange", function () {
    if (/^#slide-\d+$/.test(window.location.hash)) show(fromHash(), false);
  });

  show(fromHash(), false);
})();
