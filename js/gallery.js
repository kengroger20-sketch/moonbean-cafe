/* แกลเลอรี + กล่องดูภาพขยาย (ใช้ <dialog> ในตัวเบราว์เซอร์: Esc ปิด, โฟกัสวนอยู่ในกล่อง) */
(function () {
  "use strict";
  var grid = document.getElementById("gallery-grid");
  grid.innerHTML = GALLERY.map(function (g, i) {
    return '<button type="button" class="gal" data-i="' + i + '" aria-label="' + esc(t("gallery.open") + ": " + L(g.alt)) + '"><span class="media media--free">' + img(g.file, L(g.alt), { w: g.w, h: g.h }) + "</span></button>";
  }).join("");

  var dlg = document.getElementById("lightbox"), pic = document.getElementById("lb-img"), cap = document.getElementById("lb-cap"), cur = 0, opener = null;
  function show(i) {
    cur = (i + GALLERY.length) % GALLERY.length; var g = GALLERY[cur], info = photoInfo(g.file);
    pic.src = info.src; pic.alt = L(g.alt); pic.onerror = function () { pic.onerror = null; pic.src = "assets/images/" + g.file + ".svg"; };
    cap.textContent = L(g.alt) + (info.real ? "" : " · " + t("label.photo")) + "  (" + (cur + 1) + "/" + GALLERY.length + ")";
  }
  grid.addEventListener("click", function (e) { var b = e.target.closest(".gal"); if (!b) return; opener = b; show(+b.dataset.i); dlg.showModal(); });
  document.getElementById("lb-close").addEventListener("click", function () { dlg.close(); });
  document.getElementById("lb-prev").addEventListener("click", function () { show(cur - 1); });
  document.getElementById("lb-next").addEventListener("click", function () { show(cur + 1); });
  dlg.addEventListener("keydown", function (e) { if (e.key === "ArrowLeft") show(cur - 1); if (e.key === "ArrowRight") show(cur + 1); });
  dlg.addEventListener("click", function (e) { if (e.target === dlg) dlg.close(); });
  dlg.addEventListener("close", function () { if (opener) opener.focus(); });

  var cr = document.getElementById("credits-list");
  cr.innerHTML = (window.CREDITS && CREDITS.length)
    ? CREDITS.map(function (c) { return "<li>" + esc(c.title) + " — " + esc(c.author) + ", " + (c.url ? '<a href="' + esc(c.url) + '" rel="noopener" target="_blank">' + esc(c.source) + "</a>" : esc(c.source)) + " (" + esc(c.license) + ")</li>"; }).join("")
    : "<li>" + esc(t("gallery.credits.none")) + "</li>";
})();
