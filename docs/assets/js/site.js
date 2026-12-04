// VOILAb website: menu, header, videos and publication search.
document.addEventListener("DOMContentLoaded", function () {
  // Mobile menu
  var toggle = document.querySelector(".nav-toggle");
  var nav = document.getElementById("site-nav");
  if (toggle && nav) {
    toggle.addEventListener("click", function () {
      var open = nav.classList.toggle("open");
      toggle.setAttribute("aria-expanded", open ? "true" : "false");
    });
  }

  // Home page: solid header once the visitor scrolls past the top
  var header = document.querySelector(".site-header");
  if (document.body.classList.contains("page-home") && header) {
    var update = function () { header.classList.toggle("scrolled", window.scrollY > 40); };
    window.addEventListener("scroll", update, { passive: true });
    update();
  }

  // Videos: load YouTube only when the visitor presses play
  document.querySelectorAll(".yt").forEach(function (button) {
    button.addEventListener("click", function () {
      var frame = document.createElement("iframe");
      frame.src = "https://www.youtube-nocookie.com/embed/" + button.dataset.id + "?autoplay=1&rel=0";
      frame.title = button.getAttribute("aria-label") || "Video";
      frame.allow = "autoplay; encrypted-media; picture-in-picture; fullscreen";
      frame.allowFullscreen = true;
      var box = document.createElement("div");
      box.className = "yt";
      box.appendChild(frame);
      button.replaceWith(box);
    });
  });

  // Publications: filter as you type
  var input = document.getElementById("pubq");
  if (input) {
    var items = Array.prototype.slice.call(document.querySelectorAll(".prose ul:not(.toc) li"));
    var headings = Array.prototype.slice.call(document.querySelectorAll(".prose h2"));
    var count = document.querySelector(".pubcount");
    var run = function () {
      var words = input.value.toLowerCase().split(/\s+/).filter(Boolean);
      var shown = 0;
      items.forEach(function (li) {
        var text = li.textContent.toLowerCase();
        var match = words.every(function (w) { return text.indexOf(w) !== -1; });
        li.hidden = !match;
        if (match) shown++;
      });
      headings.forEach(function (h) {
        var list = h.nextElementSibling;
        var any = list && list.querySelector("li:not([hidden])");
        h.hidden = !any;
        if (list) list.hidden = !any;
      });
      count.textContent = words.length ? shown + " of " + items.length + " publications" : items.length + " publications";
    };
    input.addEventListener("input", run);
    run();
  }
});
