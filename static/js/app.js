// Vernon Midwifery client education: navigation and search only.
(function () {
  "use strict";
  document.documentElement.classList.add("js");
  var strings = {};
  try {
    strings = JSON.parse(document.getElementById("strings").textContent);
  } catch (e) {}

  // Offline support
  if ("serviceWorker" in navigator) {
    window.addEventListener("load", function () {
      navigator.serviceWorker.register("/sw.js").catch(function () {});
    });
  }

  // Home page: By visit / By topic
  var toggle = document.querySelector(".view-toggle");
  if (toggle) {
    var KEY = "vm-view";
    var VIEWS = ["visit", "topic"];
    var fromUrl = new URLSearchParams(location.search).get("view");
    var stored = null;
    try { stored = localStorage.getItem(KEY); } catch (e) {}
    var view = VIEWS.indexOf(fromUrl) >= 0 ? fromUrl : VIEWS.indexOf(stored) >= 0 ? stored : "visit";

    var show = function (v, save) {
      toggle.querySelectorAll("button").forEach(function (b) {
        b.setAttribute("aria-pressed", String(b.dataset.view === v));
      });
      document.querySelectorAll("[data-panel]").forEach(function (p) {
        p.hidden = p.dataset.panel !== v;
      });
      if (save) {
        try { localStorage.setItem(KEY, v); } catch (e) {}
      }
    };
    toggle.hidden = false;
    show(view, VIEWS.indexOf(fromUrl) >= 0);
    toggle.addEventListener("click", function (e) {
      var b = e.target.closest("button[data-view]");
      if (b) show(b.dataset.view, true);
    });
  }

  // Search page
  var input = document.getElementById("q");
  if (input) {
    var results = document.getElementById("results");
    var status = document.getElementById("search-status");
    var index = null;
    var norm = function (s) {
      return s.toLowerCase().normalize("NFD").replace(/[̀-ͯ]/g, "");
    };
    var el = function (tag, cls, text) {
      var n = document.createElement(tag);
      if (cls) n.className = cls;
      if (text) n.textContent = text;
      return n;
    };
    var run = function () {
      var terms = norm(input.value).split(/\s+/).filter(Boolean);
      results.textContent = "";
      status.textContent = "";
      if (!terms.length || !index) return;
      var scored = index
        .map(function (h) {
          var title = norm(h.title), rest = norm(h.summary + " " + h.text + " " + h.publisher);
          var score = 0;
          for (var i = 0; i < terms.length; i++) {
            if (title.indexOf(terms[i]) >= 0) score += 3;
            else if (rest.indexOf(terms[i]) >= 0) score += 1;
            else return null;
          }
          return { h: h, score: score };
        })
        .filter(Boolean)
        .sort(function (a, b) { return b.score - a.score; });
      if (!scored.length) {
        status.textContent = strings.search_no_results || "";
        return;
      }
      scored.forEach(function (r) {
        var li = el("li", "card" + (r.h.publisher ? " card-link" : ""));
        var a = el("a");
        a.href = r.h.url;
        a.appendChild(el("span", "card-title", r.h.title));
        if (r.h.publisher) a.appendChild(el("span", "card-meta", r.h.publisher));
        a.appendChild(el("span", "card-summary", r.h.summary));
        li.appendChild(a);
        results.appendChild(li);
      });
    };
    fetch("/search-index.json")
      .then(function (r) { return r.json(); })
      .then(function (data) { index = data; run(); })
      .catch(function () {});
    input.addEventListener("input", run);
  }
})();
