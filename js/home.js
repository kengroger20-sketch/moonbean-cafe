(function () {
  "use strict";
  var by = function (fn) { return MENU.filter(fn); };
  var set = function (id, html) { var e = document.getElementById(id); if (e) e.innerHTML = html; };
  var cards = function (a) { return a.map(cardHTML).join(""); };

  var featured = by(function (m) { return (m.labels || []).indexOf("recommended") >= 0; }).slice(0, 4);
  set("home-featured", cards(featured));
  set("home-signature", cards(by(function (m) { return m.category === "signature"; }).slice(0, 4)));
  set("home-bakery", cards(by(function (m) { return m.category === "bakery" || m.category === "dessert"; }).filter(function (m) { return ["butter-croissant", "almond-croissant", "ny-cheesecake", "tiramisu"].indexOf(m.id) >= 0; })));

  set("home-cats", CATEGORIES.map(function (c) {
    return '<a class="cat-tile" href="menu.html?cat=' + c.id + '"><span class="cat-tile__en" lang="en">' + esc(c.en) + '</span><span class="cat-tile__th">' + esc(L(c.name)) + "</span></a>";
  }).join(""));

  set("home-gallery", GALLERY.slice(0, 4).map(function (g, i) {
    return '<a class="media media--free" href="gallery.html">' + img(g.file, L(g.alt), { w: g.w, h: g.h }) + "</a>";
  }).join(""));
  set("home-hours", hoursHTML());
  var addr = document.getElementById("home-address"); if (addr) addr.textContent = L(SHOP.address);
})();
