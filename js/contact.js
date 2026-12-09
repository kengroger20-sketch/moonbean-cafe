(function () {
  "use strict";
  var $ = function (id) { return document.getElementById(id); };
  $("c-hours").innerHTML = hoursHTML();
  $("c-address").textContent = L(SHOP.address);
  $("c-phone").textContent = SHOP.phone; $("c-phone").href = "tel:" + SHOP.phone.replace(/[^0-9+]/g, "");
  $("c-email").textContent = SHOP.email; $("c-email").href = "mailto:" + SHOP.email;
  $("c-social").innerHTML = SHOP.social.map(function (s) { return '<li><a href="' + esc(s.url) + '" rel="noopener" target="_blank">' + esc(s.label) + "</a></li>"; }).join("");
  if (!SHOP.social.length) $("c-social-wrap").remove();
  if (SHOP.mapUrl) { var a = $("c-map"); a.href = SHOP.mapUrl; a.hidden = false; }

  // ข้อความสั่งซื้อจากหน้ารายละเอียดเมนู (?order=latte&o=temp:iced,sweet:less)
  var p = new URLSearchParams(location.search), m = itemOf(p.get("order")), box = $("order-text"), copy = $("order-copy");
  if (m) { box.value = orderText(m, selFromString(m, p.get("o"))); copy.disabled = false; }
  else { box.value = ""; box.placeholder = t("contact.order.empty"); copy.disabled = true; }
  copy.addEventListener("click", function () {
    var msg = $("order-copy-msg");
    copyText(box.value).then(function () { msg.hidden = true; copy.textContent = t("contact.order.copied"); setTimeout(function () { copy.textContent = t("contact.order.copy"); }, 2000); },
      function () { msg.textContent = t("copy.failed"); msg.hidden = false; box.focus(); box.select(); });
  });

  // QR Code ชี้ไปหน้าแรกของเว็บ
  var url = SHOP.siteUrl || (/^https?:/.test(location.protocol) ? new URL("index.html", location.href).href : "");
  var qrBox = $("qr");
  if (url && window.qrcode) {
    var q = qrcode(0, "M"); q.addData(url); q.make();
    var svg = q.createSvgTag({ cellSize: 8, margin: 2, scalable: true });
    qrBox.innerHTML = svg;
    qrBox.querySelector("svg").setAttribute("role", "img"); qrBox.querySelector("svg").setAttribute("aria-label", t("contact.qr"));
    var dl = $("qr-save"); dl.hidden = false;
    dl.href = URL.createObjectURL(new Blob([svg.replace("<svg", '<svg xmlns="http://www.w3.org/2000/svg"')], { type: "image/svg+xml" }));
    $("qr-url").textContent = url;
  } else { qrBox.innerHTML = '<p class="qr__pending">' + esc(t("contact.qr.pending")) + "</p>"; }
})();
