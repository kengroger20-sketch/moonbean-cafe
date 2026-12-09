/* ส่วนหัว/ส่วนท้าย/ลิงก์ข้ามเนื้อหา ใส่ให้ทุกหน้าจากที่เดียว */
(function () {
  "use strict";
  var page = document.body.getAttribute("data-page") || "";
  var NAV = [["home", "index.html"], ["menu", "menu.html"], ["about", "about.html"], ["gallery", "gallery.html"], ["contact", "contact.html"]];
  var cur = page === "item" ? "menu" : page;

  var mark = '<svg class="logo__mark" viewBox="0 0 64 64" aria-hidden="true"><rect width="64" height="64" rx="16" fill="#33271F"/><path d="M40 12a22 22 0 1 0 12 30 17 17 0 0 1-12-30z" fill="#F5EFE5"/><ellipse cx="38" cy="36" rx="7" ry="10" transform="rotate(25 38 36)" fill="#684A37"/></svg>';
  var logo = function (l) { return '<a class="logo" href="index.html" lang="en" aria-label="MOONBEAN CAFE">' + mark + '<span class="logo__text">MOONBEAN<small>CAFE</small></span></a>'; };

  var navLinks = NAV.map(function (n) {
    return '<li><a href="' + n[1] + '"' + (cur === n[0] ? ' aria-current="page"' : "") + ">" + esc(t("nav." + n[0])) + "</a></li>";
  }).join("");

  var demo = SHOP.demoNotice ? '<div class="demo-bar" role="note">' + esc(t("site.demo")) + "</div>" : "";
  var head = '<a class="skip" href="#main">' + esc(t("site.skip")) + "</a>" + demo +
    '<header class="site-header"><div class="container site-header__inner">' +
    '<div class="site-header__bar">' + logo() +
    '<button class="nav-toggle" type="button" aria-expanded="false" aria-controls="main-nav" aria-label="' + esc(t("nav.open")) + '"><span class="nav-toggle__bars"></span></button></div>' +
    '<nav class="main-nav" id="main-nav" aria-label="' + esc(t("nav.main")) + '"><ul>' + navLinks + "</ul></nav></div></header>";
  document.body.insertAdjacentHTML("afterbegin", head);

  var hrs = SHOP.hours.map(function (h) { return "<li>" + esc(L(h.label)) + " " + h.open + "–" + h.close + "</li>"; }).join("");
  var foot = '<footer class="site-footer"><div class="container"><div class="footer-grid">' +
    '<div class="footer-brand">' + logo() + "<p>" + esc(SHOP.tagline) + "</p></div>" +
    '<div class="footer-col"><h3 lang="en">' + esc(t("footer.explore")) + "</h3><ul>" + NAV.map(function (n) { return '<li><a href="' + n[1] + '">' + esc(t("nav." + n[0])) + "</a></li>"; }).join("") + "</ul></div>" +
    '<div class="footer-col"><h3>' + esc(t("footer.visit")) + "</h3><address><p>" + esc(L(SHOP.address)) + "</p></address><ul>" + hrs + "</ul></div>" +
    '<div class="footer-col"><h3>' + esc(t("nav.contact")) + '</h3><ul><li><a href="tel:' + esc(SHOP.phone.replace(/[^0-9+]/g, "")) + '">' + esc(SHOP.phone) + '</a></li><li><a href="mailto:' + esc(SHOP.email) + '">' + esc(SHOP.email) + "</a></li>" +
    SHOP.social.map(function (s) { return '<li><a href="' + esc(s.url) + '" rel="noopener" target="_blank">' + esc(s.label) + "</a></li>"; }).join("") + "</ul></div>" +
    '</div><div class="footer-bottom"><span>© MOONBEAN CAFE · ' + esc(t("footer.rights")) + '</span><a href="gallery.html#credits">' + esc(t("footer.credits")) + "</a></div></div></footer>";
  document.body.insertAdjacentHTML("beforeend", foot);

  var btn = document.querySelector(".nav-toggle"), nav = document.getElementById("main-nav");
  function setOpen(o) {
    nav.classList.toggle("is-open", o);
    btn.setAttribute("aria-expanded", String(o));
    btn.setAttribute("aria-label", t(o ? "nav.close" : "nav.open"));
  }
  btn.addEventListener("click", function () { setOpen(btn.getAttribute("aria-expanded") !== "true"); });
  document.addEventListener("keydown", function (e) { if (e.key === "Escape" && nav.classList.contains("is-open")) { setOpen(false); btn.focus(); } });
  window.matchMedia("(min-width: 900px)").addEventListener("change", function () { setOpen(false); });
  applyI18n();
})();
